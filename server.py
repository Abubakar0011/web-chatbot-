import asyncio
import json
import re
from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import Dict
from dotenv import load_dotenv
from flow import create_support_bot_flow, intelligent_query_handler
from pocketflow import Flow

# Load environment variables
load_dotenv()

app = FastAPI()

# Mount static files (HTML, CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

def validate_and_sanitize_input(question: str, instruction: str = "") -> tuple[str, str]:
    """Validate and sanitize user inputs for safety."""
    if len(question) > 1000:
        raise ValueError("Question must be 1000 characters or less")
    
    if len(instruction) > 2000:
        raise ValueError("Instruction must be 2000 characters or less")
    
    if not question.strip():
        raise ValueError("Question cannot be empty")
    
    dangerous_patterns = [r'<script[^>]*>.*?</script>', r'javascript:', r'on\w+\s*=', r'<iframe[^>]*>', r'<object[^>]*>', r'<embed[^>]*>']
    combined_text = f"{question} {instruction}".lower()
    for pattern in dangerous_patterns:
        if re.search(pattern, combined_text, re.IGNORECASE):
            raise ValueError("Input contains potentially unsafe content")
    
    question = question.replace('<', '&lt;').replace('>', '&gt;')
    instruction = instruction.replace('<', '&lt;').replace('>', '&gt;')
    
    return question.strip(), instruction.strip()

@app.get("/", response_class=HTMLResponse)
async def get_root(request: Request):
    """Serve the simple configuration page."""
    with open("static/simple-index.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/setup", response_class=HTMLResponse)
async def get_setup(request: Request):
    """Serve the main configuration page."""
    with open("static/simple-index.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/simple-chat", response_class=HTMLResponse)
async def get_simple_chat(request: Request):
    """Redirect to the enhanced CSS chatbot page."""
    with open("static/css-chatbot.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/css-chat", response_class=HTMLResponse)
async def get_css_chat(request: Request):
    """Serve the enhanced CSS chatbot page."""
    with open("static/css-chatbot.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/chatbot", response_class=HTMLResponse)
async def get_chatbot(request: Request):
    """Redirect to the enhanced CSS chatbot page."""
    with open("static/css-chatbot.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/embed/simple-widget.js", response_class=HTMLResponse)
async def get_simple_widget_js(request: Request):
    """Serve the simple chatbot JavaScript widget for embedding."""
    with open("static/simple-widget.js", "r") as f:
        content = f.read()
    return HTMLResponse(content=content, headers={"Content-Type": "application/javascript"})

@app.get("/embed/chatbot.js", response_class=HTMLResponse)
async def get_chatbot_js(request: Request):
    """Redirect to the simple widget JavaScript."""
    with open("static/simple-widget.js", "r") as f:
        content = f.read()
    return HTMLResponse(content=content, headers={"Content-Type": "application/javascript"})


@app.get("/simple", response_class=HTMLResponse)
async def get_simple_css_chat(request: Request):
    """Serve the simplified CSS chatbot page."""
    with open("static/simple-css-chatbot.html", "r") as f:
        return HTMLResponse(content=f.read())



class ConnectionManager:
    """Manages WebSocket connections and their associated conversational state."""
    def __init__(self):
        self.active_connections: Dict[WebSocket, Dict] = {}
        self.flows: Dict[WebSocket, Flow] = {}

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections[websocket] = {}
        self.flows[websocket] = create_support_bot_flow()
        print("Client connected")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            del self.active_connections[websocket]
        if websocket in self.flows:
            del self.flows[websocket]
        print("Client disconnected")

    def get_shared_state(self, websocket: WebSocket) -> Dict:
        return self.active_connections.get(websocket)

    def set_shared_state(self, websocket: WebSocket, state: Dict):
        self.active_connections[websocket] = state
    
    def get_flow(self, websocket: WebSocket) -> Flow:
        return self.flows.get(websocket)

manager = ConnectionManager()

@app.websocket("/api/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            msg_type = message.get("type")
            payload = message.get("payload", {})
            
            try:
                question = payload.get("question")
                if not question:
                    raise ValueError("Question is missing.")
                    
                # Character limit check (1000 characters)
                if len(question) > 1000:
                    raise ValueError("Question is too long. Please limit your question to 1000 characters or less.")
                    
                question, _ = validate_and_sanitize_input(question)
            except ValueError as e:
                await websocket.send_text(json.dumps({"type": "error", "payload": str(e)}))
                continue

            # Import greeting functions here to avoid circular imports
            from nodes import is_simple_greeting, handle_simple_greeting
            
            # Handle simple greetings immediately without web crawling
            if is_simple_greeting(question):
                greeting_response = handle_simple_greeting(question)
                await websocket.send_text(json.dumps({
                    "type": "final_answer", 
                    "payload": greeting_response,
                    "useful_pages": []
                }))
                
                # Update conversation history for simple greetings
                shared_state = manager.get_shared_state(websocket) or {"conversation_history": []}
                shared_state["conversation_history"].append({"user": question, "bot": greeting_response})
                manager.set_shared_state(websocket, shared_state)
                continue

            shared_state = manager.get_shared_state(websocket)
            
            if msg_type == 'start' or not shared_state:
                current_url = payload.get("current_url", "")
                extra_urls = payload.get("extra_urls", [])
                instruction = payload.get("instruction", "")
                prefixes = payload.get("prefixes", [])
                
                # Combine current_url and extra_urls into start_urls,
                # removing duplicates
                start_urls = []
                if current_url:
                    start_urls.append(current_url)
                start_urls.extend(extra_urls)
                
                # Remove duplicates while preserving order
                start_urls = list(dict.fromkeys(start_urls))
                
                if not start_urls:
                    error_msg = ("At least one URL (current or extra) is " +
                                 "required.")
                    await websocket.send_text(json.dumps({
                        "type": "error", "payload": error_msg
                    }))
                    continue
                     
                shared_state = {
                    "conversation_history": [], "instruction": instruction,
                    "allowed_domains": prefixes, "start_urls": start_urls
                }
                manager.set_shared_state(websocket, shared_state)

            # Use the intelligent query handler
            q = asyncio.Queue()
            
            def run_intelligent_query_in_thread():
                try:
                    # Get URLs and config from shared state
                    start_urls = shared_state.get("start_urls", [])
                    instruction = shared_state.get("instruction", "")
                    
                    # Use the first URL for the intelligent query handler
                    primary_url = (start_urls[0] if start_urls
                                   else "https://example.com")
                    
                    # Use the intelligent query handler
                    result = intelligent_query_handler(
                        primary_url, question, instruction)
                    
                    if result:
                        # The result is a string answer
                        answer_data = {
                            "answer": result,
                            "useful_pages": [primary_url]
                        }
                        answer_json = json.dumps(answer_data)
                        q.put_nowait(f"FINAL_ANSWER:::{answer_json}")
                    else:
                        q.put_nowait("ERROR:::No response generated.")
                except Exception as e:
                    import traceback
                    traceback.print_exc()
                    error_msg = ("ERROR:::An unexpected error occurred: " +
                                 str(e))
                    q.put_nowait(error_msg)
                finally:
                    q.put_nowait(None)
            
            asyncio.create_task(
                asyncio.to_thread(run_intelligent_query_in_thread))
            
            while True:
                progress_msg = await q.get()
                if progress_msg is None:
                    break
                
                event_data = {}
                if progress_msg.startswith("FINAL_ANSWER:::"):
                    answer_json = progress_msg.replace("FINAL_ANSWER:::",
                                                       "", 1)
                    answer_data = json.loads(answer_json)
                    event_data = {
                        "type": "final_answer",
                        "payload": answer_data["answer"],
                        "useful_pages": answer_data["useful_pages"]
                    }
                elif progress_msg.startswith("ERROR:::"):
                    error_payload = progress_msg.replace("ERROR:::", "", 1)
                    event_data = {"type": "error", "payload": error_payload}
                else:
                    event_data = {"type": "progress", "payload": progress_msg}
                await websocket.send_text(json.dumps(event_data))

            if event_data.get("type") == "final_answer":
                history_entry = {"user": question,
                                 "bot": event_data["payload"]}
                shared_state["conversation_history"].append(history_entry)
                manager.set_shared_state(websocket, shared_state)

    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
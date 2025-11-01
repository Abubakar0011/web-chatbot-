# 🤖ChatBot - AI-Powered Website Assistant

An intelligent AI chatbot designed for the Computing Students Society (CSS), Department of Computer Science, University of Peshawar. This chatbot crawls websites, analyzes content, and provides accurate answers to user queries using advanced AI technology.

## 🌟 Features

- **Intelligent Query Analysis** - Automatically determines if web crawling is needed or if cached knowledge can answer the question
- **Real-time Web Crawling** - Dynamically crawls websites using Crawl4AI and Playwright for up-to-date information
- **AI-Powered Responses** - Leverages Google's Gemini AI for natural, contextual answers
- **Multi-mode Operation** - Works as both a command-line tool and web-based chat interface
- **Conversation Memory** - Maintains context across multiple queries for coherent conversations
- **Embeddable Widget** - Easy-to-integrate JavaScript widget for any website
- **Docker Support** - Containerized deployment for consistent environments
- **Safe Input Handling** - Built-in validation and sanitization to prevent XSS and injection attacks

## 🏗️ Architecture

The project uses a flow-based architecture powered by **PocketFlow**:

```
User Query → Query Analysis → Decision Node
                                    ↓
                        ┌───────────┴───────────┐
                        ↓                       ↓
                 Cached Knowledge        Web Crawling
                        ↓                       ↓
                        └───────────┬───────────┘
                                    ↓
                            Answer Generation
                                    ↓
                            Response to User
```

### Key Components

- **Flow Engine** (`flow.py`) - Orchestrates the intelligent query handling workflow
- **Nodes** (`nodes.py`) - Individual processing units:
  - `CrawlAndExtract` - Fetches and processes web content
  - `AgentDecision` - Decides whether to explore more or answer
  - `DraftAnswer` - Generates final responses
  - Query complexity analyzer with cached knowledge
- **Server** (`server.py`) - FastAPI server with WebSocket support for real-time chat
- **Utils** - Helper modules for LLM calls, web crawling, and URL validation

## 📋 Prerequisites

- Python 3.10 or higher
- Google Cloud credentials with Gemini API access
- Node.js (optional, for widget development)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "Chatbot CSS"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Playwright Browsers

```bash
python -m playwright install chromium
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/google-credentials.json
GOOGLE_CLOUD_PROJECT=your-project-id
```

### 5. Configure the Chatbot

Edit `config.py` to customize your chatbot:

```python
CHATBOT_NAME = "CSS ChatBot"
TARGET_URLS = ["https://computing-student-society.vercel.app/"]
ALLOWED_DOMAINS = ["computing-student-society.vercel.app"]
BOT_INSTRUCTION = """Your custom instructions here"""
```

## 💻 Usage

### Command-Line Mode

Run the chatbot directly from the terminal:

```bash
python main.py https://computing-student-society.vercel.app/ "Who is the president of CSS?"
```

**With custom instruction:**
```bash
python main.py https://example.com "Your question" "Custom instruction for the AI"
```

**Multiple URLs:**
```bash
python main.py https://site1.com https://site2.com "Your question"
```

### Web Server Mode

Start the FastAPI server:

```bash
python server.py
```

Or with uvicorn:

```bash
uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```

Access the chatbot at:
- Main interface: `http://localhost:8000/`
- Setup page: `http://localhost:8000/setup`

### Docker Deployment

Build the Docker image:

```bash
docker build -t css-chatbot .
```

Run the container:

```bash
docker run -p 8000:8000 \
  -e GOOGLE_APPLICATION_CREDENTIALS=/app/credentials.json \
  -v /path/to/credentials.json:/app/credentials.json \
  css-chatbot
```

## 🔌 Embedding the Widget

Add the chatbot widget to any website:

```html
<!-- Add this before closing </body> tag -->
<script src="https://your-domain.com/static/simple-widget.js"></script>
<script>
  initChatbot({
    websocketUrl: 'ws://your-domain.com/ws',
    primaryColor: '#4F46E5',
    position: 'bottom-right'
  });
</script>
```

## 🛠️ API Endpoints

### REST Endpoints

- `GET /` - Main chat interface
- `GET /setup` - Configuration page
- `POST /chat` - Single query endpoint
- `GET /health` - Health check endpoint

### WebSocket Endpoint

- `WS /ws` - Real-time bidirectional chat communication

**WebSocket Message Format:**
```json
{
  "question": "Your question here",
  "instruction": "Optional custom instruction",
  "urls": ["https://example.com"],
  "settings": {
    "max_iterations": 3,
    "max_pages_total": 20,
    "max_content_chars": 8000
  }
}
```

## 📁 Project Structure

```
├── main.py                 # CLI entry point
├── server.py              # FastAPI web server
├── flow.py                # Flow orchestration logic
├── nodes.py               # Flow node implementations
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── utils/
│   ├── call_llm.py       # LLM integration
│   ├── web_crawler.py    # Web crawling utilities
│   └── url_validator.py  # URL validation
├── static/
│   ├── simple-index.html      # Main UI
│   ├── simple-widget.js       # Embeddable widget
│   └── css-chatbot.html       # Alternative interface
└── backup/               # Backup HTML templates
```

## 🧠 How It Works

1. **Query Analysis**: When a user asks a question, the system first analyzes whether it needs fresh web data or can use cached knowledge.

2. **Intelligent Crawling**: If crawling is needed, the bot:
   - Validates and crawls specified URLs
   - Extracts relevant content using Crawl4AI
   - Follows links intelligently based on relevance

3. **Decision Making**: The agent node decides:
   - Whether to explore more pages
   - When enough information is gathered
   - When to generate the final answer

4. **Answer Generation**: Using the gathered context and conversation history, the AI generates a comprehensive, accurate response.

5. **Conversation Context**: Maintains conversation history for follow-up questions.

## ⚙️ Configuration Options

### Crawling Parameters

- `max_iterations` - Maximum crawl cycles (default: 3)
- `max_pages_total` - Total pages to crawl (default: 20)
- `max_content_chars` - Maximum content length (default: 8000)
- `max_urls_per_iteration` - URLs per cycle (default: 3)

### Security Settings

- Input validation for XSS prevention
- URL whitelist via `ALLOWED_DOMAINS`
- Content sanitization
- Rate limiting support

## 🔧 Dependencies

- **pocketflow** - Flow-based workflow engine
- **crawl4ai** - Intelligent web crawling
- **google-genai** - Google Gemini AI integration
- **fastapi** - Modern web framework
- **uvicorn** - ASGI server
- **playwright** - Browser automation
- **beautifulsoup4** - HTML parsing
- **pyyaml** - Configuration management

## 🐛 Troubleshooting

### Playwright Installation Issues
```bash
# If browsers fail to install
python -m playwright install --with-deps chromium
```

### Google Cloud Authentication
```bash
# Set credentials explicitly
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
```

### Port Already in Use
```bash
# Use a different port
uvicorn server:app --port 8001
```

## 📝 License

See [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or support regarding the Computing Students Society:
- Visit: https://computing-student-society.vercel.app/
- Department: Computer Science, University of Peshawar

## 🙏 Acknowledgments

- Computing Students Society, UoP
- Google Gemini AI
- Crawl4AI Project
- PocketFlow Framework
- FastAPI Community

---

**Built with ❤️ for the Computing Students Society**

# Clean File Structure - CSS ChatBot

## 📁 Production Files (Active)

### Core Backend
- `main.py` - CLI interface for testing
- `server.py` - FastAPI web server with WebSocket support
- `flow.py` - Orchestrates the chatbot flow and intelligent query handling
- `nodes.py` - Core logic for greeting detection, query analysis, and answer generation
- `config.py` - Customizable configuration (branding, domains, instructions)

### Utilities
- `utils/` - Helper modules
  - `call_llm.py` - LLM integration
  - `url_validator.py` - URL validation
  - `web_crawler.py` - Web crawling functionality

### Frontend (Static Files)
- `static/css-chatbot.html` - **Main professional chatbot interface** (FIXED & WORKING)
- `static/simple-index.html` - Setup/configuration page
- `static/simple-css-chatbot.html` - Simplified chatbot for testing/fallback
- `static/simple-widget.js` - Embeddable widget for other websites

### Configuration & Dependencies
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (API keys)
- `config.py` - Bot configuration (customizable)

## 📁 Backup Files (Moved to /backup/)

### Backup & Testing Files
- `backup/css-chatbot-backup.html` - Original complex version (before fix)
- `backup/simple-chatbot.html` - Old simple version (unused)
- `backup/test.html` - Debug test page

## 🚀 Active Routes

### Main Interface
- `http://localhost:8000/chatbot` - **Primary professional interface**
- `http://localhost:8000/` - Setup/configuration page
- `http://localhost:8000/simple` - Simplified interface for testing

### Embedding
- `http://localhost:8000/embed/simple-widget.js` - Embeddable JavaScript widget

### API
- `ws://localhost:8000/api/ws/chat` - WebSocket API for real-time chat

## ✅ Status: PRODUCTION READY

All files are organized, unnecessary files moved to backup, and the main interface is fully functional with:
- ✅ Professional UI/UX
- ✅ Real-time WebSocket communication
- ✅ Intelligent query analysis
- ✅ Dynamic web crawling
- ✅ AI-powered responses (no hardcoded content)
- ✅ Mobile responsive design
- ✅ Easy customization via config.py

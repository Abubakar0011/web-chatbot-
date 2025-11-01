/**
 * Simple AI Chatbot Widget
 * Easy integration: <script src="chatbot-widget.js"></script>
 */

(function() {
    'use strict';
    
    // Configuration
    const DEFAULT_CONFIG = {
        wsUrl: '/api/ws/chat',
        botName: 'CSS ChatBot',
        theme: 'light',
        position: 'bottom-right',
        autoDetectUrl: false,
        // HARDCODED WEBSITE CONFIGURATION
        websiteConfig: {
            target_urls: [
                'https://computing-student-society.vercel.app/'
            ],
            allowed_domains: ['computing-student-society.vercel.app'],
            instruction: 'You are helpful chatbot Assistant to give information about Computing Students Society Department of Computer Science University of Peshawar.'
        }
    };
    
    // Widget state
    let config = { ...DEFAULT_CONFIG };
    let isOpen = false;
    let ws = null;
    let isConnected = false;
    
    // Create and inject CSS
    function injectCSS() {
        const css = `
            .ai-chat-widget {
                position: fixed;
                z-index: 999999;
                transition: all 0.3s ease;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            }
            
            .ai-chat-widget.bottom-right {
                bottom: 20px;
                right: 20px;
            }
            
            .ai-chat-widget.bottom-left {
                bottom: 20px;
                left: 20px;
            }
            
            .ai-chat-trigger {
                width: 60px;
                height: 60px;
                border-radius: 50%;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border: none;
                color: white;
                font-size: 24px;
                cursor: pointer;
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
                transition: all 0.3s ease;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            
            .ai-chat-trigger:hover {
                transform: scale(1.1);
                box-shadow: 0 6px 25px rgba(0, 0, 0, 0.2);
            }
            
            .ai-chat-window {
                width: 350px;
                height: 500px;
                background: white;
                border-radius: 12px;
                box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
                display: none;
                flex-direction: column;
                overflow: hidden;
            }
            
            .ai-chat-window.open {
                display: flex;
            }
            
            .ai-chat-header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 15px 20px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }
            
            .ai-chat-header h3 {
                margin: 0;
                font-size: 16px;
                font-weight: 600;
            }
            
            .ai-chat-close {
                background: none;
                border: none;
                color: white;
                font-size: 20px;
                cursor: pointer;
                padding: 0;
                width: 24px;
                height: 24px;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            
            .ai-chat-messages {
                flex: 1;
                overflow-y: auto;
                padding: 15px;
                background: #f8f9fa;
            }
            
            .ai-chat-welcome {
                background: white;
                padding: 15px;
                border-radius: 8px;
                margin-bottom: 15px;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            }
            
            .ai-chat-welcome h4 {
                margin: 0 0 8px 0;
                color: #333;
                font-size: 14px;
            }
            
            .ai-chat-welcome p {
                margin: 0;
                color: #666;
                font-size: 13px;
                line-height: 1.4;
            }
            
            .ai-chat-message {
                margin-bottom: 15px;
                display: flex;
                gap: 10px;
            }
            
            .ai-chat-message.user {
                flex-direction: row-reverse;
            }
            
            .ai-chat-avatar {
                width: 32px;
                height: 32px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 14px;
                flex-shrink: 0;
            }
            
            .ai-chat-message.user .ai-chat-avatar {
                background: #667eea;
                color: white;
            }
            
            .ai-chat-message.bot .ai-chat-avatar {
                background: #28a745;
                color: white;
            }
            
            .ai-chat-bubble {
                max-width: 70%;
                padding: 10px 12px;
                border-radius: 12px;
                font-size: 14px;
                line-height: 1.4;
            }
            
            .ai-chat-message.user .ai-chat-bubble {
                background: #667eea;
                color: white;
                border-bottom-right-radius: 4px;
            }
            
            .ai-chat-message.bot .ai-chat-bubble {
                background: white;
                color: #333;
                border: 1px solid #e9ecef;
                border-bottom-left-radius: 4px;
            }
            
            .ai-chat-typing {
                display: none;
                align-items: center;
                gap: 10px;
                padding: 10px 15px;
                font-size: 13px;
                color: #666;
            }
            
            .ai-chat-typing.show {
                display: flex;
            }
            
            .ai-chat-typing-dots {
                display: flex;
                gap: 3px;
            }
            
            .ai-chat-typing-dots span {
                width: 6px;
                height: 6px;
                border-radius: 50%;
                background: #666;
                animation: typing 1.4s infinite ease-in-out;
            }
            
            .ai-chat-typing-dots span:nth-child(1) { animation-delay: -0.32s; }
            .ai-chat-typing-dots span:nth-child(2) { animation-delay: -0.16s; }
            
            @keyframes typing {
                0%, 80%, 100% { opacity: 0.3; }
                40% { opacity: 1; }
            }
            
            .ai-chat-input-wrapper {
                padding: 15px;
                background: white;
                border-top: 1px solid #e9ecef;
                display: flex;
                gap: 10px;
                align-items: flex-end;
            }
            
            .ai-chat-input {
                flex: 1;
                border: 1px solid #ddd;
                border-radius: 20px;
                padding: 8px 12px;
                font-size: 14px;
                outline: none;
                resize: none;
                max-height: 100px;
                font-family: inherit;
            }
            
            .ai-chat-input:focus {
                border-color: #667eea;
            }
            
            .ai-chat-send {
                width: 36px;
                height: 36px;
                border-radius: 50%;
                background: #667eea;
                border: none;
                color: white;
                cursor: pointer;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 14px;
                transition: background 0.2s;
            }
            
            .ai-chat-send:hover {
                background: #5a6fd8;
            }
            
            .ai-chat-send:disabled {
                background: #ccc;
                cursor: not-allowed;
            }
            
            @media (max-width: 480px) {
                .ai-chat-window {
                    width: calc(100vw - 40px);
                    height: calc(100vh - 100px);
                    max-width: 350px;
                    max-height: 500px;
                }
            }
        `;
        
        const style = document.createElement('style');
        style.textContent = css;
        document.head.appendChild(style);
    }
    
    // Create widget HTML
    function createWidget() {
        const widget = document.createElement('div');
        widget.className = `ai-chat-widget ${config.position}`;
        widget.innerHTML = `
            <button class="ai-chat-trigger" id="ai-chat-trigger">
                💬
            </button>
            <div class="ai-chat-window" id="ai-chat-window">
                <div class="ai-chat-header">
                    <h3>${config.botName}</h3>
                    <button class="ai-chat-close" id="ai-chat-close">×</button>
                </div>
                <div class="ai-chat-messages" id="ai-chat-messages">
                    <div class="ai-chat-welcome">
                        <h4>🎨 CSS ChatBot</h4>
                        <p>Ask me anything about Computing Students Society Department of Computer Science University of Peshawar, their work, team, events etc.</p>
                    </div>
                </div>
                <div class="ai-chat-typing" id="ai-chat-typing">
                    <div class="ai-chat-avatar" style="background: #28a745;">🤖</div>
                    <span>Thinking...</span>
                    <div class="ai-chat-typing-dots">
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>
                </div>
                <div class="ai-chat-input-wrapper">
                    <textarea 
                        id="ai-chat-input" 
                        class="ai-chat-input" 
                        placeholder="Ask about Computing Students Society..."
                        rows="1"
                    ></textarea>
                    <button id="ai-chat-send" class="ai-chat-send">
                        ➤
                    </button>
                </div>
            </div>
        `;
        
        document.body.appendChild(widget);
        return widget;
    }
    
    // WebSocket connection
    function connectWebSocket() {
        try {
            const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
            const wsUrl = `${protocol}//${window.location.host}${config.wsUrl}`;
            
            ws = new WebSocket(wsUrl);
            
            ws.onopen = function() {
                isConnected = true;
                console.log('Chatbot connected');
            };
            
            ws.onmessage = function(event) {
                const data = JSON.parse(event.data);
                handleWebSocketMessage(data);
            };
            
            ws.onclose = function() {
                isConnected = false;
                console.log('Chatbot disconnected');
                setTimeout(connectWebSocket, 3000);
            };
            
            ws.onerror = function(error) {
                console.error('WebSocket error:', error);
            };
            
        } catch (error) {
            console.error('Failed to connect to chatbot:', error);
        }
    }
    
    // Handle WebSocket messages
    function handleWebSocketMessage(data) {
        const messagesContainer = document.getElementById('ai-chat-messages');
        const typingIndicator = document.getElementById('ai-chat-typing');
        
        if (data.type === 'thinking') {
            typingIndicator.classList.add('show');
        } else if (data.type === 'response') {
            typingIndicator.classList.remove('show');
            addMessage(data.content, 'bot');
        } else if (data.type === 'error') {
            typingIndicator.classList.remove('show');
            addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        }
    }
    
    // Add message to chat
    function addMessage(content, sender) {
        const messagesContainer = document.getElementById('ai-chat-messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `ai-chat-message ${sender}`;
        
        const avatar = sender === 'user' ? '👤' : '🤖';
        messageDiv.innerHTML = `
            <div class="ai-chat-avatar">${avatar}</div>
            <div class="ai-chat-bubble">${content}</div>
        `;
        
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }
    
    // Send message
    function sendMessage() {
        const input = document.getElementById('ai-chat-input');
        const message = input.value.trim();
        
        if (!message || !isConnected) return;
        
        // Character limit check (1000 characters)
        if (message.length > 1000) {
            addMessage('Please limit your message to 1000 characters or less.', 'bot');
            return;
        }
        
        addMessage(message, 'user');
        input.value = '';
        input.style.height = 'auto';
        
        // Send to WebSocket with hardcoded config
        const messageData = {
            message: message,
            ...config.websiteConfig
        };
        
        ws.send(JSON.stringify(messageData));
    }
    
    // Setup event listeners
    function setupEventListeners() {
        const trigger = document.getElementById('ai-chat-trigger');
        const closeBtn = document.getElementById('ai-chat-close');
        const window = document.getElementById('ai-chat-window');
        const input = document.getElementById('ai-chat-input');
        const sendBtn = document.getElementById('ai-chat-send');
        
        trigger.addEventListener('click', function() {
            isOpen = !isOpen;
            window.classList.toggle('open', isOpen);
            trigger.style.display = isOpen ? 'none' : 'flex';
        });
        
        closeBtn.addEventListener('click', function() {
            isOpen = false;
            window.classList.remove('open');
            trigger.style.display = 'flex';
        });
        
        sendBtn.addEventListener('click', sendMessage);
        
        input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
        
        input.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = Math.min(this.scrollHeight, 100) + 'px';
        });
    }
    
    // Initialize widget
    function init() {
        injectCSS();
        createWidget();
        setupEventListeners();
        connectWebSocket();
    }
    
    // Auto-initialize when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
    
})();

# Chatbot Configuration
# Edit this file to change which website your chatbot answers from

# Website Configuration
CHATBOT_NAME = "CSS ChatBot"
CHATBOT_DESCRIPTION = "AN AI Powerd Chat Assistant for CSS"
CHATBOT_EMOJI = "🎨"

# Target Websites (these will be automatically crawled)
TARGET_URLS = [
    "https://computing-student-society.vercel.app/"
    # "https://docs.python.org/3/",
    # "https://docs.python.org/3/tutorial/",
    # "https://docs.python.org/3/library/",
    # "https://docs.python.org/3/installing/"
]

# Allowed domains (for security - only crawl from these domains)
# ALLOWED_DOMAINS = ["docs.python.org"]

ALLOWED_DOMAINS = ["computing-student-society.vercel.app"]

# Bot Instructions (tell the AI how to behave)
BOT_INSTRUCTION = """You are helpful chatbot Assistant to give information about Computing Students Society Department of Computer Science University of Peshawar."""

# Welcome Message
WELCOME_MESSAGE = """Ask me anything about Computing Students Society Department of Computer Science University of Peshawar,
and their work, team, events etc."""

# Chat Placeholder
CHAT_PLACEHOLDER = "Ask about Computing Students Society..."

# Available Knowledge Sources (for display)
# KNOWLEDGE_SOURCES = [
#     "Python 3 Documentation (docs.python.org)",
#     "Installation & Setup Guides", 
#     "Language Tutorial & Examples",
#     "Standard Library Reference",
#     "Best Practices & FAQs"
# ]

# Features List (for display)
FEATURES = [
    "Instant access to CSS info",
    "AI-powered intelligent responses", 
    "No configuration needed",
    "Real-time answers to CSS questions",
    "Easy website integration",
    "Mobile-friendly interface"
]

# ===== TO CUSTOMIZE FOR A DIFFERENT WEBSITE =====
# 1. Change TARGET_URLS to your website URLs
# 2. Update ALLOWED_DOMAINS to match your website domain  
# 3. Modify BOT_INSTRUCTION to match your website's purpose
# 4. Update CHATBOT_NAME, DESCRIPTION, and other text
# 5. Restart the server

# Example for a different website:
# CHATBOT_NAME = "Company Support Assistant"
# TARGET_URLS = ["https://yourcompany.com", "https://yourcompany.com/docs"]
# ALLOWED_DOMAINS = ["yourcompany.com"]
# BOT_INSTRUCTION = "Help users with company products and services..."

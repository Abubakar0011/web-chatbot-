import sys
from urllib.parse import urlparse
from flow import intelligent_query_handler

def get_domain_from_url(url):
    """Extract domain from URL for allowed_domains"""
    parsed = urlparse(url)
    return parsed.netloc.lower()

def main():
    # Get command line arguments
    if len(sys.argv) < 3:
        print("Usage: python main.py <start_url1> [start_url2] ... '<initial_question>' [instruction]")
        print("Example: python main.py https://example.com 'What is your return policy?'")
        sys.exit(1)
    
    # Argument parsing logic...
    if len(sys.argv) >= 4 and not sys.argv[-1].startswith(('http://', 'https://')):
        start_urls = sys.argv[1:-2]
        initial_question = sys.argv[-2]
        instruction = sys.argv[-1]
    else:
        start_urls = sys.argv[1:-1]
        initial_question = sys.argv[-1]
        instruction = "Provide helpful and accurate answers based on the website content."
    
    # Validate URLs
    for url in start_urls:
        if not url.startswith(('http://', 'https://')):
            print(f"Error: '{url}' is not a valid URL. URLs must start with http:// or https://")
            sys.exit(1)
    
    # Use the primary URL for simplicity
    primary_url = start_urls[0]
    
    # --- Conversational Loop with Intelligent Query Handling ---
    conversation_history = []
    is_first_run = True
    
    while True:
        if is_first_run:
            current_question = initial_question
            is_first_run = False
        else:
            try:
                current_question = input("\nAsk a follow-up question (or press Ctrl+C to exit): ")
                if not current_question.strip():
                    continue
            except (EOFError, KeyboardInterrupt):
                print("\n\nExiting.")
                break

        print(f"\n=== Answering: '{current_question}' ===")
        print("=" * 50)

        # Use the intelligent query handler
        try:
            answer = intelligent_query_handler(
                url=primary_url,
                message=current_question,
                instruction=instruction,
                max_iterations=3,
                max_pages_total=20,
                max_content_chars=8000,
                max_urls_per_iteration=3
            )
            
            print("\n" + "=" * 50)
            print("Final Answer:")
            print(answer)
            
            # Add to conversation history
            conversation_history.append({
                "user": current_question,
                "bot": answer
            })
            
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try asking your question again.")

if __name__ == "__main__":
    main()

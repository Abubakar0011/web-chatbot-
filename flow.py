from pocketflow import Flow
from nodes import (CrawlAndExtract, AgentDecision, DraftAnswer,
                   analyze_query_complexity, get_cached_css_knowledge,
                   answer_from_cached_knowledge)


def create_support_bot_flow():
    """Create and return an AI support bot flow."""
    # Create nodes
    crawl_node = CrawlAndExtract(max_retries=3, wait=10)
    agent_node = AgentDecision(max_retries=3, wait=10)
    draft_answer_node = DraftAnswer(max_retries=3, wait=10)
    
    # Connect nodes with transitions
    crawl_node >> agent_node
    agent_node - "explore" >> crawl_node  # Loop back for more exploration
    agent_node - "answer" >> draft_answer_node  # Go to answer generation
    
    # Create flow starting with crawl node
    return Flow(start=crawl_node)


def intelligent_query_handler(url, message, instruction,
                              max_iterations=3, max_pages_total=20,
                              max_content_chars=8000,
                              max_urls_per_iteration=3):
    """
    Intelligent query handler that decides whether to crawl or answer directly.
    This is the main entry point for smart query processing.
    """
    print(f"=== Analyzing Query: '{message}' ===")
    
    # Step 1: Analyze query complexity and decide if crawling is needed
    analysis = analyze_query_complexity(message)
    
    print("🧠 Query Analysis:")
    print(f"   - Needs Crawling: {analysis['needs_crawling']}")
    print(f"   - Confidence: {analysis['confidence']}")
    print(f"   - Reasoning: {analysis['reasoning']}")
    
    # Step 2: If no crawling needed, return direct answer
    if not analysis['needs_crawling']:
        if analysis['direct_answer']:
            print("✅ Providing direct answer (no crawling needed)")
            return analysis['direct_answer']
        else:
            print("✅ Using cached knowledge (no crawling needed)")
            cached_knowledge = get_cached_css_knowledge()
            return answer_from_cached_knowledge(message, cached_knowledge)
    
    # Step 3: If crawling is needed, proceed with normal flow
    print("🕷️ Proceeding with web crawling for detailed information...")
    
    # Extract domain from URL for allowed_domains
    from urllib.parse import urlparse
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.lower()
    
    # Initialize shared state for the flow (matching original structure)
    shared = {
        "url": url,
        "user_question": message,
        "instruction": instruction,
        "query_analysis": analysis,  # Store the analysis result
        "allowed_domains": [domain],  # Required by the flow
        "all_discovered_urls": [url],
        "url_content": {},
        "visited_urls": set(),
        "url_graph": {},
        "conversation_history": [],
        "urls_to_process": [0],  # Start with the initial URL
        
        # Configuration parameters
        "max_iterations": max_iterations,
        "max_pages": max_pages_total,  # Note: different field name
        "content_max_chars": max_content_chars,  # Note: different field name
        "max_urls_per_iteration": max_urls_per_iteration,
        "current_iteration": 0,
        "final_answer": None
    }
    
    # Use the existing flow
    flow = create_support_bot_flow()
    flow.run(shared)
    
    # Return the final answer from the shared state
    final_answer = shared.get("final_answer",
                              "I apologize, but I couldn't generate a proper "
                              "response. Please try again.")
    return final_answer


support_bot_flow = create_support_bot_flow()

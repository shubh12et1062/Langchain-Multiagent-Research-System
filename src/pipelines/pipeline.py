from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain,
)


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # Step 1 - Search
    print("\n" + "=" * 50)
    print("Step 1 - Search agent is working ...")
    print("=" * 50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_results"] = search_result["messages"][-1].content
    print("\nSearch results\n", state["search_results"])

    # Step 2 - Read sources
    print("\n" + "=" * 50)
    print("Step 2 - Reader agent is scraping top resources ...")
    print("=" * 50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Find usable evidence about {topic!r} in the search results below. "
                "Use scrape_url to read the most relevant page. If it returns an error, "
                "a parked page, or unrelated text, try the next URL from a different domain. "
                "For any usable page, report its URL and the evidence you found. "
                "If none is usable, say so explicitly.\n\n"
                f"Search results:\n{state['search_results']}",
            )
        ]
    })

    for message in reader_result["messages"]:
        if message.type == "ai" and message.tool_calls:
            for call in message.tool_calls:
                print("Tool call", call["name"], call["args"])
        elif message.type == "tool":
            print("Tool output", str(message.content)[:300])

    state["scraped_content"] = reader_result["messages"][-1].content
    print("\nReader findings\n", state["scraped_content"])

    # Step 3 - Write the report from the reader's findings
    print("\n" + "=" * 50)
    print("Step 3 - Writer is drafting the report ...")
    print("=" * 50)

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": state["scraped_content"],
    })

    print("\nFinal report\n", state["report"])

    # Step 4 - Critique the report
    print("\n" + "=" * 50)
    print("Step 4 - Critic is reviewing the report ...")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"],
    })

    print("\nCritic feedback\n", state["feedback"])

    return state
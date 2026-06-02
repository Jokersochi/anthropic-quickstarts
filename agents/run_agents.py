"""Demo script: Server Tools Agent using Anthropic's native web search and code execution."""

import os
import sys


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable is not set.")
        print("  export ANTHROPIC_API_KEY='your-key-here'")
        sys.exit(1)

    # Allow running from the agents/ directory directly
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    from agents.agent import Agent, ModelConfig
    from agents.tools.code_execution import CodeExecutionServerTool
    from agents.tools.think import ThinkTool
    from agents.tools.web_search import WebSearchServerTool

    agent = Agent(
        name="ServerToolsAgent",
        system=(
            "You are a helpful research assistant. Use web search to find "
            "current information and code execution to perform calculations "
            "or data analysis. Think carefully before responding."
        ),
        tools=[
            ThinkTool(),
            WebSearchServerTool(),
            CodeExecutionServerTool(),
        ],
        config=ModelConfig(
            model="claude-opus-4-8",
            max_tokens=4096,
        ),
        verbose=True,
    )

    query = (
        "Search for the current population of Tokyo, Japan. "
        "Then use code execution to calculate what percentage of "
        "Japan's total population (~125 million) lives in Tokyo."
    )

    print(f"\nQuery: {query}")
    print("=" * 60)

    response = agent.run(query)

    print("\n" + "=" * 60)
    print("Final response:")
    for block in response.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()

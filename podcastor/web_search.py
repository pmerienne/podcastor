"""
Web Search Module

This module uses PydanticAI with DuckDuckGo Search Tool to fetch relevant resources
for podcast generation.
"""

from pydantic_ai import Agent
from pydantic_ai.common_tools.duckduckgo import duckduckgo_search_tool


async def search_resources(topic: str) -> str:
    """
    Search for relevant resources about a given topic using DuckDuckGo.

    This function uses PydanticAI with DuckDuckGo search to find and synthesize
    relevant information about a topic. The AI agent searches the web and compiles
    the findings into a comprehensive resource string.

    Args:
        topic: The topic to search for

    Returns:
        str: A single string containing all relevant resources and information found

    Example:
        >>> resources = await search_resources("quantum computing")
        >>> print(resources)
        "Quantum computing is a type of computing that uses quantum mechanics..."
    """
    # Create an agent with DuckDuckGo search tool
    search_agent = Agent(
        "openai:gpt-4o-mini",
        tools=[duckduckgo_search_tool()],
        system_prompt="""You are a research assistant that searches for information and synthesizes it.

Your task is to:
1. Search for relevant information about the given topic using the available search tools
2. Analyze the search results
3. Compile a comprehensive summary of the most relevant and reliable information
4. Return a well-structured string containing all relevant resources and key findings

The output should be informative and factual, suitable for generating a podcast script.
Focus on credible sources and ensure the information is accurate and up-to-date.
Format the output as a clear, organized text with sections for different aspects of the topic.""",
    )

    # Run the search agent
    result = await search_agent.run(
        f"Search for comprehensive information about: {topic}. "
        f"Find key facts, explanations, examples, and relevant context."
    )

    return result.output

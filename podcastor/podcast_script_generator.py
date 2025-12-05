"""
Podcast Script Generator Module

This module uses PydanticAI to generate podcast scripts based on user topics or questions.
"""

from pathlib import Path
import re

from pydantic import BaseModel
from pydantic_ai import Agent


class PodcastScript(BaseModel):
    """Model for a generated podcast script."""

    title: str
    introduction: str
    main_content: str
    conclusion: str

    def to_markdown(self) -> str:
        """
        Format the podcast script as Markdown.

        Returns:
            str: Formatted script in Markdown format
        """
        output_content = f"# {self.title}\n\n"
        output_content += "---\n\n"
        output_content += "## Introduction\n\n"
        output_content += self.introduction + "\n\n"
        output_content += "## Main Content\n\n"
        output_content += self.main_content + "\n\n"
        output_content += "## Conclusion\n\n"
        output_content += self.conclusion + "\n\n"
        output_content += "---\n"
        return output_content

    def to_full_text(self):
        return f"{self.introduction}\n\n{self.main_content}\n\n{self.conclusion}"

    def get_file_prefix(self) -> str:
        """
        Generate a file prefix from the title by removing special characters.

        Returns:
            str: A sanitized filename prefix
        """
        # Replace spaces with underscores and remove special characters
        prefix = re.sub(r"[^\w\s-]", "", self.title)
        prefix = re.sub(r"[\s]+", "_", prefix)
        return prefix.strip("_").lower()


SYSTEM_PROMPT_FILE = Path(__file__).parent / "script_generator.prompt.md"
SYSTEM_PROMPT = SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")


# Initialize the PydanticAI agent
podcast_agent = Agent(
    "openai:gpt-4o-mini",
    output_type=PodcastScript,
    instructions=SYSTEM_PROMPT,
)


async def generate_script(
    topic: str, duration_minutes: int = 1, resources: str = ""
) -> PodcastScript:
    """
    Generate a podcast script based on a given topic or question.

    Args:
        topic: The topic or question to generate a podcast script about
        duration_minutes: Target duration of the podcast in minutes (default: 1)
        resources: Additional resources and context from web search (default: "")

    Returns:
        PodcastScript: A structured podcast script with title, intro, content, and conclusion

    Example:
        >>> script = await generate_podcast_script("What is quantum computing?", 5, resources)
        >>> print(script.title)
        "Demystifying Quantum Computing"
    """
    user_prompt = f"Create a {duration_minutes}-minute podcast script about: {topic}"
    if resources:
        user_prompt += f"\n\nUse the following resources as reference:\n{resources}"
    result = await podcast_agent.run(user_prompt)
    return result.output

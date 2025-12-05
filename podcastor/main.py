"""
Podcastor Main Module

Main entry point for the Podcastor application - an AI-powered podcast generator.
"""

import uuid
from dotenv import load_dotenv

load_dotenv()

from pathlib import Path
import tempfile
import asyncio
import typer

from podcastor import text_to_speech, podcast_script_generator, web_search


app = typer.Typer()


@app.command()
def main(
    topic: str = typer.Argument(..., help="The topic or question for the podcast"),
    duration_minutes: int = typer.Argument(
        1, help="Duration of the podcast in minutes"
    ),
    skip_audio: bool = typer.Option(
        False, "--skip-audio", help="Skip audio generation"
    ),
):
    """
    Generate a podcast from user input.

    Example:
        python -m podcastor.main "What is quantum computing?" 5
        python -m podcastor.main "What is quantum computing?" 5 --skip-audio
    """
    asyncio.run(_main_async(topic, duration_minutes, skip_audio))


async def _main_async(topic: str, duration_minutes: int, skip_audio: bool):
    """Async implementation of the main command."""
    try:

        # Search for resources about the topic
        print(f"🔍 Searching for resources about: {topic}")
        print("=" * 60)
        resources = await web_search.search_resources(topic)
        resources_path = Path(tempfile.gettempdir()) / f"{uuid.uuid4()}.md"
        with open(resources_path, "w", encoding="utf-8") as f:
            f.write(resources)
        print(f"✅ Resources found and compiled ({resources_path})")

        # Generate the podcast script
        print(f"\n🎙️  Generating podcast script for: {topic}")
        print("=" * 60)
        script = await podcast_script_generator.generate_script(
            topic, duration_minutes, resources
        )
        script_path = Path(tempfile.gettempdir()) / f"{script.get_file_prefix()}.md"
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(script.to_markdown())
        print(f"✅ Podcast script successfully generated to {script_path}")

        # Generate audio from the script
        if not skip_audio:
            print("\n🔊 Generating podcast audio...")
            audio_path = Path(tempfile.gettempdir()) / f"{script.get_file_prefix()}.mp3"
            await text_to_speech.synthesize_text(script.to_full_text(), audio_path)
            print(f"✅ Podcast audio successfully generated to {audio_path}")
        else:
            print("⏭️  Audio generation skipped")
        print("✅ Podcast generated successfully!")

    except Exception as e:
        print(f"❌ Error generating podcast: {e}")
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()

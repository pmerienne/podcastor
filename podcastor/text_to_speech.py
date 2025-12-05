import logging
from pathlib import Path
from typing import List

import edge_tts
from edge_tts.typing import Voice

logger = logging.getLogger(__name__)


async def get_available_voices() -> List[Voice]:
    """Get list of available Edge TTS voices.

    Returns:
        List of voice dictionaries with metadata
    """
    logger.info("Fetching available Edge TTS voices...")
    return await edge_tts.list_voices()


async def synthesize_text(
    text: str,
    output_path: Path,
    voice: str = "fr-FR-DeniseNeural",
    rate: str = "+0%",
    pitch: str = "+0Hz",
) -> Path:
    """Synthesize text to speech and save as audio file."""
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await communicate.save(str(output_path))
    return Path(output_path)

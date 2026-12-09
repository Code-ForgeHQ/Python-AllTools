"""Example plugin implementation."""

from __future__ import annotations

from python_alltools.core.registry import ToolRegistry, ToolSpec


def count_words(text: str) -> dict[str, int]:
    """Return word and character counts for input text."""
    return {"words": len(text.split()), "characters": len(text)}


class WordCountPlugin:
    """Register the example text analysis tool."""

    name = "word-count"

    def register(self, registry: ToolRegistry) -> None:
        registry.register(
            ToolSpec(
                "text.word_count",
                count_words,
                "Count words and characters in text.",
                "text",
                ("example", "text"),
            )
        )

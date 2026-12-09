"""HTML output helpers with explicit escaping boundaries."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape


def escape_text(value: object) -> str:
    """Escape a value for HTML text or a quoted attribute."""
    return escape(str(value), quote=True)


@dataclass(frozen=True, slots=True)
class HTMLDocument:
    """Minimal HTML document container.

    body_html is treated as trusted markup and inserted unchanged. Escape untrusted
    content with escape_text before composing it into the body.
    """

    title: str
    body_html: str
    language: str = "en"

    def render(self) -> str:
        """Render a complete HTML5 document."""
        title = escape_text(self.title)
        language = escape_text(self.language)
        return (
            "<!doctype html>\n"
            f'<html lang="{language}">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{title}</title>\n</head>\n"
            f"<body>\n{self.body_html}\n</body>\n</html>\n"
        )

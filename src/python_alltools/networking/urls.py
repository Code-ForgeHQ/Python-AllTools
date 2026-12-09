"""URL parsing, validation, and DNS resolution helpers."""

from __future__ import annotations

import socket
from dataclasses import asdict, dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True, slots=True)
class URLInfo:
    """Normalized components of an absolute HTTP(S) URL."""

    scheme: str
    host: str
    port: int | None
    path: str
    query: str
    fragment: str

    def to_dict(self) -> dict[str, str | int | None]:
        """Return URL components."""
        return asdict(self)


def inspect_url(url: str) -> URLInfo:
    """Parse an absolute HTTP(S) URL and reject embedded credentials."""
    parsed = urlsplit(url)
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.hostname:
        raise ValueError("Expected an absolute HTTP or HTTPS URL")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("URLs containing embedded credentials are not accepted")
    try:
        port = parsed.port
    except ValueError as exc:
        raise ValueError(f"Invalid URL port: {exc}") from exc
    return URLInfo(
        parsed.scheme.lower(), parsed.hostname.encode("idna").decode("ascii").lower(),
        port, parsed.path or "/", parsed.query, parsed.fragment,
    )


def resolve_host(hostname: str, *, port: int = 443) -> tuple[str, ...]:
    """Resolve a hostname and return unique IP addresses in resolver order."""
    if not hostname or any(character.isspace() for character in hostname):
        raise ValueError("hostname must be a non-empty host name")
    if not 1 <= port <= 65535:
        raise ValueError("port must be between 1 and 65535")
    records = socket.getaddrinfo(hostname, port, type=socket.SOCK_STREAM)
    return tuple(dict.fromkeys(record[4][0] for record in records))

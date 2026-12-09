"""A bounded HTTP client built on urllib."""

from __future__ import annotations

import urllib.error
import urllib.request
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True, slots=True)
class HTTPResponse:
    """A bounded HTTP response."""

    status: int
    headers: dict[str, str]
    body: bytes
    url: str

    def text(self, encoding: str = "utf-8") -> str:
        """Decode the response body."""
        return self.body.decode(encoding, errors="replace")


def request(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    data: bytes | str | None = None,
    timeout: float = 10.0,
    max_bytes: int = 1_048_576,
) -> HTTPResponse:
    """Send HTTP(S) with a timeout and response-size limit.

    Redirect behavior follows urllib defaults. This client is not an SSRF protection layer;
    applications processing untrusted URLs must apply destination and network policy themselves.
    """
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("Only absolute HTTP and HTTPS URLs are supported")
    if timeout <= 0 or max_bytes <= 0:
        raise ValueError("timeout and max_bytes must be greater than zero")
    payload = data.encode("utf-8") if isinstance(data, str) else data
    req = urllib.request.Request(
        url, data=payload, headers=headers or {}, method=method.upper()
    )
    try:
        response = urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        body = response.read(max_bytes + 1)
        if len(body) > max_bytes:
            raise ValueError(f"Response exceeds max_bytes ({max_bytes})")
        response_headers = {key.lower(): value for key, value in response.headers.items()}
        return HTTPResponse(int(response.status), response_headers, body, response.geturl())

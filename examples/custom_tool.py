"""Register an application-specific tool through the SDK runtime."""

from python_alltools.core.registry import ToolSpec
from python_alltools.sdk import Client


def slugify(value: str) -> str:
    """Create a basic lowercase hyphenated slug."""
    return "-".join(value.lower().split())


def main() -> None:
    with Client() as client:
        client.session.registry.register(
            ToolSpec("text.slugify", slugify, "Convert text into a URL-friendly slug.", "text")
        )
        result = client.run("text.slugify", value="Python AllTools Platform")
        print(result.output if result.ok else result.error)


if __name__ == "__main__":
    main()

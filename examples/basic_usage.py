"""Run built-in Python AllTools operations."""

from python_alltools import Client


def main() -> None:
    with Client() as client:
        print("Available tools:")
        for name in client.list_tools():
            print(f" - {name}")
        result = client.run("math.describe", values=[3, 5, 8, 13, 21])
        if not result.ok:
            raise RuntimeError(result.error)
        print("\nStatistics:")
        print(result.output)


if __name__ == "__main__":
    main()

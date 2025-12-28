"""Core code for the example project."""

def greet(name: str) -> str:
    """Return a friendly greeting for `name`."""
    return f"Hello, {name}!"


def main() -> None:
    name = input("Your name: ")
    print(greet(name))


if __name__ == "__main__":
    main()

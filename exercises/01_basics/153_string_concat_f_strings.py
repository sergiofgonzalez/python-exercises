"""Illustrate how to concatenate f-strings into a single string."""


def main() -> None:
    """Application entry point."""
    settings = {
        "font_size": "large",
        "font": "Arial",
        "color": "black",
        "align": "center",
    }

    result = (
        f"font-size={settings['font_size']}, "
        f"font={settings['font']}, "
        f"color={settings['color']}, "
        f"align={settings['align']}"
    )
    print(f"{result = }")
    print("=" * 50)


if __name__ == "__main__":
    main()

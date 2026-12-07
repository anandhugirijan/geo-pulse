
import html
import re
import unicodedata


def clean_response_text(text):

    if not isinstance(text, str):
        return ""

    # Decode HTML entities
    text = html.unescape(text)

    # Normalise Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Remove Markdown images
    text = re.sub(
        r"!\[[^\]]*\]\([^)]*\)",
        " ",
        text
    )

    # Preserve visible Markdown link text
    text = re.sub(
        r"\[([^\]]+)\]\([^)]*\)",
        r"\1",
        text
    )

    # Remove standalone URLs
    text = re.sub(
        r"https?://[^\s<>]+",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove URLs starting with www
    text = re.sub(
        r"\bwww\.[^\s<>]+",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove HTML tags
    text = re.sub(
        r"<[^>]+>",
        " ",
        text
    )

    # Remove Markdown formatting
    text = re.sub(
        r"\*\*|__|~~|`",
        "",
        text
    )

    # Remove Markdown heading markers
    text = re.sub(
        r"(?m)^\s*#{1,6}\s+",
        "",
        text
    )

    # Normalise horizontal whitespace
    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    # Remove excessive blank lines
    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    return text.strip()

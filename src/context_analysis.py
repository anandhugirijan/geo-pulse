
import re

# Common ambiguous brand aliases
AMBIGUOUS_ALIASES = {
    "apple": [
        "fruit",
        "breakfast",
        "orchard",
        "apple juice",
        "apple pie",
        "apple tree",
        "ate an apple",
        "eat an apple"
    ],

    "galaxy": [
        "stars",
        "universe",
        "astronomy",
        "milky way",
        "telescope",
        "billions of stars"
    ],

    "pixel": [
        "dead pixel",
        "damaged pixel",
        "stuck pixel",
        "individual pixel"
    ]
}


def is_valid_brand_context(text, match):

    alias = match.group().casefold()

    if alias not in AMBIGUOUS_ALIASES:
        return True

    # Extract the sentence containing the match
    start = match.start()
    end = match.end()

    left = re.split(
        r"[.!?\n]",
        text[:start]
    )[-1]

    right = re.split(
        r"[.!?\n]",
        text[end:]
    )[0]

    context = (
        left + match.group() + right
    ).casefold()

    # Check for unrelated meanings
    for keyword in AMBIGUOUS_ALIASES[alias]:

        pattern = (
            r"\b" + re.escape(keyword) + r"\b"
        )

        if re.search(pattern, context):
            return False

    return True

"""Write a short DIY perfume recipe inspired by Libre's public notes.

The entry is an original interpretation for one 30 ml bottle, not the
proprietary formula. Running this module writes the recipe as UTF-8
text to /output/entry.txt.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Libre-inspired, one 30 ml bottle (original interpretation, not the proprietary formula). "
    "Top: lavender 0.5 g, mandarin 0.5 g, blackcurrant bud accord 0.3 g, petitgrain 0.2 g. "
    "Heart: lavender 0.4 g, orange blossom 0.8 g, jasmine 0.8 g. "
    "Base: musk 0.8 g, vanilla 0.6 g, cedar 0.6 g, synthetic ambergris accord 0.5 g. "
    "Perfumer's alcohol 24 g. "
    "Stir the oils in a clean glass beaker, pour into an amber bottle, cap and macerate in a dark cupboard 2-4 weeks, swirling every few days. "
    "Stir in the alcohol, rest one more week, filter through a coffee filter into a spray bottle. "
    "Safety: patch-test one drop on the inner elbow, wait 24 hours, and stop if redness or itching appears."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 800


def write_entry(path: Path = OUTPUT_PATH, text: str = ENTRY_TEXT) -> Path:
    """Validate the entry and write it to ``path`` as UTF-8.

    The text must be a non-blank string of 1 to 800 characters, matching
    the bounty limit. Parent directories are created as needed so the
    default ``/output/entry.txt`` works in a fresh container.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Entry must be a non-blank string.")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"Entry must be between 1 and {MAX_CHARS} characters; got {len(text)}."
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main() -> None:
    output = write_entry()
    print(f"Wrote {len(ENTRY_TEXT)} characters to {output}")


if __name__ == "__main__":
    main()

"""Write one funny late excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Sorry I'm late, a goose stole my office badge, marched me to its nest, "
    "and made me sit on its eggs while it went to HR to report me."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-199 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    # The file content is the sentence plus one trailing newline, so the
    # sentence itself must fit with that newline inside the cap too.
    if len(text) + 1 > 199:
        raise ValueError("entry plus newline exceeds 199 characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one terminal punctuation mark, at the end,
    # and no sentence-ending punctuation hiding earlier in the line.
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    body = text[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

"""Empty Mug, 3 PM: one text, under 160 characters.

The mug has been sitting on the desk since the morning coffee ran out.
At 3 PM it texts its owner. The joke needs three things to land in one
glance: the mug's voice (thirsty, dramatic, stuck), the 3 PM timing,
and a final turn that is specific enough not to read like a generic
complaint about being empty.

Draft notes (kept so the choice is auditable):
- "I'm empty" alone is the generic line every entrant writes.
- A refill framed as a rescue / emergency call gives the mug a role.
- The strongest turn found: the mug has started licking its own
  coffee ring for flavor, which is specific, visual and a little sad.
"""

import os

# Second draft: the stapler-secrets ending was a second joke competing
# with the rescue line, so it is cut. The replacement ending keeps one
# clean turn -- the mug threatening to be filled with pens, the fate
# every retired desk mug fears -- and lands the laugh on the last words.
TEXT = (
    "It's 3 PM and I'm licking my own coffee ring for flavor. "
    "This isn't a refill request, it's a rescue. Bring coffee "
    "before someone fills me with pens."
)


def check(text: str) -> str:
    """Fail loudly here rather than at the sealed gate."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > 160:
        raise ValueError(f"entry text is {len(text)} characters, over 160")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(check(TEXT))


if __name__ == "__main__":
    main()

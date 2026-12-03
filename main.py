"""Write the one-line late-for-work excuse to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no input.

The line was chosen against the published judge brief: it reads like a
real excuse given to a boss, lands its laugh in one read with nothing
after it, keeps a straight face, and uses a premise the rest of the
field is unlikely to touch (no alarm, no traffic, no dog). Candidates
considered included a grandmother packing food like an emigration, a
staring contest with a neighbour's cat, and a proud early arrival who
watched his own train leave. The mistaken-uncle line won: the wave
explains the trap, and the knee surgery is the cost of politeness,
paid in full before work.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late, I waved at a stranger I mistook for my uncle "
    "and now I know everything about his knee surgery."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-empty line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

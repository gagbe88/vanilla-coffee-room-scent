from pathlib import Path

ENTRY = """Vanilla Coffee Simmer Pot

Scent: warm vanilla and toasted coffee with a soft cinnamon edge.

You need 3 cups of water, 2 tablespoons of ground coffee, 1 tablespoon of vanilla extract, 1 cinnamon stick, 1 tablespoon of brown sugar, and the peel of half an orange.

1. Put the water, coffee, cinnamon, sugar, and orange peel in a small saucepan.
2. Stir in the vanilla and set the pan over low heat.
3. Bring it to a gentle simmer, not a rolling boil.
4. Hold it there for 45 minutes and add a splash of water if the pan looks dry.
5. Turn off the heat and let the pan cool fully before you pour it out.

Keep the pan in the kitchen and never leave it unwatched."""

TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def write_entry(text: str) -> Path:
    for target in TARGETS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or output")


def main() -> None:
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

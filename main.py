from pathlib import Path

RECIPE_STEPS = (
    "Iced matcha latte (350g glass): sift 4g ceremonial matcha into a bowl, "
    "add 60g water at 80C, whisk in a fast W motion 20 seconds until glossy "
    "with fine foam. Stir 12g honey or sugar syrup into 180g cold whole milk. "
    "Fill the glass with 90g ice, pour the milk in, then float the matcha "
    "slowly over the back of a spoon for clean layers."
)

RATIO_TIP = (
    "Tip: keep the ratio near 1g matcha to 45g milk and never use boiling "
    "water, which turns matcha bitter; stir once before drinking."
)

ENTRY = " ".join((RECIPE_STEPS, RATIO_TIP))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

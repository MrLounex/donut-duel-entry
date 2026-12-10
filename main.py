"""Donut Duel entry: writes one beginner donut recipe."""
import os

LINE = (
    "Brown Butter Vanilla Donuts (makes 8): Whisk 250g flour, 50g sugar, 7g instant yeast, "
    "and 5g salt. Add 120ml warm milk, 1 egg, and 40g melted butter; knead 8 minutes until smooth. "
    "Cover and rise 60 minutes. Roll to 1.5cm thick, cut 8 rings, rest 20 minutes. Fry in 175C oil "
    "60-90 seconds per side until golden; drain on a rack. Glaze: whisk 120g powdered sugar, 30ml milk, "
    "5ml vanilla, and a pinch of salt; dip warm donuts, let set 10 minutes, and serve."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

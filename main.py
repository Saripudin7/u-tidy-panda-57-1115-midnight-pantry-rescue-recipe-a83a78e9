# SPDX-License-Identifier: MIT
"""Write the midnight pantry rescue recipe card to /output/entry.txt (stdlib only)."""
import pathlib

CARD = """MIDNIGHT RESCUE: CHILLI-GARLIC BUTTER NOODLES (1 cook, 10 min)

Need: 100 g spaghetti/instant noodles; 2 tbsp butter (or oil);
3 garlic cloves, sliced; 1 tsp chilli flakes; 1 tbsp soy sauce;
1 tsp sugar; 1 egg; 80 g frozen peas; black pepper. No peas/egg? Skip.

1. Boil noodles in salted water 1 min LESS than packet time.
   Save 120 ml (1/2 cup) cooking water before draining.
2. Melt butter on LOW. Garlic + chilli in, 2 min to pale gold,
   never brown - burnt garlic turns bitter.
3. Soy + sugar in; bubble 20 seconds into a glaze.
4. Noodles + peas + 60 ml saved water in. Toss on medium
   1-2 min till glossy; splash more water if dry.
5. Push noodles aside, scramble egg in the gap 30 seconds,
   fold through, pepper well. Eat from the pan.

Pro tip: saved pasta water IS the sauce - its starch makes
butter-soy cling like a glaze. Tap water only makes soup.
"""

DST = pathlib.Path("/output/entry.txt")


def main() -> None:
    text = CARD
    assert 600 <= len(text) <= 950, f"card is {len(text)} chars, want 600-950"
    assert text.strip(), "card must not be blank"
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

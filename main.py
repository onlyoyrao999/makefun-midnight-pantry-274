"""Midnight Pantry Rescue: writes one recipe card to /output/entry.txt.

Card is 600-950 characters (gate cap 1000), multi-line, with exact
ratios, a step-by-step method and one pro tip.
"""
import os

CARD = """MIDNIGHT MISO-PEANUT NOODLES (serves 1, 12 min, one pan)
Fridge bare? Cupboard rescue:

NEED: 80g spaghetti/instant noodles; 1 egg; 1 tbsp peanut butter; 2 tsp white miso (or 1 tsp soy + pinch sugar); 1 tsp each honey, vinegar, oil; 1/2 tsp chilli flakes; 1 sliced garlic clove; optional peas, spring onion, sesame.

METHOD
1. Boil noodles in salted water, 1 min shy of packet time. Save 250ml cooking water; drain.
2. In your bowl, whisk peanut butter, miso, honey, vinegar, chilli + 3 tbsp hot noodle water till glossy.
3. Fry garlic in oil on medium, 30 sec to pale gold (peas/veg: +1 min).
4. Noodles back in with 100ml noodle water; toss 60-90 sec till shiny. Splash more water if clumping.
5. Off heat, tip onto sauce, toss. Crown with a 6.5-min egg, sesame, spring onion.

PRO TIP: Loosen sauce off-heat with starchy noodle water, never plain - it clings like a restaurant sauce, not a puddle. Taste last: miso saltiness varies wildly.
"""

def main():
    assert 600 <= len(CARD) <= 950, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)

if __name__ == "__main__":
    main()

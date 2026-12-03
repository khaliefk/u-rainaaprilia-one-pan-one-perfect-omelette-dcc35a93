import os

ENTRY = """Mushroom Gruyere Omelette (serves 1)
3 eggs (150g), 1 tbsp milk, 1/2 tsp salt, 1/4 tsp pepper, 1 tbsp butter, 80g mushrooms sliced, 30g spinach, 40g Gruyere grated, 1 tsp chives.
1. Whisk eggs, milk, salt, pepper 30 sec. Rest 2 min.
2. Medium heat, 20cm nonstick pan. Melt 1/2 butter, fry mushrooms 3 min till golden. Spinach 30 sec till wilted. Plate it.
3. Wipe pan, medium-low. Melt rest butter till foaming, nutty. Add eggs, stir small circles 20 sec, shake pan.
4. Same heat, cook 60-90 sec till edges set, centre glossy, base gold. Add filling + Gruyere to one half.
5. Fold, cook 20 sec. Slide to warm plate, rest 1 min, add chives. Melty centre.
Variations: 1) Miso sesame: whisk 1 tsp white miso into eggs, top spring onion + 1/2 tsp sesame. 2) Kimchi cheddar: fry 40g squeezed kimchi with mushrooms; cheddar for Gruyere.
Tips: 1) Room-temp eggs, brief whisk: air for fluff. 2) Medium-low, fold glossy: carryover sets centre, no rubber. 3) Foaming butter, warm-plate rest: golden, tender.
"""

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"gate fail: {len(text)} chars"
    assert text.strip(), "gate fail: whitespace only"
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {out}: {len(text)} chars")

if __name__ == "__main__":
    main()

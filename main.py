import os
from pathlib import Path

LINES = []
LINES.append(
    "IKAN KUAH KUNING AMBON (4 servings, 25 min): "
    "turmeric-gold fish soup, lime-bright, kemangi-fragrant."
)
LINES.append(
    "700g firm fish steaks (mackerel/tuna); 1 lime, juiced; "
    "3 tsp salt, divided. Blend: 5 garlic cloves, 7 shallots, "
    "2cm ginger, 3cm turmeric, 6 bird's-eye chillies, 4 candlenuts. "
    "Also: 2 tbsp oil, lemongrass (2 stalks, bruised), 1.2L water, "
    "kaffir lime leaves (3, torn), tomato (1, wedged), "
    "1 tsp sugar, 40g kemangi leaves."
)
LINES.append(
    "1. Coat fish using 1 tsp salt and half the lime juice; "
    "rest 10 min, rinse."
)
LINES.append(
    "2. In oil, cook paste at medium heat, stirring 5 min, "
    "until deep yellow, oil beading at edges. "
    "Add lemongrass and lime leaves, 1 min."
)
LINES.append(
    "3. Pour in water with sugar and remaining salt; simmer 8 min. "
    "Broth should taste savoury, spiced."
)
LINES.append(
    "4. Bare simmer only: poach fish in one layer 6-8 min, "
    "tomato in for final 2, until opaque and flaking at a nudge."
)
LINES.append(
    "5. Kill heat; fold in kemangi and remaining lime, "
    "cover 30 seconds. Lime first, turmeric heat after. "
    "Serve hot, broth spooned over each steak."
)


def main():
    entry = "\n".join(LINES) + "\n"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry, end="")


if __name__ == "__main__":
    main()

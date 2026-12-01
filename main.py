#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — entry 1.

Writes the miso-butter corn chicken ramen recipe to /output/entry.txt.
Python 3.13 standard library only.
"""

import os

ENTRY = (
    "One pack chicken ramen. Broth boost: 1 tsp white miso, 1 tsp butter, "
    "1/2 tsp soy sauce, 1/4 tsp chilli oil, squeeze of lime. Protein: 1 egg, "
    "soft-boiled 6 1/2 min. Vegetables: 60 g frozen corn, 2 spring onions "
    "sliced. Toppings: 1 tsp toasted sesame seeds, chilli oil. Cook: 400 ml "
    "water, boil noodles 3 min, stir in seasoning + miso + butter; add corn "
    "last 1 min. Rest 1 min, top with halved egg, onions, seeds. Variations: "
    "swap miso for 1 tsp gochujang; swap corn for 60 g peas + mint. Tips: (1) "
    "never drain - the starch thickens the broth; (2) egg in cold water, then "
    "ice bath, peels clean; (3) add chilli oil off the heat so it stays "
    "fragrant, not bitter."
)


def main() -> None:
    # Gate check: the sealed scorer requires UTF-8 text of 1-1000 chars,
    # not only white space. Fail loudly here rather than shipping invalid.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry is only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

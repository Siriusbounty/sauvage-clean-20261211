"""Sauvage at home: an original inspired-by DIY recipe, not the commercial formula."""

import os

RECIPE = (
    "Inspired-by Sauvage-style DIY (not Dior's commercial formula). "
    "Concentrate, 10 ml: bergamot FCF 1.5 ml, Sichuan pepper essential oil 0.3 ml, "
    "lavender 0.8 ml, star anise 0.15 ml, ambroxan (Ambrox Super) 2.0 ml, "
    "vanillin 0.2 g dissolved, Hedione 1.0 ml, DPG to 10 ml. "
    "Order: base first - ambroxan, vanillin and DPG; then the heart - lavender, "
    "star anise and Hedione; top last - bergamot and Sichuan pepper. "
    "Macerate 14 days in the dark, shaking daily, then dilute to 15% in perfumer's alcohol. "
    "Safety: bergamot FCF avoids phototoxicity; patch test first; alcohol is flammable; "
    "blend with ventilation; store away from heat and children; never spray on irritated skin."
)


def write_recipe() -> None:
    destination = "/output/entry.txt"
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as recipe_file:
        recipe_file.write(RECIPE)


if __name__ == "__main__":
    write_recipe()

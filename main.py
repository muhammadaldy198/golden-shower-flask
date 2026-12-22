# SPDX-License-Identifier: MIT
import os

# Golden Shower Oil: in-shower oil class. One 100g bottle: 90g
# sweet almond oil + 5g polysorbate 80 + 5g fragrance (5%).
RECIPE = (
    "Golden Shower Oil, a J'adore-inspired in-shower body oil for "
    "one 100g bottle: pour 90g sweet almond oil and 5g polysorbate "
    "80 into the bottle, then count in 5g fragrance oils (5%, 100 "
    "drops) base first: musk 8, vanilla 8, cedar 4, blackberry 4; "
    "then heart: jasmine 12, lily-of-the-valley 4, tuberose 4, "
    "freesia 4, rose 12, orchid 4, plum 4, violet 4; then top "
    "last: pear 12, melon 4, magnolia 4, peach 4, mandarin 4, "
    "bergamot 4. Cap and shake 1 minute until clear. Rest cool and "
    "dark 7 days, shaking daily; sniff-test day 3, add 2 drops "
    "jasmine if the heart feels shy. In the shower, massage a "
    "palmful over wet skin, rinse lightly and pat dry, no lotion "
    "needed: pear glows, jasmine-rose blooms, musk-vanilla-cedar "
    "lingers 3-4 hours, careful, the floor gets slippery. Patch "
    "test a dab on your inner forearm, wait 24 hours, skip broken "
    "skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()

from pathlib import Path

TEXT = """MIDNIGHT COFFEE BLOOM
Original beginner recipe inspired by Black Opium's public notes,
not its proprietary formula.

30g batch (~20% concentrate). Weigh into a dark spray bottle:
perfumer's alcohol 24g, vanilla absolute 1.8g, black coffee absolute/CO2
extract 0.6g, jasmine absolute 0.9g, orange blossom absolute 0.6g,
pear fragrance oil 0.6g, pink pepper oil 0.3g, patchouli oil 0.6g,
cedarwood oil 0.6g. Total 30.0g.

Add alcohol, then base (vanilla, patchouli, cedar), heart (coffee,
jasmine, orange blossom), top (pear, pink pepper). Cap; shake
30 seconds.

Macerate/cure 2-4 weeks cool and dark: shake daily week one, then
rest. Test on a strip after 15 minutes: pear/pink pepper sparkle,
black coffee and white
flowers bloom, vanilla-patchouli-cedar warms the dry-down.
Adjust the next batch by 0.1-0.2g only.

Safety: obey supplier skin-use limits. Patch-test inner elbow,
wait 24h. Avoid eyes/broken skin; stop if irritated. Flammable:
keep from heat/children. Label ingredients and date."""


def main() -> None:
    assert len(TEXT) <= 1000, len(TEXT)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

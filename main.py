from pathlib import Path


RECIPE = (
    "Madam Moiselle-inspired:3ml equal orange/mandarin/bergamot/orange blossom/"
    "Turkish rose/jasmine/ylang ylang/mimosa/patchouli/white musk/vanilla/"
    "vetiver/tonka/opoponax accords+12ml perfumer’s alcohol. Cool/dark 2wk;"
    "shake daily;filter/bottle. Patch-test;no neat oils;avoid eyes/kids."
)


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

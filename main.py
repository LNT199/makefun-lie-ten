from pathlib import Path

ENTRY = "'Tonight I'll go to bed at ten,' I promise the bathroom mirror, knowing the 1 a.m. version of me has never once kept it."

if __name__ == "__main__":
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass

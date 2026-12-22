from pathlib import Path
import sys

EXPECTED = ['version = "1.2.1-beta"', 'rust-version = "1.97.1"',
            'rev = "2e26874eb1a0f61ffd57d268be4e4725fe8cd4e2"']
ANCHOR = '"bevy_winit",'
FEATURE = '"android-game-activity",'

manifest = Path(sys.argv[1]) / "Cargo.toml"
text = manifest.read_text(encoding="utf-8")
missing = [x for x in EXPECTED if x not in text]
if missing:
    sys.exit(f"upstream manifest does not match: {missing}")
if FEATURE not in text:
    if text.count(ANCHOR) != 1:
        sys.exit("Bevy feature anchor not found exactly once")
    manifest.write_text(text.replace(ANCHOR, ANCHOR + "\n" + FEATURE), encoding="utf-8")
print("OK: android-game-activity aktif")

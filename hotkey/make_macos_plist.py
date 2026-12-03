"""Build the macOS Text Replacements file from the espanso matches, so one source drives both platforms.
Import on a Mac: System Settings > Keyboard > Text Replacements..., then drag macos/Text Substitutions.plist into the list."""
import pathlib, plistlib, re
src = pathlib.Path(__file__).with_name("espanso") / "match" / "meta-prompt.yml"
pairs = re.findall(r'- trigger: "(.+?)"\n\s+replace: "(.+?)"', src.read_text())
items = [{"phrase": r, "shortcut": t} for t, r in pairs]
out = pathlib.Path(__file__).with_name("macos") / "Text Substitutions.plist"
out.parent.mkdir(exist_ok=True); out.write_bytes(plistlib.dumps(items))
print(f"wrote {out} with {len(items)} replacements: {', '.join(t for t, _ in pairs)}")

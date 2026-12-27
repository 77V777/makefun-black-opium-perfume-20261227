import os
TEXT = "Black-opium-inspired DIY perfume, 10g concentrate. Top: pear 0.8g, pink pepper 0.4g, orange blossom 0.8g. Heart: black coffee absolute 2.2g, jasmine 1.4g. Base: vanilla 2.6g, patchouli 1.0g, cedarwood 0.8g. Warm the vanilla and coffee together first so the bitter coffee stays dark against the sweet vanilla, then stir in jasmine and orange blossom, then pear and pink pepper, patchouli and cedar last. Rest the concentrate 48 hours, dilute to 15% in perfumer's alcohol (10g + 56.7g), macerate 3-4 weeks in the dark, shake weekly, filter, cure one more week. Patch-test on inner elbow 24h; stop if irritated, never on broken skin. Inspired by the public notes, not the original formula."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)

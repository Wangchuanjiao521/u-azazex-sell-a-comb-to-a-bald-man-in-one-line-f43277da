from pathlib import Path

ENTRY = 'Only $9: a precision comb engineered for maximum shine distribution across a beautifully unobstructed scalp.'

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")

from pathlib import Path

LINE = "I wasn't asleep — I was in power-saving mode while the meeting quietly updated itself into a meeting about the meeting."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")

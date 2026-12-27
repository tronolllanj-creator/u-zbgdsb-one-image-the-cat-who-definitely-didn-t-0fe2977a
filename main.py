import os
from pathlib import Path

# Resolve path to scene.jpg beside main.py
asset_path = Path(__file__).parent / "scene.jpg"

# Read asset bytes into payload variable
payload = bytes(b for b in asset_path.open('rb').read())

# Validate payload length (under 1 MiB)
if not (0 < len(payload) <= 1048576):
    raise ValueError("Invalid payload length")

# Validate magic bytes (JPEG or PNG)
is_jpeg = payload.startswith(b"\xff\xd8\xff")
is_png = payload.startswith(b"\x89PNG\r\n\x1a\n")
if not (is_jpeg or is_png):
    raise ValueError("Invalid image magic bytes")

# Determine output directory
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)

# Write entry.png
out_file = out_dir / "entry.png"
out_file.write_bytes(payload)

# Best-effort mirror write to /output if different
if out_dir != Path("/output"):
    try:
        fallback_dir = Path("/output")
        fallback_dir.mkdir(parents=True, exist_ok=True)
        (fallback_dir / "entry.png").write_bytes(payload)
    except Exception:
        pass

# Print path and byte count
print(f"{out_file} {len(payload)}")

#!/usr/bin/env python3
"""Main script for the One Line of Earned Pride competition entry.

This script reads the entry text from line.txt (in the same directory as this
script) and writes it exactly to entry.txt in the output directory specified by
the MAKEFUN_OUTPUT_DIR environment variable (defaulting to /output)."""
import os
from pathlib import Path

# Read the entry line from line.txt (same directory as this script)
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"
with open(line_path, encoding="utf-8") as f:
    line_content = f.read()

# Determine output directory from environment, default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Create output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Write the content to entry.txt in the output directory
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(line_content)

# Set file permissions to 0644 (readable by everyone)
os.chmod(output_path, 0o644)
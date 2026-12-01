import os

# The funniest excuse for skipping a meeting - final version
excuse = "Sorry I missed the meeting, my pet rock developed separation anxiety and needed emotional support"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(excuse)

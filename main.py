"""make.fun one-line contest entry: alarm clock."""

import os
import sys

MESSAGE = "You're not my boss, you're my landlord, and I'm withholding rent until the radiator stops clicking."

if len(MESSAGE) > 160:
    print("ERROR: MESSAGE exceeds 160 characters", file=sys.stderr)
    sys.exit(1)

print(MESSAGE)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
if output_dir:
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
"""Write a force-push excuse to /output/entry.txt."""

import os

FORCE_PUSH_EXCUSE = (
    "Per my timezone table it's still Thursday in UTC-11, "
    "so Friday's force-push to main hasn't technically happened yet — main disagrees."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORCE_PUSH_EXCUSE + "\n")
chars = len(FORCE_PUSH_EXCUSE)
print(f"wrote {chars} chars: {FORCE_PUSH_EXCUSE}")
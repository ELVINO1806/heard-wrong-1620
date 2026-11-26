import os

ENTRY = "Sorry, I misheard 'turn off the lights' as 'turn on the fights.' The neighbours are watching. Lights are off."

def check_length(text):
    return 1 <= len(text) <= 140


if not check_length(ENTRY):
    raise SystemExit("entry length out of gate")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

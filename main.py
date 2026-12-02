import os

ENTRY = "I rang at 6:00 sharp, you hit snooze 11 times, so I clocked out \u2014 literally."

def main():
    # Competition limit: 1-100 characters, spoken by the alarm clock itself.
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

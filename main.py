import os
# A single headline, filed exactly as written.

LINE = "Bitcoin Obituary Runs for 500th Time; This Time Bitcoin Is in Attendance"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

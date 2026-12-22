from pathlib import Path

LINE = "I read your message and composed such a perfect reply in my head that my brain filed it under 'sent' and clocked out for the day."

def main():
    for target in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            pass
    print(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()

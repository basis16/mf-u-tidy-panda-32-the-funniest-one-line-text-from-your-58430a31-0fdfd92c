"""Write the alarm clock's fifth-snooze text to /output/entry.txt."""

import os

LINE = (
    "Fifth snooze: last night you said 'be ruthless,' now you're under "
    "the blanket negotiating with me like I'm customer service."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

"""Reusable image prompt plus forced detail (138/140 chars, two lines)."""
import os

ENTRY = (
    "[subject] mid-task in its usual place, worn setting, left window "
    "light, chipped blue mug nearby, unposed\n"
    "Forces: the steaming chipped mug."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

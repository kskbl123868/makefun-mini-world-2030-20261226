"""Entry for the make.fun bounty 'Funniest One-Line World Prediction for 2030'.

Writes one plain-text prediction (UTF-8, 1-180 characters) to
/output/entry.txt, per the kit contract. Standard library only.
"""

import os

# The prediction: AI-written applications already meet AI screening today,
# so by 2030 the interview itself is the two assistants performing for
# each other while the actual humans wait nearby.
LINE = (
    "In 2030, job interviews will be two AI assistants politely lying "
    "to each other for twenty minutes while both humans make coffee."
)


def main():
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "gate: 1-180 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

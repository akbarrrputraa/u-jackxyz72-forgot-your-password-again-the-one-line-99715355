"""Write the forgotten-password excuse to /output/entry.txt.

One line, first person, 105 characters: he picked his wife's birthday
as the password so he would stop forgetting it, and the fix backfired
at the login screen — punchline last, after the dash.
"""

import os

ENTRY = (
    "I set it to my wife's birthday so I'd never forget it again "
    "— now I have to ask IT when my wife was born."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Cold email formula for any product, revised after team review.

Copy-paste ready: three subject variants, a personalised opener
with clear placeholders, one call to action, and a follow-up.
Everything fits inside the 1000 character scorer cap.
"""

import os

FORMULA = """SUBJECT (pick one): {{first_name}}, quick idea for {{company}} / Saw {{trigger}} at {{company}} / 15 min to cut {{pain}}?
OPENER: Hi {{first_name}}, noticed {{company}} just {{trigger}}. Most {{role}}s tell us {{pain}} eats {{hours}} hours a week.
OFFER: {{product}} fixes that by {{one_line_benefit}}. {{similar_company}} saw {{result}} in {{timeframe}}, no rip-and-replace needed.
CTA: Worth a 15-minute look Thursday? If not, who owns {{area}} on your team?
FOLLOW-UP (3 days later): {{first_name}}, floating this up. Happy to send the 2-minute teardown of how {{similar_company}} did it instead. Either useful?
RULES: one ask per email, under 75 words, personalise line one, never fake a reply thread."""


def main() -> None:
    assert FORMULA.count("{{") == FORMULA.count("}}"), "placeholders must balance"
    assert len(FORMULA) <= 1000, len(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()

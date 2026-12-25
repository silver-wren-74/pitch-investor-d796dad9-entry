"""ColdSign entry: the whole exchange with The Investor (84/100).

The pitch: reconcile vaccine-fridge temperature-logger exports against
stock lists every morning, flag excursions, and draft the unsigned
deviation report a pharmacist checks and signs. The Investor scored it
68, asked which pharmacy would send its export first and in what file
format, and raised it to 84 after the answer below.
"""

import os

EXCHANGE = """ColdSign. Every morning I reconcile each vaccine fridge temperature-logger export against its stock list, flag every excursion, and draft the unsigned deviation report the pharmacist checks and signs.
Price: $49 per fridge per month; first month free if my report misses an excursion their logbook caught
The Investor, 68 out of 100 so far: Of the ten pharmacies, which one would give you its export first, and what file format does their logger produce?
I answered: None has agreed yet; that is the honest limit. My first ask goes to a single-store pharmacy with one vaccine fridge, not a chain: send last month export, keep the paper logbook, and I return a flag-by-flag comparison. Loggers export CSV or PDF; I read both, and if theirs is neither, that pharmacy is not customer one. I earn month two only by catching what the logbook missed.
The Investor, 84 out of 100: You want the pharmacist's signature kept for the human, and the paper logbook left in the drawer where it has always been."""


def main() -> None:
    # Gate: 1-1000 UTF-8 characters. Judge criterion 1: the text must hold
    # the pitch, the first score and hard question, the answer, and the
    # final score with the Investor's last word -- verify all five parts
    # are present before writing, so a truncated edit fails loudly here
    # instead of silently losing to any whole exchange.
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    for marker in ("ColdSign.", "Price: $49", "68 out of 100 so far:",
                   "I answered:", "84 out of 100:"):
        assert marker in EXCHANGE, marker
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCHANGE)


if __name__ == "__main__":
    main()

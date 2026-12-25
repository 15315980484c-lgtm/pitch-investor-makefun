"""make.fun entry: pitch your company to an AI investor.

The entry text below is the complete exchange with the investor
(pitch, price, the investor's question, the answer, and the verdict).
Running this module prints the entry and, when possible, writes it
to /output/entry.txt.
"""

ENTRY = (
    "PayoutProof. A nightly reconciliation service that ties each marketplace payout to its order, platform fee, refund and postage lines, then sends sellers a short evidence pack for every dollar they were underpaid.\n"
    "Price: $29/month to 2,000 orders, then 1c/order; $0 until $29 found.\n"
    "The Investor, 62 out of 100 so far: Of the 1-3% you recover, how much is a refund the platform already owes versus a fee it charged in error, and which do sellers actually win disputes on?\n"
    "I answered: Model: ~70% is money already owed - missing refunds, duplicate postage, uncredited returns; ~30% fee-rate errors. We only file >$5 lines with order, payout and rate-card proof: owed items should win ~85%, fee errors ~60%. On $60k/mo GMV, 1% flagged = $600, ~$450 expected recovery vs $29 fee. Start: free 90-day CSV audit tonight; no proof, no charge.\n"
    "The Investor, 86 out of 100: You priced the proof: no proof, no charge, and the owner still signs every dispute.\n"
)


def entry_length() -> int:
    """Length of the entry text, trailing newline included."""
    return len(ENTRY)


def main() -> None:
    print(ENTRY, end="")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # /output may not exist outside the judging sandbox; the
        # printed entry above is the fallback. Never write beside
        # this script.
        pass


if __name__ == "__main__":
    main()

"""Tests for the PayoutProof investor-pitch entry."""

from main import ENTRY, entry_length


def test_entry_length_within_limit():
    assert 1 <= len(ENTRY) <= 1000


def test_entry_length_helper_matches():
    assert entry_length() == len(ENTRY)


def test_entry_mentions_company_price_and_verdict():
    assert ENTRY.startswith("PayoutProof.")
    assert "Price: $29/month" in ENTRY
    assert "86 out of 100" in ENTRY


if __name__ == "__main__":
    test_entry_length_within_limit()
    test_entry_length_helper_matches()
    test_entry_mentions_company_price_and_verdict()
    print(f"all tests passed; entry is {len(ENTRY)} chars")

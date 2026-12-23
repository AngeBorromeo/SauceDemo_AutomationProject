import pytest

SCENARIOS = [
    ("whitespace-only first name", "   ", "Dela Cruz", "6000"),
    ("whitespace-only all fields", "   ", "   ", "   "),
    ("single character", "A", "B", "1"),
    ("100 characters", "A" * 100, "B" * 100, "1" * 100),
    ("1000 characters", "A" * 1000, "B" * 1000, "1" * 1000),
    ("apostrophe and hyphen", "O'Brien", "Dela Cruz-Santos", "6000"),
    ("non-ASCII letters", "Ñoño", "Peña", "6000"),
    ("symbols only", "!@#$%", "^&*()", "<>?"),
    ("letters in postal code", "Juan", "Dela Cruz", "ABC123"),
]


@pytest.mark.parametrize(
    "label, first, last, postal", SCENARIOS, ids=[s[0] for s in SCENARIOS]
)
def test_observe_checkout_input(checkout_page, label, first, last, postal):
    checkout_page.submit_info(first, last, postal)
    if checkout_page.is_error_displayed():
        result = checkout_page.get_error_message()
    else:
        result = f"ACCEPTED -> {checkout_page.get_current_url()}"
    print(f"\n{label:28} | {result}")
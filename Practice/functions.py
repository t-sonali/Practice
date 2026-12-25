def clean_email(raw_email: str) -> str:
    """Return the email trimmed and in lowercase."""
    return raw_email.strip().lower()


def qualify(budget_lakhs: int, timeline_months: int, has_phone: bool = True) -> str:
    """Return 'hot', 'warm' or 'cold' for a lead."""
    if budget_lakhs >= 50 and timeline_months <= 6 and has_phone:
        return "hot"
    if budget_lakhs >= 50:
        return "warm"
    return "cold"


def build_lead(name: str, email: str, budget_lakhs: int) -> dict:
    """Build a clean lead record."""
    return {
        "name": " ".join(name.split()).title(),
        "email": clean_email(email),
        "budget_lakhs": budget_lakhs,
        "status": qualify(budget_lakhs, timeline_months=3),
    }


def min_and_max(values: list) -> tuple:
    """Return the smallest and largest value."""
    return min(values), max(values)


print(clean_email("  Asha@Example.COM "))
print(qualify(85, 3))
print(qualify(85, 12))
print(qualify(30, 3, has_phone=False))

lead = build_lead("  rAVI   kumar ", " R@X.COM ", 60)
print(lead)

low, high = min_and_max([85, 40, 120])
print(low, high)


# print versus return
def add_print(a, b):
    print(a + b)


def add_return(a, b):
    return a + b


x = add_print(2, 3)
y = add_return(2, 3)
print(x, y)

# local versus outside variables
rate = 8.5


def interest(amount):
    rate = 7.0
    return amount * rate / 100


print(interest(100), rate)
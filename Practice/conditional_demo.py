budget_lakhs = 50
timeline_months = 3
city = "Pune"
has_phone = True

# 1. if / elif / else: the first matching branch wins
if budget_lakhs >= 100:
    tier = "premium"
elif budget_lakhs == 50:
    tier = "standard"
else:
    tier = "starter"
print(f"Tier: {tier}")

# 2. and: all conditions must be true
if budget_lakhs >= 50 and timeline_months <= 6 and has_phone:
    status = "hot"
elif budget_lakhs >= 50:
    status = "warm"
else:
    status = "cold"
print(f"Status: {status}")

# 3. or: at least one must be true
if city == "Pune" or city == "Mumbai":
    print("We serve this city")
else:
    print("Outside our service area")

# 4. not: flips True and False
if not has_phone:
    print("Ask for a phone number")
else:
    print("Phone on file")

# 5. Empty values count as False
name = ""
if not name:
    print("Name is missing")

# 6. Compare text only after cleaning it (Lesson 1.2)
city_input = "  pune "
if city_input.strip().title() == "Pune":
    print("City matched")
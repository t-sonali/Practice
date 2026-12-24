# 1. Lists: ordered and changeable
budgets = [85, 40, 120, 60]
print(budgets[0], budgets[-1])
print(budgets[1:3])
budgets.append(95)
budgets.remove(40)
print(budgets)
print(len(budgets), sum(budgets), min(budgets), max(budgets))

# 2. Sorting
print(sorted(budgets))
budgets.sort(reverse=True)
print(budgets)

# 3. Membership with "in"
cities = ["Pune", "Mumbai", "Nagpur"]
print("Pune" in cities)
print("Delhi" in cities)

# 4. Tuples: fixed, cannot be changed
office_location = (18.5204, 73.8567)
print(office_location[0])

# 5. Sets: unique values only
emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]
unique_emails = set(emails)
print(len(emails), len(unique_emails))
print("a@x.com" in unique_emails)

# 6. Set maths
served = {"Pune", "Mumbai", "Nagpur"}
requested = {"Pune", "Delhi"}
print(served | requested)
print(served & requested)
print(requested - served)
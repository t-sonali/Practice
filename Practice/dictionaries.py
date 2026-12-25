import json

# 1. Create and read
lead = {
    "name": "Asha Sharma",
    "email": "asha.sharma@example.com",
    "budget_lakhs": 85,
    "is_qualified": True,
}
print(lead["name"])
print(lead["budget_lakhs"])

# 2. get() is safe when a key may be missing
print(lead.get("phone"))
print(lead.get("phone", "not provided"))

# 3. Add, update, delete
lead["phone"] = "+919876543210"
lead["budget_lakhs"] = 90
del lead["is_qualified"]
print(lead)

# 4. Check for keys
print("email" in lead)
print("city" in lead)

# 5. Loop over key/value pairs
for key, value in lead.items():
    print(f"{key}: {value}")

# 6. A list of dictionaries
leads = [
    {"name": "Asha", "budget_lakhs": 85},
    {"name": "Ravi", "budget_lakhs": 40},
    {"name": "Meera", "budget_lakhs": 120},
]
for item in leads:
    if item["budget_lakhs"] >= 50:
        print(f"{item['name']} qualifies")

# 7. Dictionary to JSON text and back
text = json.dumps(lead, indent=2)
print(text)
back = json.loads(text)
print(back["name"])
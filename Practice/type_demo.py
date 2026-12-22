lead_name = "Asha"
budget_lakhs = 85
budget_text = "60"
interest_rate = 8.5
is_qualified = True

print(type(lead_name), type(budget_lakhs), type(budget_text), type(interest_rate), type(is_qualified))

print ("85"+"60")
print (85 + 60)
print(85 + "60")

total = budget_lakhs + int(budget_text)
print(f"Total budget: {total} lakhs")    

price = 1000000.5
print(f"Price: {price:,.2f}")
print (f"Qualified: {is_qualified}")


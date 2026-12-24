lead_name = "Asha"
budget_lakhs = 85
budget_text = "60"
interest_rate = 8.5
is_qualified = True

print(type(lead_name), type(budget_lakhs), type(budget_text), type(interest_rate), type(is_qualified))

print ("85"+"60")
print (85 + 60)
#print(85 + "60")

total = budget_lakhs + int(budget_text)
print(f"Total budget: {total} lakhs")    

price = 1000000.5
print(f"Price: {price:,.2f}")
print (f"Qualified: {is_qualified}")
budget_text2 = "abc"
try:
    total2 = budget_lakhs + int(budget_text2)
    print(f"Total budget: {total2} lakhs")
except ValueError:
    print("Invalid budget text provided.")

lead_name2 = "Ravi"
print(f"Lead names: {lead_name} and {lead_name2}")
budget = 40
is_qualified2 = False
loan_text = "100000"
rate_text = "7.5"
loan_amount = int(loan_text)
rate = float(rate_text)
rate_num = float(rate_text)
interest = loan_amount * rate_num / 100
print(f"Interest: {interest:,.2f}")


print(type(lead_name2), type(budget), type(is_qualified2))



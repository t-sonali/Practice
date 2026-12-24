# 1. for with range: repeat a fixed number of times
for i in range(3):
    print(f"Follow-up attempt {i + 1}")

# 2. for over a list: add up values
budgets = [85, 40, 120, 60]
total = 0
for budget in budgets:
    total += budget
print(f"Total: {total}")

# 3. loop + condition: count matches
hot_count = 0
for budget in budgets:
    if budget >= 50:
        hot_count += 1
print(f"Leads with budget >= 50: {hot_count}")

# 4. while: repeat until the condition becomes false
attempts = 0
while attempts < 3:
    #attempts += 1
    print(f"Retry {attempts}")

# 5. continue skips one round, break ends the loop
for budget in budgets:
    if budget < 50:
        continue
    if budget > 100:
        print("Found a premium lead, stopping")
        break
    print(f"Qualified: {budget}")

# 6. A string is a sequence of characters
for ch in "Pune":
    print(ch)
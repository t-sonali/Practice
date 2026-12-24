raw_name = "john  DoE"
raw_email = "  Asha  .  Sharma  @  example.com  "
raw_phone = "  +1 (555) 123-4567  "
clean_name = raw_name.strip().title()
clean_email = raw_email.strip().replace(" ", "").lower()
clean_phone = raw_phone.strip().replace(" ", "")
print(f"Cleaned Name: {clean_name}, Cleaned Email: {clean_email}, Cleaned Phone: {clean_phone}")

print(clean_name[0])
print(clean_name[-1])
print(clean_name[:4])
print(clean_name[5:])

first_name = clean_name.split()[0]
last_name = clean_name.split()[1]
print(f"Hi! {first_name}, we received your message.")

summary = f"""lead Summary: 
Name: {clean_name}
Email: {clean_email}
Phone: {clean_phone}
"""
print(summary)

print("C:\new_folder")
print(r"C:\new_folder")
exit
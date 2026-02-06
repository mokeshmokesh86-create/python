import datetime

# Accept date of birth from user
year = int(input("Enter birth year (YYYY): "))
month = int(input("Enter birth month (MM): "))
day = int(input("Enter birth day (DD): "))

# Create date object
birth_date = datetime.date(year, month, day)

# Get today's date
today = datetime.date.today()

# Calculate age
age = today.year - birth_date.year
if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1

# Find day of the week
day_of_birth = birth_date.strftime("%A")

# Display results
print("\nDate of Birth:", birth_date)
print("Day of Birth :", day_of_birth)
print("Current Age  :", age, "years")

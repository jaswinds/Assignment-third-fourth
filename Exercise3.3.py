# Ask the user for gender and hemoglobin value
gender = input("Enter your gender (male/female): ")
hb = float(input("Enter your hemoglobin value (g/l): "))

# Check hemoglobin levels based on gender
if gender.lower() == "female":
    if hb < 117:
        print("Low hemoglobin.")
    elif hb <= 155:
        print("Normal hemoglobin.")
    else:
        print("High hemoglobin.")
elif gender.lower() == "male":
    if hb < 134:
        print("Low hemoglobin.")
    elif hb <= 167:
        print("Normal hemoglobin.")
    else:
        print("High hemoglobin.")
else:
    print("Invalid gender entered.")

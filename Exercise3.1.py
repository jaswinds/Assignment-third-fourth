length = float(input("Enter the length of the zander in cm: "))
if length >= 42:
    print("You can keep the zander.")
else:
    print("Release the zander.")
    print("It is", 42 - length, "cm below the size limit.")

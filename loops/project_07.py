#Walrus operator (:=)

flavors =["masala","lemon","ginger","mint"]

print("Available flavors: ",flavors)

# here not in checks whether the flavor given by user is in the list in the same statement
while (flavor := input("Enter your flavor:")) not in flavors:
    print(f"{flavor} not available")

print(f"you choosed {flavor} chai")

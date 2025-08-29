snack=input("Enter your prefered snack:").lower()
print(f"User order: {snack}")
if snack=="cookie" or snack=="samosa":
    print("Order is taken")
else:
    print("Sorry! we only serve cookie or samosa")

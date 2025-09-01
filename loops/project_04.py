names=["Hitesh","Prachi","Yash","Sayali"]
bills=[50,70,30,35]

for name, amount in zip(names,bills):
    print(f"{name} paid {amount}Rs")
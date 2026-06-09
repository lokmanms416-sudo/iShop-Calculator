print("welcome to ishop calculator ")
a1 = int(input("how many items are there in your basket today:")) + 1
items = []
prices = []
print("lets get to counting them...")
for i in range(1,a1):
    item = input(f"please tell me the name of the item number {i}")
    items.append(item)
    price = float(input(f"what is the price of {item}"))
    prices.append(price)
allow = input("would you like to see your entire basket items?")
if allow == "yes":
    print(items)
else:
    print("")
allow = input("would you like too see how much it will cost?")
if allow == "yes":
    print(sum(prices))
else:
    print("")

stock = {"popcorn": 6, "juice": 9, "nachos": 5, "candy": 8}
def read_amount(text):
    cleaned = text().strip()
    if not cleaned.isdigit():
        raise ValueError("Amount must be a whole number")

    amount = int(cleaned)
    if amount < 1 or amount > 10:
        raise ValueError("Amount must be from 1 to 10.")
    return amount

stock = {"popcorn": 6, "juice": 9, "nachos": 5, "candy": 8}
def sell(stock, snack, amount):
    left = stock[snack]
    
    if amount > left:
        raise ValueError(f"only {left} left")
    else: 
        stock[snack] -= amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'snack: amount'")
    raw_snack, raw_amount = line.split(":")
    snack = raw_snack.strip().lower()
    amount = read_amount(raw_amount)

    sell(stock, snack, amount)
    
    return (snack, amount)


stock = {"popcorn": 6, "juice": 9, "nachos": 5, "candy": 8}
sold = {}
accepted = 0
rejected = 0
while True:
    sale = input("Enter sale (or "done"): ")
    if sale.strip().lower() == "done":
        break


    try:

        snack, amount = handle_line(stock, sale):
        sold[snack] = sold.get(snack, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")

print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    best_snack = ""
    best_amount = 0
    
    for snack, amount in sold.items():
        print(f"Sold {snack}: {amount}")
        if amount > best_amount:
            best_amount = amount
            best_snack = snack
            
    print(f"Best seller: {best_snack} ({best_amount})")

out_of_stock = []
for snack, remaining in stock.items():
    if remaining == 0:
        out_of_stock.append(snack)

if len(out_of_stock) > 0:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")
        
        







    

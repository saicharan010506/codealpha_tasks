stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

portfolio = {}
total_value = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock not in stocks:
        print("Stock not found")
        continue

    qty = int(input("Enter quantity: "))
    portfolio[stock] = qty
    total_value += stocks[stock] * qty

print("\nPortfolio Summary")
for stock, qty in portfolio.items():
    print(f"{stock} - {qty} shares @ {stocks[stock]}")

print("Total Investment Value:", total_value)

save = input("Save result to file? (y/n): ").lower()
if save == "y":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock} - {qty} shares @ {stocks[stock]}\n")
        file.write(f"Total Investment Value: {total_value}")
    print("Saved to portfolio.txt")

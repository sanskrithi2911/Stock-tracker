# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 320
}

total = 0
portfolio = {}

print("📈 Welcome to Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        qty = int(input("Enter quantity: "))
        portfolio[stock] = portfolio.get(stock, 0) + qty
    else:
        print("❌ Stock not available!")

# Calculate total
print("\n📊 Your Portfolio:")
for stock, qty in portfolio.items():
    value = stocks[stock] * qty
    total += value
    print(f"{stock} - {qty} shares = ${value}")

print(f"\n💰 Total Investment Value: ${total}")

# Save to file
with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio Summary\n")
    for stock, qty in portfolio.items():
        f.write(f"{stock} - {qty} shares\n")
    f.write(f"\nTotal Investment: ${total}")

print("✅ Data saved to portfolio.txt")

# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0
print("       STOCK PORTFOLIO TRACKER")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not available.")
        continue
    quantity = int(input("Enter quantity: "))
    portfolio[stock] = quantity

# Calculate total investment
print("          PORTFOLIO SUMMARY")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    print(
        stock,
        "| Quantity:", quantity,
        "| Price: $", price,
        "| Investment: $", investment
    )
print("Total Investment: $", total_investment)

# Save result to a text file
file = open("portfolio.txt", "w")
file.write("STOCK PORTFOLIO SUMMARY\n")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    file.write(
        stock
        + " | Quantity: " + str(quantity)
        + " | Price: $" + str(price)
        + " | Investment: $" + str(investment)
        + "\n"
    )
file.write("\nTotal Investment: $" + str(total_investment))
file.close()
print("\nPortfolio saved successfully to portfolio.txt")


import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("==============================")
print("     STOCK PORTFOLIO TRACKER")
print("==============================")

while True:
    stock_name = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity

    total_investment += investment

    portfolio.append({
        "Stock": stock_name,
        "Quantity": quantity,
        "Price": price,
        "Investment": investment
    })

    print("Stock added successfully!")
    print("Investment:", investment)

print("\n========== PORTFOLIO SUMMARY ==========")

if portfolio:
    for stock in portfolio:
        print(
            stock["Stock"],
            "| Quantity:", stock["Quantity"],
            "| Price:", stock["Price"],
            "| Investment:", stock["Investment"]
        )

    print("\nTotal Investment:", total_investment)

    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Stock", "Quantity", "Price", "Investment"]
        )

        writer.writeheader()
        writer.writerows(portfolio)

    print("\nPortfolio saved successfully in portfolio.csv")

else:
    print("No stocks added to portfolio.")

print("\nThank you for using Stock Portfolio Tracker!")

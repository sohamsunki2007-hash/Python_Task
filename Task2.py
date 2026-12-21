# Indian Stock Portfolio Tracker

stock_prices = {
    1: ("RELIANCE", 2500),
    2: ("TCS", 3600),
    3: ("INFY", 1500),
    4: ("HDFCBANK", 1700),
    5: ("ICICIBANK", 1200)
}

total_investment = 0
portfolio_details = []

# The user how many stocks they want to buy
required_stocks = int(input("Enter number of stocks you want to buy: "))

valid_stocks_added = 0

while valid_stocks_added < required_stocks:

    print("\nAvailable Stocks")
    print("1. RELIANCE  - Rs.2500")
    print("2. TCS       - Rs.3600")
    print("3. INFY      - Rs.1500")
    print("4. HDFCBANK  - Rs.1700")
    print("5. ICICIBANK - Rs.1200")

    choice = int(input("Enter Stock Number: "))

    if choice in stock_prices:

        quantity = int(input("Enter Quantity: "))

        stock_name, price = stock_prices[choice]

        investment = price * quantity

        total_investment += investment

        portfolio_details.append(
            f"{stock_name} | Quantity: {quantity} | Amount: Rs.{investment}"
        )

        valid_stocks_added += 1

        print("Stock Added Successfully!")
        print(
            f"Valid Stocks Added: {valid_stocks_added}/{required_stocks}"
        )

    else:
        print("Invalid Stock Number!")
        print("Please enter a number between 1 and 5.")

print("\n========== PORTFOLIO SUMMARY ==========")

for stock in portfolio_details:
    print(stock)

print("\nTotal Investment Value = Rs.", total_investment)

# Save Details to File
with open("portfolio.txt", "w") as file:

    file.write("INDIAN STOCK PORTFOLIO REPORT\n")
    file.write("-----------------------------------\n")

    for stock in portfolio_details:
        file.write(stock + "\n")

    file.write(
        "\nTotal Investment Value = Rs." +
        str(total_investment)
    )

print("\nPortfolio saved in portfolio.txt")

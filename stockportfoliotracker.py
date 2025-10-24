import csv
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOGL":140,
    "AMZN": 130
}

def main():
    print("Welcome to Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    portfolio = {}

    while True:
        stock = input("\nEnter symbol (or 'done' to finish): ").upper()
        if stock == "DONE":
            break
        if stock not in stock_prices:
            print("Stock not found in our database. Try again.")
            continue
        try:
            qty = int(input(f"Enter quantity of {stock}: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
            portfolio[stock] = portfolio.get(stock, 0) + qty
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

    # Handle empty portfolio
    if not portfolio:
        print("\nNo stocks in portfolio. Exiting...")
        return

    # Calculate total investment
    total_investment = 0
    print("\nYour Portfolio Summary:")
    print("-" * 40)
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total_investment += value
        print(f"{stock} -> {qty} shares × ${stock_prices[stock]:,.2f} = ${value:,.2f}")

    print("-" * 40)
    print(f"Total Investment Value: ${total_investment:,.2f}")

    # Save option
    save_choice = input("\nDo you want to save results to a file? (y/n): ").lower()
    if save_choice == "y":
        file_type = input("Save as (txt/csv): ").lower()

        if file_type == "txt":
            with open("portfolio.txt", "w") as f:
                f.write("Stock Portfolio Summary\n")
                f.write("-" * 40 + "\n")
                for stock, qty in portfolio.items():
                    f.write(f"{stock} -> {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
                f.write("-" * 40 + "\n")
                f.write(f"Total Investment: ${total_investment}\n")
            print("Portfolio saved to portfolio.txt")

        elif file_type == "csv":
            with open("portfolio.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Stock", "Quantity", "Price", "Value"])
                for stock, qty in portfolio.items():
                    writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock]*qty])
                writer.writerow(["Total Investment", "", "", total_investment])
            print("Portfolio saved to portfolio.csv")

        else:
            print("Invalid file type. Skipping save.")

if __name__ == "__main__":
    main()

import csv 
import os 
STOCK_PRICES = {
    "AAPL": 182.50, # Apple
    "TSLA": 248.00, # Tesla
    "GOOGL": 175.00, # Google
    "MSFT": 415.00, # Microsoft
    "AMZN": 195.00, # Amazon
    "META": 520.00, # Meta (Facebook)
    "NFLX": 650.00, # Netflix
    "NVDA": 125.00, # NVIDIA
}

def show_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 35)
    print(f"{'Symbol':<10} {'Company':<15} {'Price ($)'}")
    print("-" * 35)

    company_names = {
        "AAPL": "Apple", "TSLA": "Tesla", "GOOGL": "Google",
        "MSFT": "Microsoft", "AMZN": "Amazon", "META": "Meta",
        "NFLX": "Netflix", "NVDA": "NVIDIA"
    }

    for symbol, price in STOCK_PRICES.items():
        name = company_names.get(symbol, "Unknown")
        print(f"{symbol:<10} {name:<15} ${price:.2f}")
    print("-" * 35)

def get_portfolio():
    portfolio = {} 

    print("\n📝 Enter your stock purchases.")
    print("Type 'done' when finished.\n")

    while True:
        symbol = input("Enter stock symbol (e.g., AAPL): ").upper().strip()

        if symbol == "DONE":
            break 

        if symbol not in STOCK_PRICES:
            print(f"⚠️ '{symbol}' not found! Please choose from the list above.\n")
            continue

        try:
            quantity = int(input(f"How many shares of {symbol}? "))
            if quantity <= 0:
                print("⚠️ Please enter a positive number!\n")
                continue
        except ValueError:
            print("⚠️ Please enter a valid number!\n")
            continue

        if symbol in portfolio:
            portfolio[symbol] += quantity 
        else:
            portfolio[symbol] = quantity

        price = STOCK_PRICES[symbol]
        value = price * quantity
        print(f"✅ Added: {quantity} x {symbol} @ ${price:.2f} = ${value:.2f}\n")

    return portfolio

def display_portfolio(portfolio):
    if not portfolio:
        print("\n⚠️ Your portfolio is empty!")
        return 0

    print("\n" + "=" * 55)
    print(" 📊 YOUR STOCK PORTFOLIO SUMMARY")
    print("=" * 55)
    print(f"{'Stock':<8} {'Qty':>5} {'Price':>10} {'Total Value':>12}")
    print("-" * 55)

    total_investment = 0 

    results = [] 

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity 
        total_investment += value 

        print(f"{symbol:<8} {quantity:>5} ${price:>9.2f} ${value:>11.2f}")

        results.append({
            "Stock": symbol,
            "Quantity": quantity,
            "Price Per Share": price,
            "Total Value": value
        })

    print("-" * 55)
    print(f"{'TOTAL INVESTMENT':>35} ${total_investment:>11.2f}")
    print("=" * 55)

    return total_investment, results

def save_to_file(results, total):
    choice = input("\n💾 Save results to CSV file? (yes/no): ").lower()

    if choice in ["yes", "y"]:
        filename = "portfolio_results.csv"

        with open(filename, "w", newline="") as file:
            fieldnames = ["Stock", "Quantity", "Price Per Share", "Total Value"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader() 
            writer.writerows(results)
            writer.writerow({"Stock": "TOTAL", "Quantity": "", "Price Per Share": "", "Total Value": total})

        print(f"✅ Results saved to '{filename}' successfully!")
        print(f" Open it with Excel or Google Sheets.")
    else:
        print("Results not saved.")

def main():
    print("=" * 45)
    print(" 💹 STOCK PORTFOLIO TRACKER")
    print(" CodeAlpha Internship - Task 2")
    print("=" * 45)

    show_available_stocks()
    portfolio = get_portfolio()
    output = display_portfolio(portfolio)

    if output:
        total, results = output
        save_to_file(results, total)

    print("\nThank you for using Stock Portfolio Tracker! 📈")

if __name__ == "__main__":
    main()

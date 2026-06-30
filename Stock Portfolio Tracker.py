def stock_portfolio_tracker():
    # Hardcoded dictionary defining stock prices
    stock_prices = {
        "AAPL": 180.00,
        "TSLA": 250.00,
        "MSFT": 400.00,
        "GOOG": 160.00,
        "AMZN": 175.00
    }
    
    user_portfolio = {}
    
    print("Welcome to the Stock Portfolio Tracker!")
    print("Available stocks: AAPL, TSLA, MSFT, GOOG, AMZN")
    
    # Input loop
    while True:
        ticker = input("\nEnter stock ticker (or type 'done' to calculate): ").upper()
        
        if ticker == 'DONE':
            break
            
        if ticker not in stock_prices:
            print("Error: Ticker not found in our database. Please choose from the available stocks.")
            continue
            
        try:
            quantity = int(input(f"Enter the number of shares you own for {ticker}: "))
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
                
            # Add to portfolio (if already exists, add to existing quantity)
            user_portfolio[ticker] = user_portfolio.get(ticker, 0) + quantity
            print(f"Added {quantity} shares of {ticker}.")
            
        except ValueError:
            print("Invalid input. Please enter a whole number for the quantity.")

    # Calculate totals and generate summary
    total_investment = 0.0
    summary_lines = ["\n--- Portfolio Summary ---"]
    
    for stock, qty in user_portfolio.items():
        price = stock_prices[stock]
        value = qty * price
        total_investment += value
        
        line = f"{stock}: {qty} shares @ ${price:.2f} = ${value:.2f}"
        print(line)
        summary_lines.append(line)
        
    total_line = f"\nTotal Investment Value: ${total_investment:.2f}"
    print(total_line)
    summary_lines.append(total_line)
    
    # Optional: File handling to save results
    if user_portfolio:
        save_choice = input("\nWould you like to save this summary to a file? (y/n): ").lower()
        if save_choice == 'y':
            with open("portfolio_summary.txt", "w") as file:
                file.write("\n".join(summary_lines))
            print("Success: Summary saved to 'portfolio_summary.txt'")

if __name__ == "__main__":
    stock_portfolio_tracker()

stocks = {"AAPL": 180, "TSLA": 250, "GOOG": 2700}

total = 0

for stock in stocks:
    qty = int(input(f"Enter quantity for {stock}: "))
    total += stocks[stock] * qty

print("Total Investment Value:", total)

# Save to file
with open("portfolio.txt", "w") as f:
    f.write(f"Total Investment: {total}")
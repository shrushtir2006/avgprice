import sys

if len(sys.argv) > 1:
    prices = [float(x) for x in sys.argv[1:]]
else:
    print("No prices given. Using default price list...")
    prices = [120.50, 200.00, 150.75, 300.40, 250.00] 

print("Price List:", prices)

average = sum(prices) / len(prices)

print("Average Price:", average)
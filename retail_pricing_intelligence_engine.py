import pandas as pd
import random

print("\n===== RETAIL PRICING INTELLIGENCE ENGINE =====\n")

# ----------------------------
# 1. Product Catalog
# ----------------------------

products = [
    "Drill Machine",
    "Hockey Stick",
    "Camping Tent",
    "Garden Hose",
    "Toolbox",
    "LED Bulb Pack",
    "Basketball",
    "Car Cleaning Kit",
    "Bike Helmet",
    "Extension Cable"
]

# ----------------------------
# 2. Simulate Market Data
# ----------------------------

data = []

for product in products:

    price = random.randint(20,150)
    competitor_price = price + random.randint(-20,20)
    demand_score = random.uniform(0.3,1.0)
    stock_level = random.randint(20,300)

    data.append([
        product,
        price,
        competitor_price,
        demand_score,
        stock_level
    ])

df = pd.DataFrame(data, columns=[
    "Product",
    "Current Price",
    "Competitor Price",
    "Demand Score",
    "Stock Level"
])

print("Product Market Snapshot:\n")
print(df)

# ----------------------------
# 3. Pricing Strategy Engine
# ----------------------------

def pricing_decision(row):

    price = row["Current Price"]
    competitor = row["Competitor Price"]
    demand = row["Demand Score"]
    stock = row["Stock Level"]

    # High demand + low stock
    if demand > 0.8 and stock < 80:
        new_price = price * 1.10
        action = "Increase price (high demand)"

    # Low demand + high stock
    elif demand < 0.5 and stock > 150:
        new_price = price * 0.85
        action = "Discount to move inventory"

    # Competitor cheaper
    elif competitor < price:
        new_price = competitor - 2
        action = "Adjust to stay competitive"

    else:
        new_price = price
        action = "Keep current price"

    return round(new_price,2), action


# ----------------------------
# 4. Apply Pricing Strategy
# ----------------------------

recommendations = df.apply(pricing_decision, axis=1)

df["Recommended Price"] = [r[0] for r in recommendations]
df["Strategy"] = [r[1] for r in recommendations]

# ----------------------------
# 5. Show Recommendations
# ----------------------------

print("\n===== PRICING RECOMMENDATIONS =====\n")

print(df[[
    "Product",
    "Current Price",
    "Competitor Price",
    "Recommended Price",
    "Strategy"
]])

# ----------------------------
# 6. Business Insights
# ----------------------------

print("\n===== BUSINESS INSIGHTS =====")

price_increase = df[df["Strategy"].str.contains("Increase")]
discount_items = df[df["Strategy"].str.contains("Discount")]

print("\nProducts to increase price:")
print(price_increase["Product"].tolist())

print("\nProducts needing discounts:")
print(discount_items["Product"].tolist())

print("\nPricing engine completed analysis successfully.")
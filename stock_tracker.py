import random
from datetime import datetime

def display_banner():
    print("=" * 60)
    print("   📊 MEDSTOCK — Hospital Equipment Portfolio Tracker")
    print("   🏥 Track Your Medical Supply Investments")
    print("=" * 60)
    print(f"   🕐 {datetime.now().strftime('%A, %B %d, %Y  %I:%M %p')}")
    print("=" * 60)

# Medical supply stock prices (per unit)
stock_prices = {
    "SYRINGE":    {"price": 15.00,  "unit": "Box of 100", "category": "Consumables"},
    "GLOVES":     {"price": 450.00, "unit": "Box of 500", "category": "Consumables"},
    "XRAYMACH":   {"price": 85000.00, "unit": "Machine",  "category": "Equipment"},
    "VENTILATOR": {"price": 120000.00,"unit": "Unit",     "category": "Equipment"},
    "OXIMETER":   {"price": 2500.00,  "unit": "Device",   "category": "Devices"},
    "WHEELCHAIR": {"price": 8500.00,  "unit": "Unit",     "category": "Mobility"},
    "STETHSCPE":  {"price": 3200.00,  "unit": "Device",   "category": "Devices"},
    "SURGICAL":   {"price": 1200.00,  "unit": "Kit",      "category": "Surgical"},
    "BANDAGE":    {"price": 250.00,   "unit": "Box",      "category": "Consumables"},
    "SCANNER":    {"price": 95000.00, "unit": "Machine",  "category": "Equipment"},
}

def simulate_price_change(price):
    change = random.uniform(-5, 5)
    new_price = price + (price * change / 100)
    return round(new_price, 2), round(change, 2)

def view_market(portfolio):
    print("\n" + "=" * 60)
    print("        📈 LIVE MEDICAL SUPPLY MARKET")
    print("=" * 60)
    print(f"  {'CODE':<12} {'ITEM':<12} {'PRICE':>10} {'CHANGE':>8} {'UNIT'}")
    print("  " + "-" * 56)

    for code, info in stock_prices.items():
        new_price, change = simulate_price_change(info["price"])
        arrow = "🟢▲" if change > 0 else "🔴▼"
        owned = "⭐" if code in portfolio else ""
        print(f"  {code:<12} {info['category']:<12} ₹{new_price:>8.2f} {arrow}{abs(change):>4.1f}% {owned}")

    print("\n  ⭐ = Items in your portfolio")

def add_stock(portfolio):
    print("\n" + "=" * 60)
    print("        🛒 ADD TO PORTFOLIO")
    print("=" * 60)

    # Show available stocks
    print("\n  Available Medical Supplies:")
    for i, (code, info) in enumerate(stock_prices.items(), 1):
        print(f"  {i:2}. {code:<12} — ₹{info['price']:>10.2f} per {info['unit']}")

    code = input("\n  Enter stock code: ").strip().upper()

    if code not in stock_prices:
        print("  ❌ Invalid stock code!")
        return

    try:
        qty = int(input(f"  Enter quantity of {stock_prices[code]['unit']}: "))
        if qty <= 0:
            print("  ❌ Quantity must be positive!")
            return
    except ValueError:
        print("  ❌ Invalid quantity!")
        return

    info = stock_prices[code]
    total = info["price"] * qty

    if code in portfolio:
        portfolio[code]["quantity"] += qty
        portfolio[code]["invested"] += total
    else:
        portfolio[code] = {
            "quantity": qty,
            "invested": total,
            "buy_price": info["price"],
            "unit": info["unit"],
            "category": info["category"]
        }

    print(f"\n  ✅ Added {qty} {info['unit']} of {code}!")
    print(f"  💰 Amount invested: ₹{total:,.2f}")

def view_portfolio(portfolio):
    print("\n" + "=" * 60)
    print("        💼 MY MEDICAL SUPPLY PORTFOLIO")
    print("=" * 60)

    if not portfolio:
        print("  📭 Portfolio is empty! Add some stocks first.")
        return

    total_invested = 0
    total_current = 0

    for code, data in portfolio.items():
        current_price, change = simulate_price_change(stock_prices[code]["price"])
        current_value = current_price * data["quantity"]
        profit_loss = current_value - data["invested"]
        pl_icon = "📈" if profit_loss >= 0 else "📉"

        print(f"\n  🏥 {code} — {data['category']}")
        print(f"     📦 Quantity    : {data['quantity']} {data['unit']}")
        print(f"     💰 Buy Price   : ₹{data['buy_price']:,.2f}")
        print(f"     📊 Now Price   : ₹{current_price:,.2f}")
        print(f"     💵 Invested    : ₹{data['invested']:,.2f}")
        print(f"     💎 Current Val : ₹{current_value:,.2f}")
        print(f"     {pl_icon} Profit/Loss : ₹{profit_loss:,.2f}")
        print("  " + "-" * 56)

        total_invested += data["invested"]
        total_current += current_value

    total_pl = total_current - total_invested
    pl_icon = "📈" if total_pl >= 0 else "📉"

    print(f"\n  {'=' * 56}")
    print(f"  💰 Total Invested  : ₹{total_invested:,.2f}")
    print(f"  💎 Current Value   : ₹{total_current:,.2f}")
    print(f"  {pl_icon} Total P/L      : ₹{total_pl:,.2f}")
    print(f"  {'=' * 56}")

def remove_stock(portfolio):
    if not portfolio:
        print("  📭 Portfolio is empty!")
        return

    print("\n  Your stocks:", ", ".join(portfolio.keys()))
    code = input("  Enter stock code to remove: ").strip().upper()

    if code not in portfolio:
        print("  ❌ Stock not in portfolio!")
        return

    del portfolio[code]
    print(f"  ✅ {code} removed from portfolio!")

def save_report(portfolio, name):
    if not portfolio:
        print("  📭 Portfolio is empty!")
        return

    filename = f"portfolio_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    total_invested = 0

    with open(filename, "w") as f:
        f.write("=" * 60 + "\n")
        f.write("   MEDSTOCK — Hospital Equipment Portfolio Report\n")
        f.write(f"   Generated by: {name}\n")
        f.write(f"   Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")

        for code, data in portfolio.items():
            f.write(f"Stock    : {code}\n")
            f.write(f"Category : {data['category']}\n")
            f.write(f"Quantity : {data['quantity']} {data['unit']}\n")
            f.write(f"Invested : Rs.{data['invested']:,.2f}\n")
            f.write("-" * 40 + "\n")
            total_invested += data["invested"]

        f.write(f"\nTotal Invested: Rs.{total_invested:,.2f}\n")

    print(f"\n  ✅ Report saved as: {filename}")

def main():
    display_banner()
    name = input("  Enter your name: ").strip() or "Admin"
    print(f"\n  Welcome {name}! Manage your medical supply investments! 🏥")

    portfolio = {}

    while True:
        print("\n" + "=" * 60)
        print(f"  📊 MEDSTOCK | 👤 {name}")
        print("=" * 60)
        print("  1️⃣  View Live Market")
        print("  2️⃣  Add to Portfolio")
        print("  3️⃣  View My Portfolio")
        print("  4️⃣  Remove Stock")
        print("  5️⃣  Save Report")
        print("  6️⃣  Exit")
        print("=" * 60)

        choice = input("  Choose option (1-6): ").strip()

        if choice == "1":
            view_market(portfolio)
        elif choice == "2":
            add_stock(portfolio)
        elif choice == "3":
            view_portfolio(portfolio)
        elif choice == "4":
            remove_stock(portfolio)
        elif choice == "5":
            save_report(portfolio, name)
        elif choice == "6":
            print(f"\n  👋 Goodbye {name}! Happy investing! 📈")
            break
        else:
            print("  ❌ Invalid choice!")

        input("\n  Press Enter to continue...")

main()
"""Vitamin Tracker - check daily vitamin intake against recommended amounts.
Stdlib only. Run: python3 vitamin_tracker.py [--demo]
"""
import sys

RDA = {"Vitamin C": (90, "mg"), "Vitamin D": (15, "mcg"), "Vitamin B12": (2.4, "mcg"),
       "Iron": (18, "mg"), "Calcium": (1000, "mg"), "Vitamin A": (900, "mcg")}

def check(name, amount):
    rda, unit = RDA[name]
    pct = amount / rda * 100
    if pct >= 100: verdict = "✅ Enough"
    elif pct >= 50: verdict = "⚠️ Half — eat more of it"
    else: verdict = "❌ Low — consider food sources first"
    print(f"  {name:<12} {amount} {unit} / {rda} {unit} ({pct:.0f}%) — {verdict}")

def demo():
    print("\n💊 Daily vitamin check (demo):")
    check("Vitamin C", 75); check("Vitamin D", 10); check("Iron", 12)
    print("Demo: checked Vitamin C, D and Iron")

def main():
    if "--demo" in sys.argv:
        demo(); return
    print("Vitamins tracked: " + ", ".join(RDA))
    while True:
        name = input("\nVitamin name (or 'done'): ").strip()
        if name.lower() == "done": break
        match = next((k for k in RDA if k.lower() == name.lower()), None)
        if not match:
            print("Not tracked. Try: " + ", ".join(RDA)); continue
        try:
            amt = float(input(f"Amount taken today ({RDA[match][1]}): "))
            check(match, amt)
        except ValueError:
            print("Enter a number.")

if __name__ == "__main__":
    main()

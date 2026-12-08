"""Module 7 - Arrays Exercise 2: Testing Scenarios
Runs test cases for the Jumpin' Jive Coffee Shop calculation.
"""

ADD_IN_NAMES = ["whipped cream", "cinnamon", "chocolate sauce", "amaretto"]
ADD_IN_PRICES = [0.89, 0.25, 0.59, 1.50]


def calculate_order(items):
    total = 2.00
    messages = []
    for item in items:
        item = item.strip().lower()
        if item == "done":
            break
        if item in ADD_IN_NAMES:
            position = ADD_IN_NAMES.index(item)
            price = ADD_IN_PRICES[position]
            total += price
            messages.append(f"{item.title()}: ${price:.2f}")
        else:
            messages.append("Sorry, we do not carry that")
    return round(total, 2), messages


test_cases = [
    ("One add-in", ["whipped cream", "done"], 2.89),
    ("Two add-ins", ["whipped cream", "cinnamon", "done"], 3.14),
    ("All four add-ins", ["whipped cream", "cinnamon", "chocolate sauce", "amaretto", "done"], 5.23),
    ("Invalid add-in", ["vanilla", "done"], 2.00),
    ("No add-ins", ["done"], 2.00),
    ("Invalid and valid add-ins", ["vanilla", "amaretto", "done"], 3.50),
]

print("Jumpin' Jive Coffee Shop - Testing Scenarios")
print("--------------------------------------------")
all_passed = True
for name, items, expected in test_cases:
    actual, messages = calculate_order(items)
    passed = actual == expected
    all_passed = all_passed and passed
    print(f"\n{name}: {'PASS' if passed else 'FAIL'}")
    for message in messages:
        print(message)
    print(f"Expected: ${expected:.2f}")
    print(f"Actual:   ${actual:.2f}")
print("\nAll tests passed." if all_passed else "\nSome tests failed.")

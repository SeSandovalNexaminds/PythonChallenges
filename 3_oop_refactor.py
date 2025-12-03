"""
Challenge 3: OOP Refactor

Goal:
Refactor the procedural code below into a clean, object-oriented design.

Tasks:
1. Create a base class `Employee` with shared attributes and a method to compute a bonus.
2. Create subclasses for Manager, Developer, and Intern that each override the bonus method.
3. Add a Company class that aggregates employees and calculates the total bonus payout.
4. Print each employee’s bonus and the total payout.

Focus on:
- Inheritance and polymorphism
- Encapsulation and readability
- Avoiding duplicated logic
"""


employees = [
    {"name": "Alice", "role": "manager", "salary": 90000},
    {"name": "Bob", "role": "developer", "salary": 70000},
    {"name": "Eve", "role": "intern", "salary": 30000},
]

# Procedural code to refactor
def calculate_bonus(employee):
    if employee["role"] == "manager":
        return employee["salary"] * 0.15
    elif employee["role"] == "developer":
        return employee["salary"] * 0.10
    else:
        return employee["salary"] * 0.05
    
if __name__ == "__main__":
    total = 0
    for e in employees:
        bonus = calculate_bonus(e)
        total += bonus
        print(f"{e['name']} ({e['role']}): Bonus ${bonus:,.2f}")

    print(f"\nTotal Company Bonus Payout: ${total:,.2f}")

# Final expected output:

# Alice (manager): Bonus $13,500.00
# Bob (developer): Bonus $7,000.00
# Eve (intern): Bonus $1,500.00
# Total Company Bonus Payout: $22,000.00
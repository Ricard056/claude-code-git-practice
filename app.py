"""
Expense Tracker — Git Demo App
Usado para practicar: branches, commits, merges.
"""

expenses = []

def add_expense(description, amount):
    expenses.append({"description": description, "amount": amount})
    print(f"  Agregado: {description} — ${amount}")

def show_summary():
    print("\n===== RESUMEN DE GASTOS =====")
    if not expenses:
        print("  Sin gastos registrados.")
        return
    for e in expenses:
        print(f"  {e['description']:<20} ${e['amount']:.2f}")
    total = sum(e["amount"] for e in expenses)
    print("-" * 31)
    print(f"  {'TOTAL':<20} ${total:.2f}")
    print("=" * 31 + "\n")

if __name__ == "__main__":
    print("Iniciando Expense Tracker v1.0\n")
    add_expense("Cafe", 4.5)
    add_expense("Transporte", 12.0)
    add_expense("Almuerzo", 8.75)
    show_summary()

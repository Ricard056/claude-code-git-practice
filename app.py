"""
Expense Tracker — Git Demo App
Usado para practicar: branches, commits, merges.
"""

expenses = []

CATEGORIES = ["Comida", "Transporte", "Entretenimiento", "Otro"]

def add_expense(description, amount, category="Otro"):
    if category not in CATEGORIES:
        print(f"  Categoria invalida. Usa: {CATEGORIES}")
        return
    expenses.append({"description": description, "amount": amount, "category": category})
    print(f"  Agregado: [{category}] {description} — ${amount}")

def show_summary():
    print("\n===== RESUMEN DE GASTOS =====")
    if not expenses:
        print("  Sin gastos registrados.")
        return
    for e in expenses:
        print(f"  [{e['category']:<15}] {e['description']:<15} ${e['amount']:.2f}")
    total = sum(e["amount"] for e in expenses)
    print("-" * 31)
    print(f"  {'TOTAL':<20} ${total:.2f}")
    print("=" * 31)

    print("\n--- Por categoria ---")
    for cat in CATEGORIES:
        subtotal = sum(e["amount"] for e in expenses if e["category"] == cat)
        if subtotal > 0:
            print(f"  {cat:<20} ${subtotal:.2f}")
    print("=============================\n")

if __name__ == "__main__":
    print("Iniciando Expense Tracker v1.1 — con categorias\n")
    add_expense("Cafe", 4.5, "Comida")
    add_expense("Transporte", 12.0, "Transporte")
    add_expense("Almuerzo", 8.75, "Comida")
    add_expense("Netflix", 15.0, "Entretenimiento")
    show_summary()

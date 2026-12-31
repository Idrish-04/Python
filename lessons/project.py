"""Calculate the subtotal and sales tax for a fruit basket."""


def calculate_totals(basket, tax_rate):
    subtotal = sum(weight * unit_price for _, weight, unit_price in basket)
    tax = subtotal * tax_rate
    return subtotal, tax, subtotal + tax


if __name__ == "__main__":
    basket = [
        ("Peaches", 3.0, 2.99),
        ("Pears", 5.0, 1.66),
        ("Plums", 2.5, 3.99),
    ]
    subtotal, tax, total = calculate_totals(basket, 0.06625)
    print(f"Subtotal: ${subtotal:,.2f}")
    print(f"Sales tax: ${tax:,.2f}")
    print(f"Total: ${total:,.2f}")

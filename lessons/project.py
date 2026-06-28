basket=[
    ("Peaches",3.0,2.99),
    ("Pears",5.0,1.66),
    ("Plums",2.5,3.99)
]
subtotal=0.0
for item in basket:
    fruit,weight,unit_price=item
    subtotal+=(weight*unit_price)

tax_rate=0.06625
tax_amt=subtotal+tax_rate
total=subtotal+tax_amt

print("Subtotal ",subtotal)
print("Sales Tax:",tax_amt)
print("Total:",(total))
print("Sales Tax:   ${:,.2f}".format(tax_amt))
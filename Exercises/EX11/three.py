def capitalize(items):
    return[str(item).capitalize() for item in items]
print(capitalize(["bhesa","bheesii","bhesuu","bhesiyaa"]))
#
def add_item(items,item):
    items.append(item)
    return items
print(add_item(["ik",1,22,3,4],['2',"23","33"]))
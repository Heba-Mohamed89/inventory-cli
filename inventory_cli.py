inventory={}
while True:
   item_name=(input("enter item name: ")).strip().lower()
   if item_name== "done":
    break
   item_price=float(input("enter item price: "))
   inventory[item_name]=item_price
print("\nCurrent inventory: ")
if not inventory:
   print("Inventory is empty.")
else:
    for item,price in inventory.items():
      print(f" - {item}: {price}")  
      total_prices=sum(inventory.values())
      print(f"total price: {total_prices}")      
while True:
   query=(input("\nsearch item : ")).strip().lower()
   if query == "exit":
      break
   if query in inventory:
      print(f"Found:{query} -> {inventory[query]}")   
   else:
      print("Item not found.")

from services.store_services import Store
from Tools_database.session_database import Product
store=Store()
message_input="""
1.Add Product
2.Show Products
3.Buy Product
4.Show Total Value
5.Update Product
6.Delete Product
7. Exit
Enter your choice: """
print(f"{"="*5} WELCOM IN THE STORE {"="*5}")
while True:
  choice=input(message_input)
  if choice in("1","add product"):
    name=input("Enter name of product : ")
    price=store.check_number(f"Enter price of {name} : ",float)
    quantity=store.check_number(f"Enter quantity of {name} : ",int)
    product=Product(name=name,price=price,quantity=quantity)
    store.add_product(product)
  elif choice in("2","show product"):
    store.show_product()
  elif choice in("3","bay product"):
    id=store.check_number("Enter id product wich you want to bay : ",int)
    order=store.check_number("Enter quantity of wich you want to bay:",int)
    store.bay_product(id,order)
  elif choice in("4","show total value"):
    store.show_total()
  elif choice in("5","Update Product"):
    id=store.check_number("Enter ID product for update data : ",int)
    new_price=store.check_number("Emter new price of product : ",float)
    new_quantity=store.check_number("Enter new quantity of product : ",int)
    store.update_product(id,new_price,new_quantity)
  elif choice in("6","Delete Product"):
    ID=input("Enter ID product to delete data: ")
    store.delete_product(ID)
  elif choice in("7","exit"):
    print("Godbay")
    print("Porograme Finich")
    break
  else:
    print("Please choose the correct one from the selections")
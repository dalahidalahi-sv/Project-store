from database.session_database import Product,SessionLocal,select

class Store:
  def __init__(self):
    pass
  def add_product(self,product):
    try:
      with SessionLocal.begin() as session:
        session.add(product)
      print("your data  is save in the store")
    except Exception as e:
      print(f"Faild to add user {e}")
  def show_product(self):
    statement=(
      select(Product)
    )
    with SessionLocal() as session:
      products_data=session.scalars(statement).all()
      if products_data:
        for product in products_data:
          print("ID: ",product.product_id),
          print("Name: ",product.name)
          print("Price: ",product.price),
          print("Quantity: ",product.quantity)
        return 
      else:
        print("sorrey You don't have any product")
  def bay_product(self,id,order):
    statement=(
      select(Product)
      .where(Product.product_id == id)
    )
    with SessionLocal.begin() as session:
      product=session.scalar(statement)
      if product is None:
        print("ID {id} not found in databade")
        return
      result_fouction=self.calcul_quantity(order,product)
      if result_fouction == False:
        return
    print("thenk you for choice my store Enjoy your order")
  def show_total(self):
    statement=(
      select(Product)
    )
    total=0
    with SessionLocal() as session:
      products=session.scalars(statement)
      if products:
        for product in products:
          calcul=product.price * product.quantity
          total +=calcul
      else:
        print("You don't have any product in the store")
        return
    print(f"the total of all product in the store = {total}")
  def update_product(self,id,new_price,new_quantity):
    with SessionLocal() as session:
      product=session.get(Product,id)
      if product is not None:
        product.price=new_price
        product.quantity=new_quantity
        session.commit()
        print("Product Data Was Update")
        return
      else:
        print("ID {id} not found in databade")
        session.rollback()
        return
  def delete_product(self,id):
    with SessionLocal() as session:
      product=session.get(Product,id)
      if product is not None:
        session.delete(product)
        session.commit()
        print("product was deleted")
        return 
      else:
        session.rollback()
        print(f"ID {id} Not Found in Database")

  def calcul_quantity(self,order,product):
    if order > product.quantity:
      print("soory we don't have the quantity now ")
      return False
    product.quantity-=order
  @staticmethod
  def check_number(massage,check_type):
    while True:
      try:
        number=check_type(input(massage))
        return number
      except ValueError:
        print("you can write only number not string")
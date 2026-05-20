
    def __init__(self):
        brand = self.brand
        price = self.price 

    def welcome(self):
        print(f"my car brand is : {self.brand} , it is price is : {self.price}")



c1 = car("toyta",12344)
print(c1.brand , c1.price)

welcome()
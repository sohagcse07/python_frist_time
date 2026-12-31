class Product:

    def __init__ ( self , product_name , price , quanty ):

        self.__product_name = product_name
        self.__product_price = price
        self.Product_quantity = quanty
    
    def Product_name(self):

        return self.__product_name
    
    def price (self):

        return self.__Product_price
    
    def total_price(self):

        return self.__product_price * self.Product_quantity
    def __str__(self):

        return ( f"{self.__product_name}: ${self.__Product_price} X {self.Product_quantity} = ${self.total_price()}")
    


class shophing:

    def __init__(self):
        self.products = []


    def add_product(self , product):

        self.products.append(product)

        print(f"{product.product_name} add in shop")

    def remove_product ( self, product_name):

        for i in self.products:

            if i.product_name.lower() == product_name.lower():
                self.products.remove(i)

                print(f"{product_name} removed ")
                return
        
        print("product not found ")

    def claculat_total ( self ):

        return sum( product.total_price() for product in self.products )
    
    def display(self):

        if not self.products:

            print( "Your shop is empty ")
        else:

            print("your shoping card!")
            
            for i in self.products:

                print(i)
            print(f"\n total amount : {self.claculat_total()}")


cart = shophing()

pq = Product("laptop" , 1000 , 1 )
pq2 = Product("Mouse" , 25 , 2 )
pq3 = Product( "keyboard" , 50 , 1 )


cart.add_product(pq)
cart.add_product(pq2)
cart.add_product(pq3)


cart.display()

cart.remove_product("Mouse")

cart.display()
    
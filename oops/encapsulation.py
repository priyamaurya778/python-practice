#example-1
#class Employee:
#    def __init__(self, name, salary):
#        self.name = name
#        self.__salary = salary
#emp = Employee("Chris", 50000)
#print(emp.name)
#print(emp._Employee__salary)
#print(emp.__salary)


#example-2
class ShoppingCart:
    def __init__(self):
        self.__items = []
    def add_items(self, item , price):
        self.__items.append((item, price))
        print(item, "Added to cart")
    def remove_items(self, item):
        for product in self.__items:
            if product[0] == item:
                self.__items.remove(product)
                print(item, "Removed from cart")
                return
        print("Item not found")
    def calculate_total(self):
        total = 0
        for item, price in self.__items:
            total += price
        return total
cart = ShoppingCart()
cart.add_items("Laptop", 50000)
cart.add_items("Mouse", 1000)
print("Total price : ", cart.calculate_total())
cart.remove_items("Mouse")
print("Final price : ", cart.calculate_total())
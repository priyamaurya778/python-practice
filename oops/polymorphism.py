#Method Overriding / Runtime Polymorphism
#class Animal:
#    def sound(self):
#        print("Animal make sounds")
#class Dog(Animal):
#    def sound(self):
#        super().sound()
#        print("Dog barks")
#d = Dog()
#d.sound()


#Method overloading / Compile time Polymorphism

# -> using default arguments
#class Calculator:
#    def add(self, a, b, c = 0):
#        return a + b + c
#obj = Calculator()
#print(obj.add(20, 30))
#print(obj.add(10, 20, 30))


# -> using *args
class Calculator:
    def add(self, *args):
        return sum(args)
ob = Calculator()
print(ob.add(10, 20, 30, 40))
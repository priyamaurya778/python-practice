#Single Inheritance
#class Bank:
#    def display(self):
#        print("Parent class constructor called!")
#class icici(Bank):
#    def show(self):
#        print("Child class method!!")
#ob = icici()
#ob.display()


#Multilevel Inheritance
#class GrandParent:
#    def gp(self):
#        print("Grandparent method")
#class Parent(GrandParent):
#    def p(self):
#        print("Parent method")
#class Child(Parent):
#    def c(self):
#        super().p()
#        print("Child method")
#obj = Child()
#obj.c()



#Multiple Inheritance
#class Father:
#    def skills(self):
#        print("Father can clean")
#class Mother:
#    def talent(self):
#        print("Mother can cook")
#class Child(Father, Mother):
#    def hobbies(self):
#        print("Child is reading")
#obj = Child()
#obj.skills()
#obj.talent()
#obj.hobbies()


#Hierarchial Inheritance
class Father:
    def work(self):
        print("Father works!!")
class Child1(Father):
    def hobby1(self):
        print("Child1 reads")
class Child2(Father):
    def hobby2(self):
        print("Child2 paints")
obj1 = Child1()
obj1.hobby1()
obj2 = Child2()
obj2.hobby2()
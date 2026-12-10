class Animal():   #父類別
    def __init__(self,name):
        self.name=name
    def fly(self):
        print(f"{self.name} fly!")
class Bird(Animal):   #子類別
    def mymethod(self):
        print("Hello World")

p=Bird("parrot")
p.fly()
p.mymethod()
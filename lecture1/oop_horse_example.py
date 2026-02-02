class horse:
    hair="black"
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def shout(self):
        print("moo")

    def eat(self,food):
        if len(food) > 0:
            temp=food.pop(0)
            print("eat " ,temp)
        else:
            print("no food")
    def change_color(self,color):
        self.hair=color

if __name__ == "__main__":
    h = horse("Bob", 12)
    food=["apple","banana","cherry"]

    h.shout()
    h.eat(food)
    h.eat(food)
    h.eat(food)
    h.eat(food)

    print(h.hair)
    h.change_color("white")
    print(h.hair)
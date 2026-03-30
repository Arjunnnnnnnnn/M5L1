class parrot:
    x='parrot is'
    a='bird'
    b='fly'
    def __init__(self):
        self.name=input('Enter name of parrot : ')
        self.color=input('Enter color of parrot : ')
        self.age=input('Enter age of parrot : ')
    def info(self):
        print(self.name,self.color,self.age)
pakshi=parrot()
print(pakshi.x)
print(pakshi.b)
print(pakshi.a)
pakshi.info()
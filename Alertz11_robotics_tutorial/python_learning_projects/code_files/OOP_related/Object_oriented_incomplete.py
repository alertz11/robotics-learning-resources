

# what does a class define? a class defines the level of the

# : Microwave is not necessary, it is called a type annotation and is basically just a good practice. 
# some more examples of type annotations are age: int = 30 as int is the data type. i dont fully understand this at this point and therefore am a bit curious on how a microwave
#  is a datatype, although it could be defined through the class

# initalisers - customises each microwave that is being created. "dundar"(not sure what the video meant by this, what is "dundar") method called __init___
#underneath the __init__ put any code that you want the class to run because that is where you put it. 
#then define
#self is the actual instance of the class - it defines the data within the class - as shown in the smeg.brand as smeg replaces the self in self.brand. self is just a placeholder for another value to fill
#self shows that the thing that you are referencing actually belongs within the class. 

#Methods - make the (in this instance) microwave actually do things such as change values - as shown in def turn_off(self) and def turn_on(self)

#Dunder methods - these include 



#coding challenge: make this same thing but with a race track: how could this work??



class Microwave:
    def __init__(self, brand: str, power_rating: str) -> None:
        self.brand: str = brand
        self.power_rating: str = power_rating
        self.turned_on: bool = False
    
    def turn_on(self):
        if self.turned_on:
            print(f'Microwave ({self.brand}) is already turned on.')
        else:
            self.turned_on = True
            print(f'Microwave ({self.brand}) is turned on!')

    def turn_off(self):
        if self.turned_on:
            self.turned_on = False
            print(f'Microwave ({self.brand}) is turned off!')
        else:
            print(f'Microwave ({self.brand}) is already turned off')

    def run(self, seconds: int):
        if self.turned_on:
            print(f'Running ({self.brand}) for {seconds} seconds')
        else:
            print(f'NOTHING IS HAPPENING - COULD THE MICROWAVE BE OFF?')

    def __add__(self, other):
        return f'{self.brand} + {other.brand}'


    def __mul__(self, other):
        return f'{self.brand} * {other.brand}'

    def __str__(self):
        return f'{self.brand} (rating: {self.power_rating})'
smeg: Microwave = Microwave('smeg','B')
bosch: Microwave = Microwave('bosch','C')

print(smeg)
print(smeg + bosch)
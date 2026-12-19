from multiprocessing.sharedctypes import Value
from typing import Callable
capital_cities: dict[str, str] = {"Texas": "Houston",
                                 "Florida": "Miami",
                                   "France": "Paris"}
                                
   # print(help(capital_cities))


# what nick failed to realise is that he has to create a system to sort the inputs so that they match up together. - this is an issue because 
#for this to not spit out the not defined error then you must first put some kind of placeholder for the input therefore - think deeply about this problem - maybe it is time to learn about matrices again lol. 
#logic behind this is that i created a new dictionary and intend on adding capital_holding dictionary to the Capital_cities dictionary as it is pretty difficult to find the right solution as it consistently throws errors
# at me for insignificant things like it being the "wrong data type" and then i define it as a str and it still doesn't work therefore i have concluded that this is the most effective method of finding the correct solution

# all dictionaries run off of values and keys. values are the heading and the key is what is attached to that value. 


new_capital_state = ""
new_capital_city = ""
capital_holding: dict[str, str] = {} 

while True:
    usr_input = int(input("1 for printing capital cities, 2 for inputting a new state, 3 for inputting a new city, 4 to exit the program, 5 to push data new cites to capital cities 6 to print held data. Select options: "))
    if usr_input == 2:
        new_capital_state: str = str(input("what is the new state? "))_
        capital_holding[new_capital_state] = new_capital_city
        print(capital_cities)

    if usr_input == 3:
        new_capital_city: str = str(input("what is the capital city of the new state? "))
        capital_holding[new_capital_state] = new_capital_city #updates the capital_holding database to hold the new values. [new_capital_state] is the values and city is the key
        print(capital_holding)

    if usr_input == 5:
        capital_cities.update(capital_holding)

    if usr_input == 1:
        print(capital_cities)

    if usr_input == 4:
        print("exiting program....")
        break
    
    if usr_input == 6:
        print(capital_holding)



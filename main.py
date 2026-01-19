import random

names_string=input("welcome to whose wallet \n you will give me list of name, and I will pick person to pay \n If you are ready, entre the name separated by a comma\n")
names=names_string.split (", ")
length = len (names)-1
random_number = random.randint(0,length)
random_person=names[random_number]


print(f"please ask' {random_person} ' to take his wallet out. dinner is on him")


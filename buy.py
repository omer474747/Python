import random 
pin_code=random.randint(1000,9999)
user_input=int(input("enter a 4 digit pin code:"))
if len (str(user_input)) > 4 or len (str(user_input)) < 4:
print("please enter 4 digits ")
elif user_ input==pin_gode:
print("success! PIN code matched")
else:
print('failure! PIN code did not matched')
print(f'the comouter generated this PIN: {pin_code}')

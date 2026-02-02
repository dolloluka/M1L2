import random
chars="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
my_password=""
number=int(input("parola uzunluğu ne kadar olsun:"))
for i in range(number):
    my_password+=random.choice(chars)
    

print(my_password)
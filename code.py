import random
import logo
import os
os.system('clear')
logo.mylogo()
PersonCount=int(input("Enter how many persons wants play : "))
NameNum={}
RandomNum=random.randint(1,100)
CloserNum=100
winner=''
for i in range(0,PersonCount):
    print(f"===========player{i+1}==========")
    name=input(f"Player {i+1} name : ")
    number=int(input(f"Player {i+1} number : "))
    os.system('clear')
    logo.mylogo()
    
    difference=abs(RandomNum-number)
    if difference<CloserNum:
        CloserNum=difference
        winner=name
os.system('clear')
logo.mylogo()
print(f'Differenc = {CloserNum}')
print(f'{winner} Won this game')
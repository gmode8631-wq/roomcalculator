import time
for i in range(1,101):
    print(f"\rDownloading : {i}%\033[94m" ,end="")
    time.sleep(0.05)
def room1():
    print("\n\033[033m------- room : 1 -------")
    choice = input("\033[033mSet number of Room : ")
    if choice == "1":
       calculator()
       room1()
    elif choice == "2":
       room2()
    elif choice == "0":
       exit()
    else:
       print("Invalid Number")
       room1()
def room2():
    print("\033[033m------- room : 2 -------")
    choice = input("\033[033mSet number of room :")
    if choice == "1":
       room1()
    elif choice == "0":
       exit()
    else: 
       print("Invalid Number")
       room2()
def calculator():
    print("\033[033m----Calculator----")
    num1 = float(input("\033[94mValue 1 :"))
    num2 = float(input("\033[94mValue 2 :"))
    result = num1 + num2
    print(" result is : " ,result)

room1()	

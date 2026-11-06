#۰۱۲۳۴۵۶۷۸۹

list1 = [ 1 , 5 , 50 , 3 , 8 , 90 ]
print(list1)
print(list1.index(8))
list1[4] = 80
print(list1)

list2 = [ 10 , 20 ,[ 300 , 400 ,[ 5000 , 6000 ], 500 ], 30 , 40 ]
print(list2)
list2[2][2].insert(2 , 7000)
print(list2)


number = input("enter e number: ")
number = number.replace("1" ,"۱")
number = number.replace("2" ,"۲")
number = number.replace("3" ,"۳")
number = number.replace("4" ,"۴")
number = number.replace("5" ,"۵")
number = number.replace("6" ,"۶")
number = number.replace("7" ,"۷")
number = number.replace("8" ,"۸")
number = number.replace("9" ,"۹")
number = number.replace("0" ,"۰")
print(number)

username = "Mozhdeh"
password = "2011"
user = input("enter a username: ")
user_pass = input("enter a password: ")

if user==username and user_pass==password: 
    print("welcome!")
else : 
    print("Incorrect username or password! ")
"""
Exercises:
1) از کاربر گرید بگیرید و بازه نمره او را تعیین کنید . 
2) برنامه ای بنویسید که 5 عدد از کاربر بگیرد و کوچکترین و بزرگترین آنها را چاپ کند
3) برنامه ای برای تشخیص کامل بودن عدد بنویسید .
4)برنامه ای بنویسید که آیتم های یک لیست را از اول به آخر بنویسد.
5)
"""

"""
grade = input("please enter a grade : ")   

if grade == "A" or grade == "a" :
    print("your score range is 17 to 20")
elif grade == "B" or grade == "b" :
    print("your score range is 14 to 17")
elif grade == "C" or grade == "c" :
    print("your score range is 10 to 14")
elif grade == "F" or grade == "f" :
    print("your score range is 0 to 10")
else :
    print("Invalid grade.")



big = None
small = None

for i in range(5) :
    number = int(input("enter a number :"))

    if big is None or number > big :
        big = number

    if small is None or number < small :
        small = number


print(f"{"Largest"} {big}")
print(f"{"Smallest"} {small} ")


                                 
num = int(input("please enter a number :"))
total = 0
for i in range(1 , num) :
    if num % i == 0 :
        total += i

if total == num :
    print("Perfect Number")
else :
    print("not a Perfect Namber")
"""

colers = [ "blue" , "red" , "green" , "black" , "pink"]
colers_list = []
for coler in range(len(colers) -1, -1 , -1) :
    colers_list.append(colers[coler])

print(colers_list)



n1 = int(input("please enter a number : "))
n2 = int(input("please enter a number : "))
evens = []
odds = []

if n1 > n2 :
    n1 , n2 = n2 ,n1
for i in range(n1, n2):
    if i % 2 == 0:
         evens.append(i)
    else:
      odds.append(i)
print(evens)
print(odds)
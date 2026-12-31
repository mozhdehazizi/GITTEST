fname = ["Mozhdeh" , "Asal" , "Sara"]
lname = ["Azizi" , "Karimi" , "Mohammdi"]
age = [15 , 18 , 17 ]

details = []
 
for i in range(len(fname)):
    details.append([fname[i],lname[i],age[i]])

print(details)


print("_"*60)

info = ["mozhdeh" , 2026 ,"azizi" , "mozhdeh" , True, "mozhdeh" , "mozhdeh" , 1405, "mozhdeh" , 7.22 , "mozhdeh" ]
new_info = []

for i in info :
    if not i in new_info :
        new_info.append(i)

print(new_info)
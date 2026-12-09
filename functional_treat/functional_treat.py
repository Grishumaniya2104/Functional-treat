marks=[90,78,69,99,89,79,86,10,35,25,37,19,62,77,33,21,93,72,91,11]


print("Total student:-",len(marks))

print("Highest marks:-",max(marks))

print("Lowest marks:-",min(marks))

print("Average marks:-",sum(marks)/20)



passed=0
failed=0
total=0



for mark in marks:
    if mark >= 40:
        passed+=1
    else:
        failed+=1

    if mark==100:
        total+=1

print("Passed:-",passed)

print("Failed:-",failed)

print("Passed percentage",passed/len(marks)*100)

print("Sorted marks:-",sorted(marks))

print("Sorted reverse:-",sorted(marks,reverse=True))

n= int(input("Enter marks for search:"))

if n in marks:
    print("Student is in the list:")
else:
    print("Student is not in the list:")








# create, access([],.get()),add,remove(pop,popitem,del,clear),modify(dict[]=[]),methods(keys(),values(),items())
# You can use the in and not in operators.

student = {
    "name" : "satyam",
    "age":20,
    "city":"chandigarh",
    "phone":"9658742013"
}

print(student["city"])
# print(student["address"])

print(student.get("city"))
print(student.get("address","Not Available"))

# add one element in dict 
student["address"] =  "Zirakhpur"
student["address1"] =  "34A"
# add multiple element in dict 
student.update({
    "height":"5.6 inch",
    "weight":"65 KG"
})
print(student)


print(student.get("address1"))



# remove element from dict 
student.pop("address1")
print(student)

student.popitem()
print(student)

del student["address"]
print(student)

# student.clear()
# print(student)


# dict method 
print(student.keys())
print(student.values())
print(student.items())


stu = list(student.items())

print(stu)
print(stu[4])
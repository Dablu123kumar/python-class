

# for creating a empty dictionary
# products = {}
# # for creating empty set 
# products1 = set()

# print(type(products))
# print(type(products1))


products = {"hello","mango","world",8,4,5.7,True,8,4,"hello","world"}

print(type(products))
print(products)

# add operation 
products.add("apple")
print(products)

products.update({"india","sunday",47,87})
print(products)


# remove operation 

products.remove("sunday")
print(products)

products.discard("sunday")
print(products)
print('this is poped element' , products.pop())
print(products)

products.clear()
print(products)




# set operation
A = {88,77,66,44}
B = {78,45,12,34,75}
C = {88,77,66,44}
D = {78,45,12,34,75,88,77,66,44}

print(A | B)

print(A & B)
print(B & A)

print(A - B)
print(B - A)


  
print("symetric difference",A^B)

print(C.issubset(D))
print(D.issuperset(C))







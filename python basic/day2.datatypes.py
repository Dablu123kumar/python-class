# 1 - numeric data types

# int,float,complex 
a = 5
b = 9 
print('type of a is : ' , type(a))
print(f"type of a  is : {type(a)}")
c = a + b
d = b/a
# print(type(c))
# print(type(d))
# height = 5.6
# print(type(height))

# complex data type 

complex_number = 10 + 5j
complex_number1 = 5 + 7j
result = complex_number + complex_number1
# print(type(complex_number))
# print(complex_number.imag)
# print(complex_number.real)
# print(type(result))


# STRING data types 
# string is immutable means it can not be change once writen
str = "this is string"
print(type(str))
# strings method
print(len(str))

# element access method by indexing 
# f = str[5]
# g = str[6]
# print(f+g)

# str[5] = 'h'
# print(str)

# print(str.upper())
# print(str.lower())
# print(str.capitalize())
# print(str.title())

# print(str.count('i'))
# print(str.isupper())

str1 = "this is string"
# splited_string1 = str1.split()
# print(splited_string1)

# splited_string = str1.split(",")
# print(splited_string)


# string join 


# result1 = ", ".join(splited_string1)
# print(result1)














# secquence datatype
# list data types 
# it store data in order way and it is mutable
fruits = ["mango","banana","apple","guava","greps","banana","apple","guava","greps",4,5.5,True]
fruits1 = ["mango","banana","apple","guava","greps",4,5.5,True]
# print(type(fruits))

# print(fruits[2])

# fruits[3] = "orange"
# print(fruits)
# print(fruits+fruits1)

# slicing 
short_portion = fruits[1:4]
short_portion1 = fruits[:4]
short_portion2 = fruits[1:]
short_portion3 = fruits[1:6:2]
short_portion4 = fruits[-1:-6]

# print(short_portion)
# print(short_portion1)
# print(short_portion2)
# print(short_portion3)
# print(short_portion4)

print(fruits[-1:-7:-3])

num = [8,4,3,7,2,8,9,4,6,5]



# num.sort(reverse=True)

# print(num)
# print(num.index(8))

# insertion
# num.append(55)
# print(num)

# num.remove(8)
# print(num)


# delete multiple element
# del num[1:4]

# print(num)

# insert multiple element 

# num.extend([77,44,66,11,33])

# print(num)

# num.append([44,66,55,77])
# print(num)































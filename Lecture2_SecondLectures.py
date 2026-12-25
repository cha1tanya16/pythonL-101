## STRINGS

# str1 = "Thi s is a string"
# str2 = ' This is another string'
# str3 = """This is a multi-line string."""

# \n - next line
# str1= "Thi s is a string. \nWe are printing this a line below"
# print (str1)

# str1 = "Health"
# str2 = "Center"
# print(str1 +  " " + str2)

# str1 = "Health"
# print(len(str1))

# #INDEXING & SLICING
str1 = "Chaitanya"
# print(str1[2])
# print(str1[0])
# print(str1[0 :4])
# print(str1[0 :len(str1)])

# # print(str1[:4]) #from 0 till 4
# # print(str1[0:]) #from 0 till end

# print(str1[-5:-1])
# print(str1[-5:-0])   

## STRING Functions..

# strA = "Chaitanya"
# # print(strA.endswith("ya")) - check if the string ends with "ya"
# # print(strA.endswith("o"))

# strA = "Chaitanya"
# print(strA.capitalize())

# strA = "Chaitanya"
# print(strA.replace("a", "A")) #replaces all occurrences of "a" with "A"

# strA = "Chaitanya"
# print(strA.find("a")) # returns the index of first occurrence of "a"
# print(strA.find("Chaitanya"))
# print(strA.find("chaitanya"))

# strA = "Chaitanya"
# print(strA.count("a"))  # returns the number of occurrences of "a" in the string

## EXCERCISE
# WAP TO INPUT USERS FIRST NAME AND PRINT ITS LENGHT

# print(len(input("Enter Your First Name:")))

#OR
# name= input("Enter Your First Nmae:")
# print ("Lenght of the name is :", len(name))

#WAP TO FIND THE OCCURENCE OF '$' IN A STRING

str1 = input("Enter a string:")
print("The number of $ in the string is:", str1.count("$"))
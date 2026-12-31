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

### STRINGS ARE IMMUTABLE - meaning we cannot change the values of a string after it has been created.

# #INDEXING & SLICING
# str1 = "Chaitanya"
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
# name= input("Enter Your First Name:")
# print ("Length of the name is :", len(name))

#WAP TO FIND THE OCCURENCE OF '$' IN A STRING

# str1 = input("Enter a string:")
# print("The number of $ in the string is:", str1.count("$"))


### CONDITIONAL STATEMENTS

# age = 56
# if(age>=18):
#     print("You can Drive..")
#     print("You can vote..")

# light = "yellow"
# if(light == "green"):
#     print("GO")
# elif(light == "yellow"):
#     print("WAIT")
# elif(light == "red"):
#     print("STOP")
# else:
#     print("INVALID LIGHT")    


# marks = int(input("Enter your marks:"))

# if(marks>=90 and marks<=100):
#     Grade = "A"
# elif(marks>=80 and marks<90):
#     Grade = "B"
# elif(marks>=70 and marks<80):
#     Grade = "C"
# else:
#     Grade = "D"
# print("Grade of the student ->", Grade)

#NESTING
# age = 12
# if(age>=18):
#     if(age>=80):
#         print("CANNOT DRIVE")
#     else:
#         print("CAN DRIVE")
# else:
#     print("CANNOT DRIVE")            


#WAP TO CHECK IF NUMBER IS ODD OR EVEN

# num = int(input("Enter a number:"))

# if(num%2 == 0):
#     print("NUMBER IS EVEN")
# else:
#     print("NUMBER IS ODD")    


#WAP TO FIND THE GREATEST OF 4 NUMBERS ENTERED BY THE USER

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# num3 = int(input("Enter third number: "))
# num4 = int(input("Enter fourth number: "))

# if(num1>num2 and num1>num3 and num1>num4):
#     print("The First number is greatest:", num1)
# elif( num2>num3 and num2>num4):
#     print("The Second number is greatest:", num2)
# elif(num3>num4):
#     print("The Third number is greatest:", num3)
# else:
#     print("The Fourth number is greatest:", num4)


# #WAP TO CHECK IF A NUMBER IS MULTIPLE OF 7 OR NOT

# num1 = int(input("ENTER A NUMBER: "))

# if(num1%7==0):
#     print("THE NUMBER IS MULTIPLE OF 7.. ")
# else:
#     print("THE NUMBER IS NOT A MULTIPLE OF 7..")    
## LIST'S AND TUPLES

# marks1 = 98
# marks2 = 88
# marks3 = 65
# marks4 = 46
# print(marks1, marks2, marks3, marks4)

# mark = [98, 88, 65, 46]
# print(mark[0])

### LIST'S ARE "MUTABLE" - meaning we can change the values of a list after it has been created.
# listA = [1, "apple", 3.14, True]
# print(listA[0])

# print(listA[0 : 2]) # prints elements from index 0 to 1

# listA[0] = 5        # changes the value at index 0 to 5
# print(listA[0])


## LIST FUNCTIONS / METHODS
# listB = [1, 3, 2]
# listB.append(4) # adds 4 to the "END" of the list
# listB.sort() # sorts the list in ascending order
# listB.sort(reverse=True) # sorts the list in descending order
# listB.reverse() # reverses the order of the list
# listB.insert(1, 5) # inserts 5 at index 1
# listB.remove(3) # removes the first occurrence of 3 from the list
# listB.pop(0) # removes the element at index 0
# print(listB)

# SORTING WORKS WITH INT., FLOAT, AND STRINGS TOO (IT SORTS STRINGS BASED ON ALPHABETICAL ORDER)



## TUPLE'S

#TUPLES ARE "IMMUTABLE" - meaning we cannot change the values of a tuple after it has been created.

# tup = (1, 3, 2, 5)
# print(tup)
# print(tup[2]) 
# print(tup[0:2]) # prints elements from index 0 to 1

# tup[0] = 5 # This will give an error because tuples are immutable

# TUPLE FUNCTIONS / METHODS
# tupA = (1, 3, 2, 5)
# print(tupA.index(5)) # returns the "INDEX" of first occurrence of 5
# print(tupA.count(3)) # returns the "COUNT" of occurrences of 3 in the tuple

#EXCERCISE
# WAP TO ASK USER TO ENTER NAMES OF THEIR 3 FAV MOVIES AND STORE THEM IN A LIST. THEN PRINT THE LIST.

# a = str(input("Enter name of your first fav movie: "))
# b = str(input("Enter name of your second fav movie : "))
# c = str(input("Enter name of your third fav movie: "))

# list = [a,b,c]
# print(list)

#              # OR

# movies = []
# movie1 = str(input('ENTER 1ST MOVIE: '))
# movie2 = str(input('ENTER 2nd MOVIE: '))
# movie3 = str(input('ENTER 3rd MOVIE: '))   

# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)

# print(movies)

#                #OR

# movies = []
# movies.append(input("ENTER 1ST MOVIE: "))
# movies.append(input("ENTER 2ND MOVIE: "))
# movies.append(input("ENTER 3RD MOVIE: "))

# print(movies)




#WAP TO CHECK IF A LIST CONTAINS A PALINDROME OF ELEMENTS 

# list = [ 1, 2, 2, 1]
# list2 = list.copy()
# list2.reverse()
# if(list == list2):
#     print("LIST IS A PALINDROME")
# else:
#     print("LIST IS NOT A PALINDROME")    


#        #OR

# list = [1, 2, 2, 1]
# list2 = list[::-1]

# if list == list2:
#     print("THE LIST IS A PALINDROME")
# else:
#     print("THE LIST IS NOT A PALINDROME") 




#WAP TO COUNT THE NUMBERS OF STUDENTS WITH THE "A" GRADE IN THE FOLLOWING TUPLE

# tup =("C","D","A","A","B","B","A")  
# print(tup.count("A"))


# WAP TO STORE IN A LIST AND SORT IN ACSENDING ORDER

# listA =["C","D","A","A","B","B","A"]  
# listA.sort()
# print(listA)

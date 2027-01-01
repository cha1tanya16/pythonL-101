## DICTIONARY AND SET

# info = {
#     "key" : "value",
#     "name" : "Chaitanya",
#     "marks" : 67.07,
#     "Subjects" : ["Maths", "Python", "Physics"],
#     "pass" : True,
#     15 : "yes"
# }
# info["name"] = "Barrey"          #changes name value (Overwrite)
# info["surname"] = "Allen"        #adds new key and value to Dictionary

# print(info)
# print(info["Subjects"])


# null_dict = {}
# print(null_dict)

# Dictionary's are MUTABLE and UNORDERED..
# KEYS can't be REPEATED in a dictionary


# Nested Dictionary's

students = {
    "name" : "paul",
    "subjects" : {
        "physics" : 88,
        "chemistry" : 92,
        "maths" : 93
     
    }
}

# print(students["subjects"]["physics"])   #prints specific key-value from the nested dict.


# DICTIONARY METHODS

# print(list(students.keys()))    # typecasting into list and printing the keys of the dictionary.
# print(students.values())        # prints values of
# print(students.items())           # prints key-value pairs (tuple)
# print(students.get("name"))        # prints value of the key "name"
# (students.update({"city" : "NYC"}))   # adds new key-value pair to the dictionary

# """"""
# print(students["name2"])          # will give error
# print(students.get("name2"))      # will print None (no error)


# pairs = list(students.items())
# print(pairs[1])




###    SETS

# SET has collection of unordered and UNIQUE items.
# SET are MUTABLE but the elements inside them are IMMUTABLE..


# collection = {1,2,3,4,5,"one", "one", 4,"exit"}

# print(collection)
# print(type(collection))
# print(len(collection))    #prints length BUT IGNORES DUPLICATE ITEMS

# empty_set = set()         # to create an empty set


# SET METHODS..

# set1 ={1,2,4,6}

# set1.add(3)               # adds 3 to the set
# set1.add("enter")         # adding str.
# set1.add((7,8,9))         # adding tupple
# set1.add([10,11,12])      # will give error cause list are mutable and set elements are not.
# set1.remove(2)            # removes 2 from the set
# set1.clear()              # empties the set
# print(set1)

# set2 = {3, 5, 8,"HI", "NO"}
# print(set2.pop())           # prints a RANDOM element from set
# print(set2.pop())


setA = {1,2,3}
setB = {3,4,5}

print(setA.union(setB))          # prints union of setA and setB
print(setA.intersection(setB))   # prints COMMON ELEMENTS of setA and setB
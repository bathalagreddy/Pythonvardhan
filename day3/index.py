# name1 = "aravind"
# name2 = "Rajesh"
# name3 = "Akhil"

# Primitive data types: string, int, float, bool
# Non-primitive / Complex data types: List, Dictionary, Tuple

"""
List -> Ordered data structure , Mutable in nature.
1. How to read data from the list (positive indexing or negetive indexing)
2. list[index] = new_value
3. We can add an element into the list by `append` method .
3. Slicing 

variable_name = ["aravind", "rajesh" ]

Homogenious: same type 
Heterogenious: different types.
"""

# names = ["Aravind", "Rajesh", 89, True, False, None, 78.90]
#            0          1     2     3      4    5       6
#        -7         -6      -5     -4     -3     -2       -1

# range(2, 5)

# -x == len(list) - x
# print(names[-8])
# print(names[0])
# names[0] = "Aravind Samudrala"
# print(names[0])

# nums = []
# nums.append(23) # [23]
# nums.append(28) # [23, 28, ....]
# slicedNames = []
# for i in range(2, 5):
#     # i = 2, [89]
#     # i = 3, [89, True]
#     # i = 4, [89, True, False]
#     slicedNames.append(names[i])
# print(slicedNames)  # [89, True, False]
# slicedNames = []
# i = 2
# while i < 5:
#     slicedNames.append(names[i])
#     i += 1 # i = i + 1, i *= 2 => i = i * 2
# print(slicedNames)

# list[start:end:step]
# list = [ 3, 1, 5, 9, 10 ], list[1:4:1]
# nums = [ 3, 1, 5, 9, 10 ] # 10, 9, 5
# i = 4 => 3 => 2 => 1
# print(nums[4:1:-1])
# i = -2 => -3 => -4 = [9, 5]
# print(nums[-2: -4: -1])
# i = -1 => -3 => -5 => -7 => -9 => -11
# print(nums[-1: -10: -2])
# print(nums[::-1]) # nums[0:5:1]
"""
    If the step is positive then the start and end default values are 0 and len(nums) respectively.
    If the step is negetive index then the default value be start = -1 end = -(len + 1) 
"""
# i = -1=>-2=>-3=>-4=> -5 ...-6 => -10
# print(nums[-1: -10: -1])

# nums = [4, 10, 17]
# nums.append(39) 
# delete last element: nums.pop()
# nums.pop()
# print(nums)
# remove(value)  => removes the first occurance of the element.
# nums.remove(10) # [4, 19]
# print(nums)
# nums.pop(0)
# print(nums)

# [4, 10, 17] => [4, 10, 33, 17]
# insert(index, value)
# nums.insert(2, 33)
# print(nums)

# nums = [4, 10, 17, [3, 7, 8]] # nums[3][1]
# nums.pop() # [4, 10]
# nums.pop(0) # [10]
# print(nums)
# nums.insert(0, 10)

# for i in range(0, 2): # i = 0, 1
#     nums.pop()
# print(nums)
# print(len(nums))
# print(nums[3][1])


### Tuples => Ordered just like lists only difference is tuples are immutable.
# append, pop, insert, update => we can't do these operation here.
# names = ("aravind" , 23, 39, "rajesh")
# print(names[1])
# print(names[-1:-3:-1]) # -1 -> -2 -> -3

# can you find the number of occurences of `x` in a list.
# nums = [3, 2, 3, 8, 3] # 3 => 3
# count = 0 # 0 + 1 + 1 + 1 = 3
# for i in range(len(nums)): # range(5)
#     if nums[i] == 3:
#         count = count + 1
# print(count)

# can you find the frequency of all the numbers in the list ?
# Dictionary: { key1: valu1, key2: value2, key3: value3 ...}

# keys can be integer, float, boolean, string
# value can be any data type (list, tuple, string, None, float etc...)
# Keys in dictionary has to be unique.
# reading, updating, create, iterating over the data structure.
user = {
    "name": "aravind", 
    "email": "aravind@gmail.com", 
    "phoneNumber": "2930203202",
    "location": {
        "state": "Telangana",
        "pincode": 393022,
    },
    "friends": ["abcd", "xyz"]
}
# # print(user["location"]["pincode"])
# user["location"]["pincode"] = 1234
# print(user)

# Reading , updating , create ?
# print(user.get("age")) # None
# user.setdefault("age", 24) # age -> 24
# print(user.get("age")) # 24

dictKeys = list( user.keys() ) # ['name', 'email', 'phoneNumber', 'location', 'friends']

for i in range(len(dictKeys)): 
    # i = 0, 1, 2, 3, 4
    print(user[dictKeys[i]]) # i = 0, dictKeys[0] = 'name', user['name']

#List -> Tuple
my_list = [1,2,3,4,5]
print(my_list)
my_tuple = tuple(my_list)
print(my_tuple)

#List => Set
my_set = set(my_list)
print(my_set)

#List -> Dictionary
pairs = [('a',1),('b',2),('c',3)]
my_dict = dict(pairs)
print(my_dict)
#Two seperate list -> Dictionary
keys = ['a','b','c','d']
values = [1,3,4,5]
mydict = dict(zip(keys,values))
print(mydict)

#List -> String
words = ['hello','python']
sentence = ' '.join(words)
print(sentence)

#list -> Array
import numpy as np
my_array = np.array(my_list)
print(my_array)

#list -> Comprehensions to Transform Data
square = [x**2 for x in my_list]
print(square)


#Size to list
fruits = ['apple','banana','cherry','orange','mango']
size = len(fruits)
print(size)
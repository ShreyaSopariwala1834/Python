#Concatenate List
#Using + operate
list1 = [1,2,3]
list2 = [5,6,7]
combind = list1 + list2
print(combind)

#Using extend() method
list1.extend(list2)
print(list1)

#Using List Unpacking
a = ['a','b','c']
b= ['e','f','g']
c= [*a , *b]
print(c)



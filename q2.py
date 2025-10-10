#Select List by index
my_list = [1,2,3,4,5,6]
print(my_list[0])
print(my_list[5])

#Select List using for loop
fruits = ["apple","banana","cherry","orange"]
for fruit in fruits:
    print(fruit)
    
#select list using list.index()
index = fruits.index('banana')
element = fruits[index]
print(element)

#select list using slicing
subset = my_list[1:3]
print(subset)
print(my_list[2:5])


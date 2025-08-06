#Creates a list called my_list
my_list = []

#Appends these values to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#Inserts 15 at the second position
my_list.insert(1, 15)

#Creates different_list
different_list = [50, 60, 70]

#Extends my_list by adding different_list to it
my_list.extend(different_list)

#Removes the last element of my_list
my_list.pop()

#Sorts my_list in ascending order
my_list.sort()

#Finds the index of the value 30
index_30 = my_list.index(30)

#Prints the index of 30
print("index of 30 is:", index_30)

#Prints my_list
print(my_list)

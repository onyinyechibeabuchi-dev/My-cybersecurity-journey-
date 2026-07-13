# Iterable objects----> are objects that holds multiple values either using keys or indexes.

#types of iterable objects: a. TUBPLE ---> ()
#b. LIST ---> []
#C. DICTIONARY---> {}

#TUPLE
#Tuples are created using the normal brackets
# they cannot be change after creation
#the tuple is accessed using an index

my_first_object = ('Caleb', 20.34, 20, True, False, 45, 22.1, 'Fire')
type(my_first_object)



# forward index 
print(my_first_object[0])
print(my_first_object[1])
print(my_first_object[2])


# Backward index
print(my_first_object[-1])
print(my_first_object[-2])
print(my_first_object[-3])
print(my_first_object[-4])
print(my_first_object[-5])


# Forward range index
print(my_first_object[0:3]) #  [start:stop]
print(my_first_object[1:3]) #  [start:stop]
my_second_object = (1, 2, 3, 4, 5, 6)
print(my_second_object[0:3])  # [start:stop]
print(my_second_object[2:3])  # [start:stop]
print(my_second_object[3:3])  # [start:stop]
print(my_second_object[::1]) # [start:stop:step]
print(my_second_object[1:5:2]) # [start:stop:step]
print(my_second_object[0:]) # [start:stop:step]
# Backward range index
my_class_work = (1, 2, 3, 4, 5, 6)
print(my_class_work[::-1]) #[start: stop: step]
print(my_class_work[:-5:-1]) #[start: stop: step]
# start--> not given defaults to the beginning
# stop ---> conerts the positive index(1) value 2 [boundary marker, never comes out as a result]
# step----> takes one backward step
# LIST
# Lists are created using square brackets
# they can be changed after creation
# they are called using indexes

print('Caleb' in my_first_object)
print('Caleb' not in my_first_object)

#LIST
Countries = ["Nigeria", "Argentina", "uganda", "Togo", "Chad", "Niger", "Japan"]
type(Countries)

#forward range index
print(Countries[2])

# Backward index
print(Countries[-6])

# Forward range index
print(Countries[::2])

# backward range index
print(Countries[::-3])
# Adding a value to a list
Countries.append("Mexico")
print(Countries)
# Adding a list to a list
Countries.extend(["Morocco", "india", "China", "Spain"])

# Create a list of 5 students. print the first student, the last student and the total number of students
# 1. Create a list of student
# 2. print the first name in the list
# 3. print the last name in the list
# 4. print how many names are in the list

#firstname: steudent1
students = ["Onyinye", "Ore", "Ofere", "Praise", "Juliet"]
print(f"firstname: {students[0]}")
print(f"lastname: {students[-1]}")
print(f"total students: {str(len(students))}")

print(len(students))
print(len(Countries))


#END OF  My DAY 3 


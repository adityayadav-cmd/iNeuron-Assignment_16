# Write a python script to store multiple items in a single variable ( Items are “Java”,“Python”,  “SQL”,  “C” ) using tuple.
'''a = ()
b = input("Enter Here...")
print(a.append(b))'''

# Write a python program to store only one item using tuple.
# Storing a single integer in a tuple
'''s= (10,)
print(f"Tuple with a single integer: {s}")
print(f"Type of single_item_tuple_int: {type(s)}")'''

# Write a python program to reverse the tuple.
'''my_tuple = (1, 2, 3, 4, 5)
reversed_tuple = my_tuple[::-1]
print(f"Original tuple: {my_tuple}")
print(f"Reversed tuple: {reversed_tuple}")'''

#  Write a python program to Swap two tuples in Python.
# Define two tuples
'''tuple1 = (1, 2, 3)
tuple2 = ('a', 'b', 'c')

print("Before swapping:")
print(f"Tuple 1: {tuple1}")
print(f"Tuple 2: {tuple2}")

# Swap the tuples using tuple unpacking
tuple1, tuple2 = tuple2, tuple1

print("\nAfter swapping:")
print(f"Tuple 1: {tuple1}")
print(f"Tuple 2: {tuple2}")'''

#  Write a python program to check if all items in the tuple are the same.
'''def are_all_items_same(input_tuple):
"""Args:
    input_tuple: The tuple to be checked.

  Returns:
    True if all items in the tuple are the same, False otherwise.
    Returns True for an empty tuple.
  """
  if not input_tuple:  # Handle empty tuple case
    return True
  
  first_item = input_tuple[0]
  for item in input_tuple:
    if item != first_item:
      return False
  return True

# Test cases
tuple1 = (1, 1, 1, 1)
tuple2 = ('a', 'a', 'a')
tuple3 = (1, 2, 1)
tuple4 = ()
tuple5 = (7,)

print(f"Tuple {tuple1}: All items same? {are_all_items_same(tuple1)}")
print(f"Tuple {tuple2}: All items same? {are_all_items_same(tuple2)}")
print(f"Tuple {tuple3}: All items same? {are_all_items_same(tuple3)}")
print(f"Tuple {tuple4}: All items same? {are_all_items_same(tuple4)}")
print(f"Tuple {tuple5}: All items same? {are_all_items_same(tuple5)}")'''

#  Write a python program to divide the tuple into four variables.tuple1=(100, 200, 300, 400)
'''tuple1 = (100, 200, 300, 400)

# Unpack the tuple into four variables
var1, var2, var3, var4 = tuple1

# Print the values of the new variables
print(f"Variable 1: {var1}")
print(f"Variable 2: {var2}")
print(f"Variable 3: {var3}")
print(f"Variable 4: {var4}")'''

#  Write a python program to copy elements 4 and 5 from the following tuple  into a new tuple. tuple1=(1,2,3,4,5,6)
'''tuple1 = (1, 2, 3, 4, 5, 6)
new_tuple = tuple1[3:5]
print(new_tuple)'''

#  Write a python program to Sort a tuple of tuples by the second item.tuple1 = (('a', 21),('b', 37),('c', 11), ('d',29))
'''tuple1 = (('a', 21), ('b', 37), ('c', 11), ('d', 29))
list_of_tuples = list(tuple1)
s = sorted(list_of_tuples, key=lambda x: x[1])
sorted_tuple = tuple(s)
print("Original tuple:", tuple1)
print("Sorted tuple by second item:", sorted_tuple)'''

#  Write a python program to print the value 20 from given nested tuple tuple1 = ("Python", [10, 20, 30], (2, 4, 16))

'''tuple1 = ("Python", [10, 20, 30], (2, 4, 16))
value_20 = tuple1[1][1]
print(value_20)'''

# Write a python program to change the first item (22) of a list within the following tuple to 222. tuple1 = (11, [22, 33], 44, 55)

'''tuple1 = (11, [22, 33], 44, 55)
tuple1[1][0] = 222
print(tuple1)'''

# COMPLETED ASSIGNMENT_16
# Step 1: Create an empty list
my_list = []   # right now, it has nothing inside

# Step 2: Add (append) the numbers 10, 20, 30, 40 one by one
my_list.append(10)   # list is now [10]
my_list.append(20)   # list is now [10, 20]
my_list.append(30)   # list is now [10, 20, 30]
my_list.append(40)   # list is now [10, 20, 30, 40]

# Step 3: Insert number 15 at the second position (position 1 because counting starts from 0)
my_list.insert(1, 15)  # list becomes [10, 15, 20, 30, 40]

# Step 4: Add another list [50, 60, 70] to the end
my_list.extend([50, 60, 70])  # list becomes [10, 15, 20, 30, 40, 50, 60, 70]

# Step 5: Remove the last item from the list
my_list.pop()  # removes 70, list becomes [10, 15, 20, 30, 40, 50, 60]

# Step 6: Arrange (sort) the list in ascending order (smallest to biggest)
my_list.sort()  # list becomes [10, 15, 20, 30, 40, 50, 60]

# Step 7: Find the position (index) of number 30 in the list
index_of_30 = my_list.index(30)

# Step 8: Show the results
print("Final list:", my_list)       # shows the full list
print("Index of 30:", index_of_30)  # shows the position of 30
Final list: [10, 15, 20, 30, 40, 50, 60]
Index of 30: 3

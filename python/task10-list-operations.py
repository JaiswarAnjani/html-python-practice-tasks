# Task 10: List of 10 elements, 3 of them strings. Perform any 5 list operations.
items = [10, 20, "Apple", 40, "Banana", 60, 70, "Mango", 90, 100]
print("Original list:", items)

# Operation 1: append() - add an element at the end
items.append(110)
print("1. After append(110):", items)

# Operation 2: insert() - add an element at index 2
items.insert(2, 30)
print("2. After insert(2, 30):", items)

# Operation 3: remove() - remove the first occurrence of a value
items.remove("Banana")
print("3. After remove('Banana'):", items)

# Operation 4: pop() - remove and return the last element
removed = items.pop()
print("4. After pop(), removed element:", removed)
print("   List now:", items)

# Operation 5: reverse() - reverse the order of the list
items.reverse()
print("5. After reverse():", items)

#Demonstrate why 1000 is 1000 might return False but 5 is 5 returns True (due to Python's optimization for small, frequently used integers).
a = 1000
b = 1000
print("1000 is 1000:", a is b)  # Output: False
c = 5
d = 5
print("5 is 5:", c is d)        # Output: True

#Demonstrate list mutability and reference behavior
my_list = [10, 20, 30]
another_list = my_list
another_list.append(40)
print("\nAfter modifying another_list:")
print("my_list:", my_list)          # Output: my_list: [10, 20, 30, 40]
print("another_list:", another_list)  # Output: another_list: [10, 20, 30, 40]
#Using copy to create an independent list
my_list = [10, 20, 30]
independent_list = my_list.copy()
independent_list.append(50)
print("\nAfter modifying independent_list:")
print("my_list:", my_list)                # Output: my_list: [10, 20, 30]
print("independent_list:", independent_list)  # Output: independent_list: [10, 20, 30, 50]
#Demonstrate string immutability and reference behavior
str1 = "hello"

str2 = str1
str2 += " world"
print("\nAfter modifying str2:")
print("str1:", str1)  # Output: str1: hello
print("str2:", str2)  # Output: str2: hello world

#Using slicing to create an independent string


str1 = "hello"
independent_str = str1[:]
independent_str += " world"
print("\nAfter modifying independent_str:")
print("str1:", str1)                # Output: str1: hello
print("independent_str:", independent_str)  # Output: independent_str: hello world

#Demonstrate dictionary mutability and reference behavior
my_dict = {'a': 1, 'b': 2}
another_dict = my_dict
another_dict['c'] = 3
print("\nAfter modifying another_dict:")
print("my_dict:", my_dict)          # Output: my_dict: {'a': 1, 'b': 2, 'c': 3}
print("another_dict:", another_dict)  # Output: another_dict: {'a': 1, 'b': 2, 'c': 3}
#Using copy to create an independent dictionary
my_dict = {'a': 1, 'b': 2}
independent_dict = my_dict.copy()
independent_dict['c'] = 3
print("\nAfter modifying independent_dict:")
print("my_dict:", my_dict)                # Output: my_dict: {'a': 1, 'b': 2}
print("independent_dict:", independent_dict)  # Output: independent_dict: {'a': 1, 'b': 2, 'c': 3}
#Demonstrate integer immutability and reference behavior
x = 10

y = x
y += 5
print("\nAfter modifying y:")
print("x:", x)  # Output: x: 10
print("y:", y)  # Output: y: 15
#Using simple assignment to create an independent integer
x = 10  
independent_x = x
independent_x += 5
print("\nAfter modifying independent_x:")
print("x:", x)                # Output: x: 10
print("independent_x:", independent_x)  # Output: independent_x: 15
#Demonstrate tuple immutability and reference behavior
my_tuple = (1, 2, 3)
another_tuple = my_tuple

# Tuples are immutable, so we cannot modify another_tuple directly
# Instead, we create a new tuple            
another_tuple += (4,)   
print("\nAfter modifying another_tuple:")   
print("my_tuple:", my_tuple)          # Output: my_tuple: (1, 2, 3) 
print("another_tuple:", another_tuple)  # Output: another_tuple: (1, 2, 3, 4)
#Using slicing to create an independent tuple
my_tuple = (1, 2, 3)
independent_tuple = my_tuple[:]
independent_tuple += (4,)
print("\nAfter modifying independent_tuple:")
print("my_tuple:", my_tuple)                # Output: my_tuple: (1, 2, 3)
print("independent_tuple:", independent_tuple)  # Output: independent_tuple: (1, 2, 3, 4)    
#Demonstrate set mutability and reference behavior  
my_set = {1, 2, 3}
another_set = my_set
another_set.add(4)
print("\nAfter modifying another_set:") 
print("my_set:", my_set)          # Output: my_set: {1, 2, 3, 4}
print("another_set:", another_set)  # Output: another_set: {1, 2, 3, 4}

#Using copy to create an independent set
my_set = {1, 2, 3}
independent_set = my_set.copy()
independent_set.add(4)
print("\nAfter modifying independent_set:")
print("my_set:", my_set)                # Output: my_set: {1, 2, 3}
print("independent_set:", independent_set)  # Output: independent_set: {1, 2, 3, 4}

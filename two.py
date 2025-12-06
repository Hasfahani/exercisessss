def append_item(my_list, item):
    """
    Appends an item to the given list without returning anything.
    This modifies the list in-place.
    """
    my_list.append(item)
    # No return statement - function returns None by default


# Create a global list
global_list = [1, 2, 3]

print("Before function call:", global_list)

# Call the function with the global list
append_item(global_list, 4)

print("After function call:", global_list)

"""
EXPLANATION: Why the global list was permanently modified
==========================================================

In Python, lists are MUTABLE objects and are passed by REFERENCE (more precisely, 
by "object reference").

When we pass `global_list` to the function:
1. The parameter `my_list` receives a REFERENCE to the same list object in memory
2. `my_list` and `global_list` both point to the SAME list object
3. When we call `my_list.append(item)`, we modify the actual list object in memory
4. Since `global_list` points to that same object, it reflects the changes

This is different from immutable objects (like integers or strings), where 
reassignment creates new objects. With lists, methods like append(), extend(), 
remove(), etc. modify the existing object in-place.

Key Point: We're not creating a copy of the list - we're working with the 
original list object itself through a different reference name.
"""

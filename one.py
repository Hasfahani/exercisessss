#Initialize a list a = [1, 2] and set b = a. Modify b[0] = 99. Print both a and b to show the reference effect (both changed). Then, start over, use a = b.copy(), modify b, and show that a is now independent.
#!/usr/bin/env python3
a = [1, 2]
b = a
b[0] = 99

print("After modifying b:")
print("a:", a)  # Output: a: [99, 2]
print("b:", b)  # Output: b: [99, 2]


# Start over
a = [1, 2]              
b = a.copy()        
b[0] = 99   
print("\nAfter copying and modifying b:")       
print("a:", a)  # Output: a: [1, 2]
print("b:", b)  # Output: b: [99, 2]            



                                        


# ============== NUMERIC TYPES ==============

# 1. int - Whole numbers
print("=" * 50)
print("INT Examples:")
example_int_1 = 150000000
example_int_2 = -42
print(f"Example 1: {example_int_1}")
print(f"Example 2: {example_int_2}")

# 2. float - Decimal numbers
print("\n" + "=" * 50)
print("FLOAT Examples:")
example_float_1 = 3.14159265
example_float_2 = -98.76
print(f"Example 1: {example_float_1}")
print(f"Example 2: {example_float_2}")

# 3. complex - Complex numbers
print("\n" + "=" * 50)
print("COMPLEX Examples:")
example_complex_1 = 4 + 3j
example_complex_2 = 5 - 2j
print(f"Example 1: {example_complex_1}")
print(f"Example 2: {example_complex_2}")

# ============== BOOLEAN TYPE ==============

# 4. bool - Truth values
print("\n" + "=" * 50)
print("BOOL Examples:")
example_bool_1 = True
example_bool_2 = False
print(f"Example 1: {example_bool_1}")
print(f"Example 2: {example_bool_2}")

# ============== SEQUENCE TYPES ==============

# 5. str - String
print("\n" + "=" * 50)
print("STR Examples:")
example_str_1 = "Hello World!"
example_str_2 = "Python is awesome"
print(f"Example 1: {example_str_1}")
print(f"Example 2: {example_str_2}")

# 6. list - Mutable sequence
print("\n" + "=" * 50)
print("LIST Examples:")
example_list_1 = ['milk', 2, 'eggs']
example_list_2 = [1, 'apple', 3.14, True]
print(f"Example 1: {example_list_1}")
print(f"Example 2: {example_list_2}")

# 7. tuple - Immutable sequence
print("\n" + "=" * 50)
print("TUPLE Examples:")
example_tuple_1 = (10.0, 20.5)
example_tuple_2 = ('name', 'age', 25)
print(f"Example 1: {example_tuple_1}")
print(f"Example 2: {example_tuple_2}")

# 8. range - Immutable sequence of numbers
print("\n" + "=" * 50)
print("RANGE Examples:")
example_range_1 = range(5)
example_range_2 = range(10, 15)
print(f"Example 1: {list(example_range_1)}")
print(f"Example 2: {list(example_range_2)}")

# 9. bytes - Immutable bytes
print("\n" + "=" * 50)
print("BYTES Examples:")
example_bytes_1 = b'\x48\x65\x6c\x6c\x6f'  # "Hello"
example_bytes_2 = b'Data'
print(f"Example 1: {example_bytes_1}")
print(f"Example 2: {example_bytes_2}")

# 10. bytearray - Mutable bytes
print("\n" + "=" * 50)
print("BYTEARRAY Examples:")
example_bytearray_1 = bytearray(b'abc')
example_bytearray_2 = bytearray([65, 66, 67])  # ABC
print(f"Example 1: {example_bytearray_1}")
print(f"Example 2: {example_bytearray_2}")

# ============== SET TYPES ==============

# 11. set - Mutable unordered collection
print("\n" + "=" * 50)
print("SET Examples:")
example_set_1 = {'red', 'green', 'blue'}
example_set_2 = {1, 2, 3, 4, 5}
print(f"Example 1: {example_set_1}")
print(f"Example 2: {example_set_2}")

# 12. frozenset - Immutable set
print("\n" + "=" * 50)
print("FROZENSET Examples:")
example_frozenset_1 = frozenset([1, 2, 3])
example_frozenset_2 = frozenset(['a', 'b', 'c'])
print(f"Example 1: {example_frozenset_1}")
print(f"Example 2: {example_frozenset_2}")

# ============== MAPPING TYPE ==============

# 13. dict - Dictionary
print("\n" + "=" * 50)
print("DICT Examples:")
example_dict_1 = {'id': 101, 'name': 'Alex', 'grade': 'A'}
example_dict_2 = {'country': 'USA', 'population': 331000000, 'capital': 'Washington D.C.'}
print(f"Example 1: {example_dict_1}")
print(f"Example 2: {example_dict_2}")

# ============== FUNCTIONAL, INTERNAL, AND SPECIAL TYPES ==============

# 14. NoneType - Absence of value
print("\n" + "=" * 50)
print("NONETYPE Examples:")
example_nonetype_1 = None
example_nonetype_2 = None
print(f"Example 1: {example_nonetype_1}")
print(f"Example 2: {example_nonetype_2}")

# 15. function - Callable function
print("\n" + "=" * 50)
print("FUNCTION Examples:")
def greet():
    return 'Hi'

def add(a, b):
    return a + b

example_function_1 = greet
example_function_2 = add
print(f"Example 1: {example_function_1()} (from greet function)")
print(f"Example 2: {example_function_2(5, 3)} (from add function)")

# 16. method - Bound function
print("\n" + "=" * 50)
print("METHOD Examples:")
class Dog:
    def bark(self):
        return "Woof!"

class Cat:
    def meow(self):
        return "Meow!"

my_dog = Dog()
my_cat = Cat()
print(f"Example 1: {my_dog.bark()}")
print(f"Example 2: {my_cat.meow()}")

# 17. class - Blueprint for objects
print("\n" + "=" * 50)
print("CLASS Examples:")
class Car:
    pass

class House:
    pass

example_class_1 = Car()
example_class_2 = House()
print(f"Example 1: Instance of {type(example_class_1).__name__}")
print(f"Example 2: Instance of {type(example_class_2).__name__}")

# 18. module - Container of code
print("\n" + "=" * 50)
print("MODULE Examples:")
import math
import os

print(f"Example 1: math module - pi value: {math.pi}")
print(f"Example 2: os module - current directory: {os.getcwd()}")

# 19. type - Metaclass
print("\n" + "=" * 50)
print("TYPE Examples:")
example_type_1 = type(10)
example_type_2 = type("hello")
print(f"Example 1: {example_type_1}")
print(f"Example 2: {example_type_2}")

# 20. memoryview - Memory buffer view
print("\n" + "=" * 50)
print("MEMORYVIEW Examples:")
data1 = bytearray(10)
view1 = memoryview(data1)
data2 = bytearray(b'Hello')
view2 = memoryview(data2)
print(f"Example 1: memoryview of bytearray(10)")
print(f"Example 2: memoryview of bytearray(b'Hello')")

# 21. generator - Lazy iterator
print("\n" + "=" * 50)
print("GENERATOR Examples:")
gen1 = (x * 2 for x in range(3))
gen2 = (x**2 for x in range(1, 4))
print(f"Example 1: {list(gen1)} (doubled values)")
print(f"Example 2: {list(gen2)} (squared values)")

# 22. ellipsis - Slicing constant
print("\n" + "=" * 50)
print("ELLIPSIS Examples:")
example_ellipsis_1 = ...
example_ellipsis_2 = Ellipsis
print(f"Example 1: {example_ellipsis_1}")
print(f"Example 2: {example_ellipsis_2}")

# 23. NotImplementedType - Not implemented marker
print("\n" + "=" * 50)
print("NOTIMPLEMENTEDTYPE Examples:")
example_notimpl_1 = NotImplemented
example_notimpl_2 = NotImplemented
print(f"Example 1: {example_notimpl_1}")
print(f"Example 2: {example_notimpl_2}")

print("\n" + "=" * 50)
print("✅ All data type examples completed!")

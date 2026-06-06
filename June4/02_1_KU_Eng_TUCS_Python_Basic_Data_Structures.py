# Databricks notebook source
# MAGIC %md
# MAGIC # Brief Introduction to Python
# MAGIC *   originally created by Asst. Prof. Chaiporn Jaikaeo, Ph.D. @ Dept. of Computer Engineering, Kasetsart University
# MAGIC *   modified (with the owner's permission) by Asst. Prof. Wanida Putthividhya, Ph.D. @ Dept. of Computer Science, Thammasat University
# MAGIC
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC Topics included :
# MAGIC * Some basic data structures
# MAGIC     - List
# MAGIC     - Tuple
# MAGIC     - Dictionary  
# MAGIC * List/Tuple Unpacking
# MAGIC * Truthiness
# MAGIC * Control flows
# MAGIC * List Comprehension
# MAGIC * Functions
# MAGIC

# COMMAND ----------

result = []
for i in range(1,6):
    result.append(i*2)
print(result)

# COMMAND ----------

# MAGIC %md
# MAGIC Python is a dynamically typed language.  Each variable can be assigned a value (or a reference) to without any declaration.  For examples:

# COMMAND ----------

a = 8
b = 'Hello'
c = a*9.0/5.0 + 35
print(a)
print(b)
print(c*3)

# COMMAND ----------

# MAGIC %md
# MAGIC Variables can be reassigned to different values.  Their types are then changed accordingly.

# COMMAND ----------

type(c)

# COMMAND ----------

a = 'String'
print(a)
print(type(a))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Some Built-in Data Structures
# MAGIC
# MAGIC
# MAGIC *   List
# MAGIC *   Tuple
# MAGIC *   Dictionary
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ### List
# MAGIC A list in Python is an ordered collection of items. A list can concontain elements of various data types, for example, numeric, character, logical value, string, etc.. An item is a list can be accessed via its corresponding index, which starts at zero. Python's lists allow negative indexing as well.

# COMMAND ----------

mylist = [1, 2, 5.3,'Text']
print(mylist)
print("mylist is of length ", len(mylist))
print('Element 0:',mylist[0])
print('Element 3:',mylist[3])
mylist[3] = "Hello"
print('Element 3 is now:',mylist[3])
print(mylist)

# COMMAND ----------

#mylist[-1]                                    #'Pythonic' for last element
#mylist[-2]                                   #'Pythonic' for next-to-last element
mylist[-len(mylist)]                         #'Pythonic' for first element
#mylist[len(mylist)-1]

# COMMAND ----------

# MAGIC %md
# MAGIC #### List: Adding Elements
# MAGIC
# MAGIC *   An element can be appended to the end of the list. => *append()*
# MAGIC *   An element can be inserted at a specific location in the list. => *insert()*
# MAGIC *   A list of elements can be concatenate at the end of the list. => *extend()*
# MAGIC
# MAGIC Notice the results of the instructions displayed below.

# COMMAND ----------

mylist = [1, 2, 5.3, 'Hello']
mylist.append("Thammasat")                     #adding a new element to the end of the list
#mylist.append(["Thammasat", "University"])    #adding a new element to the end of the list
print("After append, list is now: ", mylist, " which is of length ", len(mylist))
#mylist.insert(2, 'Sawasdee')                  #inserting a new element at index #2
#print("After insert at #2, list is now: ", mylist, " which is of length ", len(mylist))
#mylist.extend([4, 5.5, 6])                    #concatenate 3 numeric values at the end of the list
#mylist = mylist + [4, 5.5, 6]                 #concatenate 3 numeric values at the end of the list (alternative way)
#print("After extend, list is now:", mylist, " which is of length ", len(mylist))

# COMMAND ----------

# MAGIC %md
# MAGIC Test your insight about the methods *append()*, *insert()*, and *extend()*.

# COMMAND ----------

mylist = [1, 2, 3, 4]
print("An entire list is now: ", mylist)      #what is the output?
#mylist.append([9, 9])
#print(mylist)                                 #what is the output?
#mylist.insert(3, [9])
#print(mylist)                                 #what is the output?
#mylist.extend([9, 9.9, 9.99])                 #mylist = mylist + [9, 9.9, 9.99]
#print(mylist)                                 #what is the output?

# COMMAND ----------

# MAGIC %md
# MAGIC #### List: Removing Elements
# MAGIC
# MAGIC *   Elements at a specific location can be removed and returned from list.
# MAGIC *   Elements at a specific location can be simply removed from list.
# MAGIC *   A particular element can be removed from list.
# MAGIC
# MAGIC

# COMMAND ----------

mylist = [1, 2, 5.3,'Sawasdee', 'Hello', 'Thammasat']
item = mylist.pop(2)
print("removed item = ", item)
print("An entire list is now: ", mylist)      # [1, 2,'Sawasdee', 'Hello', 'Thammasat']
print()

item = mylist.pop(len(mylist)-1)              # how to pop the last elment in list
print("removed the last item = ", item)
print("An entire list is now: ", mylist)      # [1, 2,'Sawasdee', 'Hello']
print()

mylist = ["foo"] + mylist + ["foo"]
print(mylist)
mylist.remove('foo')
print(mylist)
mylist.pop(3)
print(mylist)

# COMMAND ----------

# MAGIC %md
# MAGIC #### List: Slicing
# MAGIC You can select sections of most sequence types, e.g. list, by using *slice* notation
# MAGIC
# MAGIC The basic form for *slice* notation consist of ***start:stop*** passed to the indexing operator [].
# MAGIC
# MAGIC The slice `i:j` means all elements from `i` (inclusive) to `j` (exclusive). If the *start* (`i`) of the slice is omitted, we’ll slice from the beginning of the list, and we omit the end of the slice, we’ll slice until the end of the list.

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
first_three = seq[:3]
print(first_three)
print()

three_to_last = seq[3:]
print(three_to_last)
print()

one_to_four = seq[1:5]
print(one_to_four)

# COMMAND ----------

# MAGIC %md
# MAGIC Determine the output of the following Python code.

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
#seq[-3:]
#seq[1:-1]
#seq[:]

# COMMAND ----------

# MAGIC %md
# MAGIC A slice can take the third argument that indicates *step* of *stride*. This number can be negative.

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
every_third = seq[::3]
print(every_third)
print()
five_to_three = seq[5:2:-1]
print(five_to_three)

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC Exercise: What are the results of the following lines of code?
# MAGIC

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
#seq[-1:3]    #1.
#seq[-1:-5]   #2.


# COMMAND ----------

# MAGIC %md
# MAGIC ##### Assigning to Slices.
# MAGIC
# MAGIC Please note the following:
# MAGIC * The slice seq[3:4] means the list's element at index #3
# MAGIC * Therefore, the list ["Hello", "Thammasat"] only replaces the original item at index #3.
# MAGIC
# MAGIC

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
seq[3:4] = ["Hello", "Thammasat"]
print(seq)
print(len(seq))

# COMMAND ----------

# MAGIC %md
# MAGIC Either the start and stop can be omitted
# MAGIC When not explicitly specified, they default to the start of the sequence and the end of the sequence, respectively.

# COMMAND ----------

print(seq[:5])    # [7, 2, 3, 'Hello', 'Thammasat']
print(seq[3:])    # ['Hello', 'Thammasat', 5, 6, 0, 1]

# COMMAND ----------

# MAGIC %md
# MAGIC Negative indices together with *a positive step* slice the sequence relative to the end.

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
new_seq = seq[-4:]        # seq[len()-4:]
print(new_seq)
new_seq = seq[-6: -2]     # seq[len()-6: len()-2]
print(new_seq)


# COMMAND ----------

# MAGIC %md
# MAGIC However, negative indices together with *a negative step* slice the sequence relative to the beginning.

# COMMAND ----------

seq = [7, 2, 3, 7, 5, 6, 0, 1]
new_seq = seq[-4::-1]
print(new_seq)

# COMMAND ----------

# MAGIC %md
# MAGIC A *step* can also be used after a second colon.

# COMMAND ----------

seq = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(seq[::2])
print(seq[1::2])

# COMMAND ----------

# MAGIC %md
# MAGIC A clever use is to pass *-1* as *step*.
# MAGIC
# MAGIC This has the useful effect of reversing a list or tuple:

# COMMAND ----------

seq[::-1]
#list(reversed(seq))

# COMMAND ----------

# MAGIC %md
# MAGIC ##### The `in` Operator
# MAGIC Python has an `in` operator to check for list membership:

# COMMAND ----------

1   in [1, 2, 3]
123 in [1, 2, 3]

# COMMAND ----------

# MAGIC %md
# MAGIC This check involves examining the elements of the list one at a time. Therefore, it will be very costly if your list is large. In other word, we should not use the `in` operator unless our list is pretty small.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Tuple
# MAGIC A tuple is similar to a list, except that its element cannot be changed.  In other words, tuples are *immutable*.

# COMMAND ----------

mytuple = (10,20,30,40)
print('Element 0:',mytuple[0])
print('Element 1:',mytuple[1])

# COMMAND ----------

# MAGIC %md
# MAGIC Parentheses may be omitted when defining a non-empty tuple.  However, to distinguish between a single object and a single-member tuple, an additional comma (`,`) must be added.

# COMMAND ----------

pair = 10,20                      # a tuple with 2 members
tuple_with_one_member = 100,      # a single-member tuple
single = 100                      # a single element
empty_tuple = ()
print(pair)
print(tuple_with_one_member)
print(single)
print(empty_tuple)
print(type(tuple_with_one_member))
print(type(single))

# COMMAND ----------

# MAGIC %md
# MAGIC Since tuples are immutable, attempting to modify an element will throw a `TypeError` exception.

# COMMAND ----------

mytuple = [10, 20, 30, 40]
mytuple[2] = 50

# COMMAND ----------

# MAGIC %md
# MAGIC Tuples are a convenient way to return multiple values from functions:

# COMMAND ----------

def sum_and_product(x, y):
  return x+y, x*y

s, p = sum_and_product(5, 10)     # s and p, each is an integer
print(s)
print(p)
sp   = sum_and_product(5, 10)     # sp is a tuple with 2 members
print(sp)
print(type(s))
print(type(p))
print(type(sp))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Dictionary
# MAGIC A dictionary (or a dict) is a *key*-*value* mapping container.  It is known as an *associatve memory* or *associative array* in other languages.

# COMMAND ----------

months = {'jan':31,'feb':28,'mar':31}
print(months)
print(months['feb'])
print(months['mar'])

# COMMAND ----------

name = {'Might':'Jan',
         'Acare':'Dec',
          'Noey':'Jun',
          '':'Apr',
          'Porche':'Dec'}
mount_dic = dict(name)
print(mount_dic)
print(name['Might'])
print(name['Acare'])
print(name['Noey'])

# COMMAND ----------

# MAGIC %md
# MAGIC Assigning a value to an existing key will replace the current value.  If there is no such key, a new association is automatically created.

# COMMAND ----------

months = {'jan':31, 'feb':28, 'mar':31}
print('Before update:', months)
months['jun'] = 30
months['feb'] = 29
print('After update', months)

# COMMAND ----------



# COMMAND ----------

# MAGIC %md
# MAGIC A list of all keys, values, and key-value tuples can be accessed via the methods `keys()`, `values()`, and `items()`, respectively.

# COMMAND ----------

months = {'jan':31,'feb':28,'mar':31}
print("Keys:", months.keys())
print("Values:", months.values())
print("Items:", months.items())

# COMMAND ----------

# MAGIC %md
# MAGIC __Notes:__ Original item ordering *may not be preserved*.
# MAGIC
# MAGIC __Notes:__ Starting from Python 3.7.0, Python dictionary will preserve the order items inserted into *dict*.

# COMMAND ----------

# MAGIC %md
# MAGIC ## List/Tuple Unpacking
# MAGIC Python allows multiple variables on the left side of an assignment statement when the right side is a list or a tuple.

# COMMAND ----------

stdinfo = ('Somchai','M',19)
name, gender, age = stdinfo
print('Name:', name)
print('Gender:', gender)
print('Age:', age)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Truthiness
# MAGIC
# MAGIC Booleans in Python work as in most other languages, except that they’re capitalized: *True* vs. *False*

# COMMAND ----------

1 < 2

# COMMAND ----------

# MAGIC %md
# MAGIC Python uses the value `None` to indicate a nonexistent value. It is similar to other languages’ null.
# MAGIC
# MAGIC The following are all “falsy”:
# MAGIC *   `False`
# MAGIC *   `None`
# MAGIC *   `[]`  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;    (an empty list)
# MAGIC *   `{}`  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;    (an empty dict)
# MAGIC *   `""`  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;    (an empty string)
# MAGIC *   `set()` &nbsp;  (an empty set)
# MAGIC *   0
# MAGIC *   0.0
# MAGIC
# MAGIC Pretty much anything else gets treated as *True*.

# COMMAND ----------

# MAGIC %md
# MAGIC This allows you to easily use if statements to test for empty lists, empty strings, empty dictionaries, and so on. It also sometimes causes tricky bugs if you’re not expecting this behavior:

# COMMAND ----------

s = []
if s:
  firstchar = s[0]           #1
else:
  firstchar = ""             #2
print("first char is ", firstchar)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Control Flow
# MAGIC Python supports typical control-flow statements such as `if`, `while`-loop, and `for`-loop.  Note that Python uses indentation to represent a block, not braces as used in C or Java.

# COMMAND ----------

x = 30
if x < 0:
    print('x is negative')
elif x > 0:
    print('x is positive')
else:
    print('x is zero')

# COMMAND ----------

y = 5
while y > 0:
    print('y is now', y)      #1
    y -= 1                    #2
print('Loop terminated')      #3

# COMMAND ----------

# MAGIC %md
# MAGIC Python's `for`-loops work in the same manner as *for each* in C# and Java.  They are used to access each element in iterable containers such as lists, tuples, and dictionaries.

# COMMAND ----------

values = [10, 20, 30]
for i in values:
    print(i)

# COMMAND ----------

months = {'jan':31,'feb':28,'mar':31}
print(months.items())
for name,days in months.items():
    print('The month', name, 'has', days,'days.')

# COMMAND ----------

# MAGIC %md
# MAGIC ## List Comprehension
# MAGIC
# MAGIC This is one of the most-loved Python language features. List comprehension allows you to concisely for a new collection of desired elements by filtering the elements of a collection, transforming the elements, passing the filter in one concise expression.
# MAGIC
# MAGIC
# MAGIC The basic form:
# MAGIC [*expr* for val in collection if *condition*]
# MAGIC
# MAGIC
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC <u>Example 1:</u> Find all messages of len greater than 2 in strings. Then change every character in such the message found a capital letter.  

# COMMAND ----------

# string upper (typical code)
strings = ["a", "as", "bat", 'car', 'dove', 'python']
string_upper = []
for s in strings:
  if len(s) > 2:
    string_upper.append(s.upper())
string_upper                                              # ["BAT", "CAR", "DOVE", "PYTHON"]

# COMMAND ----------

# string upper (Pythonic)
strings = ["a", "as", "bat", 'car', 'dove', 'python']
string_upper = [s.upper() for s in strings if len(s)>2]   # create a new list with desired property
print("string_upper = ", string_upper)                    # ["BAT", "CAR", "DOVE", "PYTHON"]

# COMMAND ----------

# MAGIC %md
# MAGIC <u>Example 2:</u> Enumerate all unique message lengths from strings.  

# COMMAND ----------

# unique length (typical code)
strings = ["a", "as", "bat", 'car', 'dove', 'python']
unique_len = set()
for s in strings:
  unique_len.add(len(s))
unique_len

# COMMAND ----------

# unique length (Pythonic)
strings = ["a", "as", "bat", 'car', 'dove', 'python']
unique_len = {len(s) for s in strings}                    # create a new set with desired property
print("unique length = ", unique_len)                     # {1, 2, 3, 4, 6}


# COMMAND ----------

# MAGIC %md
# MAGIC <u>Exercise 1</u>: Extract a list of fruit names containing the letter *a*

# COMMAND ----------

# typical code
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
a_fruits = []

for fruit in fruits:
  if 'a' in fruit:
    a_fruits.append(fruit)
a_fruits

# COMMAND ----------

# create your Pythonic version using list comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# COMMAND ----------

# MAGIC %md
# MAGIC ## Defining Functions
# MAGIC A function can be defined using the `def` keyword.

# COMMAND ----------

def square(x):
    return x**2

print(square(5))

# COMMAND ----------

# MAGIC %md
# MAGIC Moreover, functions are allowed to return multiple values.  These values are packed inside a tuple.

# COMMAND ----------

def square_and_cube(x):
    return x**2, x**3

a,b = square_and_cube(3)
print(a, b)

# COMMAND ----------

# MAGIC %md
# MAGIC #Ex
# MAGIC 1. 2 4 6  8 10 12
# MAGIC
# MAGIC 2. 1 3 5 7 9 11
# MAGIC
# MAGIC 3. 1 4 9 16 25 36
# MAGIC
# MAGIC 5. 0 1 1 2 3 5 8 13
# MAGIC
# MAGIC 6. 1 2 6 24 120
# MAGIC
# MAGIC 8. 1 2 4  8 16 32
# MAGIC
# MAGIC 9.5 10 15 20 25
# MAGIC
# MAGIC 10. 1 -2 3 -4 5 -6
# MAGIC
# MAGIC 11. 1 4 13 40 121
# MAGIC
# MAGIC 12. 1 3 6 10 
# MAGIC

# COMMAND ----------

def ex2(x):
    return [i for i in range(1, x+1) if i % 2 == 1]

print(ex2(11))

# COMMAND ----------

def ex3(x):
    return [i**2 for i in range(1, x+1)]

print(ex3(6))

# COMMAND ----------

def ex5(n):
    fib = [0, 1]
    [fib.append(fib[-1] + fib[-2]) for _ in range(2, n)]
    return fib[:n]

print(ex5(8))

# COMMAND ----------

def ex6(n):
    from math import factorial
    return [factorial(i) for i in range(1, n+1)]

print(ex6(5))

# COMMAND ----------

def ex8(n):
    return [2**i for i in range(n)]

print(ex8(6))

# COMMAND ----------

def ex9(n):
    return [5 * i for i in range(1, n+1)]

print(ex9(5))

# COMMAND ----------

def ex10(n):
    return [i if i % 2 == 1 else -i for i in range(1, n+1)]

print(ex10(6))

# COMMAND ----------

def ex11(n):
    seq = []
    for i in range(n):
        seq.append(3**i + i**2)
    return seq

print(ex11(5))

# COMMAND ----------

def ex12(n):
    return [sum(range(1, i+1)) for i in range(1, n+1)]

print(ex12(6))
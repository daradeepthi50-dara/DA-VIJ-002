Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
a=10
print(a)
10
b=30
print(b)
30
c=20
print(c)
20
X=100
print(x)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(x)
NameError: name 'x' is not defined. Did you mean: 'X'?
x=100
print(x)
100
>>> a=3
>>> b=4
>>> print(a+b)
7
>>> print(a,b)
3 4
>>> 8=30
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> a8=30
>>> print(a8)
30
>>> name="deepu"
>>> print(name)
deepu
>>> print("name")
name
>>> city="vij"
>>> print(city)
vij
>>> _a=20
>>> print(_a)
20
>>> _=40
>>> print(_a)
20
>>> @=10
SyntaxError: invalid syntax
>>> a,b,c=2,3,4
>>> print(a,b,c)
2 3 4
>>> a=4,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=4;b=7
>>> print(a+b)
11
>>> a,b,c=2,3,4,5,6,7,8,9
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8,9
ValueError: too many values to unpack (expected 3, got 8)

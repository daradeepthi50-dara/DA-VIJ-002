Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#arthematic
a=1
b=2
print(a+b)
3
print(a-b)
-1
print(a*b)
2
print(a//b)
0
print(a/b)
0.5
print(a**b)
1
print(a%b)
1
a=1
b=2
b+=a
b
3
b-=2
b
1
b*=3
b
3
b/=4
b
0.75
b**=2
b
0.5625
b%=2
b
0.5625
b
0.5625
a=2
b=1
a+=1
a
3
a-=2
a
1
a*=3
a
3
a**=4
a
81
a/=2
a
40.5
a//=3
a
13.0
a%=4
a
1.0
a
1.0
#comparision
a=4
b=6
a<b
True
a>b
False
b<a
False
a>b
False
a!=b
True
a<=b
True
a>=b
False
a==b
False
b>=a
True
b<=a
False
>>> #logical
>>> a=3
>>> b=4
>>> a<b and b>a
True
>>> a<=b and b>=a
True
>>> a!=b and a==b
False
>>> a<b or b>a
True
>>> a<=b or b>=a
True
>>> a!=b or a==b
True
>>> not True
False
>>> notFalse
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    notFalse
NameError: name 'notFalse' is not defined
>>> not False
True
>>> a<b not b>a
SyntaxError: invalid syntax
>>> #identify
>>> a=4
>>> type (a) is int
True
>>> type (a) is not int
False
>>> type (a) is not float
True
>>> type (a) is float
False
>>> type (a) is complex
False
>>> type (a) is not complex
True
>>> type(a) is bool
False
type (a) is not bool
True
type (a) is str
False
type (a) is not str
True
#membership
a=1,2,3,4,5,6,7,8
9 in a
False
9 not in a
True
8 in a
True
8 not in a
False
                                             '
                                             
SyntaxError: unexpected indent

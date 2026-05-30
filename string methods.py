Python 3.14.4 (v3.14.4:23116f998f6, Apr  7 2026, 09:45:22) [Clang 17.0.0 (clang-1700.6.4.2)] on darwin
Enter "help" below or click "Help" above for more information.
>>> #string methods
>>> #len
>>> a="i love you"
>>> len(a)
10
>>> b=""
>>> len(b)
0
>>> c=" "
>>> len(c)
1
>>> #count()
>>> a="twinkle twinkle little star"
>>> a.count("twinkle")
2
>>> a.count("t")
5
>>> a.count(" ")
3
>>> a.count(l)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.count(l)
NameError: name 'l' is not defined
>>> a.count("l")
4
>>> #find a string
>>> a="python"
>>> a.finf
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a.finf
AttributeError: 'str' object has no attribute 'finf'. Did you mean: 'find'?
>>> a.find("h")
3
>>> a="hello"
>>> a.find("l")
2
>>> #escape sequences
>>> #\n-new line
>>> #\t-tab space
>>> a="name\nmailid\nphno:"
>>> prinnt(a)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    prinnt(a)
NameError: name 'prinnt' is not defined. Did you mean: 'print'?
>>> a="name\nmailid\tphonenumber"
>>> prinnt(a)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    prinnt(a)
NameError: name 'prinnt' is not defined. Did you mean: 'print'?
>>> a="name\nmailid\tmobileno"
>>> print(a)
name
mailid	mobileno
>>> a="suri\nsurendarbalaji07\t6302125293"
>>> print(a)
suri
surendarbalaji07	6302125293
>>> #replace()
>>> a="lohith likes mehrin"
>>> a.replace("mehrin","alekya")
'lohith likes alekya'
>>> b="harshith loves priya"
>>> b.replace("priya","sam")
'harshith loves sam'
c="work work until you succeed"
c.replace("work","fuck")
'fuck fuck until you succeed'
#upper()
a="code"
a.upper()
'CODE'
#lower
a="SURENDAR"
a.lower()
'surendar'
a.captalize()
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a.captalize()
AttributeError: 'str' object has no attribute 'captalize'. Did you mean: 'capitalize'?
a.capitalize()
'Surendar'
a="i am a bad boy"
a.title()
'I Am A Bad Boy'
a="hello"
a.isupper()
False
a.islower()
True
b="SURI"
b.isupper()
True
b="hello world"
b.isalpha()
False
b="helloworld"
b.isalpha()
True
c=143
c.isdigit()
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    c.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
c="143"
c.isdigit()
True
a="suri123"
a.isalnum()
True
a="suri@1234"
a.isalnum()
False
c="java"
c.startswitch("j")
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    c.startswitch("j")
AttributeError: 'str' object has no attribute 'startswitch'. Did you mean: 'startswith'?
c="java"
c.isstartswitch("j")
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    c.isstartswitch("j")
AttributeError: 'str' object has no attribute 'isstartswitch'. Did you mean: 'startswith'?
#strip()
#lstrip(),rstrip()
a="          SURI          "
a.strip()
'SURI'
a.lstrip()
'SURI          '
a.rstrip()
'          SURI'
c="suri"
c.startswitch()
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    c.startswitch()
AttributeError: 'str' object has no attribute 'startswitch'. Did you mean: 'startswith'?
#split
a="my name is surendar from vijayawada"
a.split()
['my', 'name', 'is', 'surendar', 'from', 'vijayawada']
b="mynameissurendarfromvijayawada")
SyntaxError: unmatched ')'
b="mynameissurendarfromvijayawada"
b.split()
['mynameissurendarfromvijayawada']
a="python"
a.split()
['python']

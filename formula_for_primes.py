#formula_for_primes

#For my contribution to the wikipedia page of formulas for primes,
#i should append a source of the thought proccess, which lead to my proposed contribution.

#So one can take the mod n of a factorial n-1 and get either 0 or n-1 if n is prime. 
#Therefore, when dividing by n-1, we get either 1 if its prime or zero otherwise. 
#Finally the rounding corrects the errors and the special case for n = 4

#f(n) = [(n-1)!mod(n))/(n-1]

#Here is some code based on the given formula:

import math

def facx(value):
	return math.factorial(int(value))

def primer(n): # if (n!%(n+1))/n == 1 ~> prime
	#print(" *~> ",(facx(n-1)%n))
	return int((facx(n-1)%n)/(n-1)) #*n

def pii(x):
	sum1 = 0
	for n in range(2,x+1):
		#if (facx(n-1)%n)/(n-1) == 1:
		sum1 += primer(n)
	return sum1

def piii(x): 
	sum1 = 0
	for n in range(2,int(x+1)):
		sum1 += int((facx(n-1)%n)/(n-1)) #*n
	return sum1	

#<math>f(n) = \left(\frac{(n-1)! \bmod n}{(n-1)}\right) \cdot n</math>
#<math>\text{Therefore: } \pi(n) = \sum_{k=2}^{\infty} f(k)</math>

while True:
	print("----------------------------")
	inp = int(float(input("number: ")))
	print(primer(inp))
	print(piii(inp))
	if primer(inp) != 1:
		print("~> not prime")
	else:
		print("~> prime ")

#for _ in range(20,120):
#	print("----------------------------------",_)
#	p1 = primer(_)
#	print(_," ~> ",p1," has to be 1 to be prime")
#	#print(_," ~> ",pii(_))#-2/3)
#	print(_," ~> ",piii(_))#-2/3)
#	if p1 == 1:
#		print("~> prime")
#	else:
#		print("~> not prime ")

'''
----------------------------
number: 2
1.0
~> prime
----------------------------
number: 3
1.0
~> prime
----------------------------
number: 4
0.6666666666666666
~> not prime
----------------------------
number: 5
1.0
~> prime
----------------------------
number: 6
0.0
~> not prime
----------------------------
number: 7
1.0
~> prime
----------------------------
number: 8
0.0
~> not prime
----------------------------
number: 9
0.0
~> not prime
----------------------------
number: 10
0.0
~> not prime
----------------------------
number: 11
1.0
~> prime
----------------------------
number: 12
0.0
~> not prime
----------------------------
2  ~>  1.0
3  ~>  1.0
4  ~>  0.6666666666666666
5  ~>  1.0
6  ~>  0.0
7  ~>  1.0
8  ~>  0.0
9  ~>  0.0
10  ~>  0.0
11  ~>  1.0
12  ~>  0.0
13  ~>  1.0
14  ~>  0.0
15  ~>  0.0
16  ~>  0.0
17  ~>  1.0
18  ~>  0.0
19  ~>  1.0
20  ~>  0.0
21  ~>  0.0
22  ~>  0.0
23  ~>  1.0
24  ~>  0.0
25  ~>  0.0
26  ~>  0.0
27  ~>  0.0
28  ~>  0.0
29  ~>  1.0
30  ~>  0.0
31  ~>  1.0
32  ~>  0.0
33  ~>  0.0
34  ~>  0.0
35  ~>  0.0
36  ~>  0.0
37  ~>  1.0
38  ~>  0.0
39  ~>  0.0
'''


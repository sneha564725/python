# S= input()
# # print("Hello,",S)


# A, B, C, D, E = input().split()

# print(A)
# print(B)
# print(C)
# print(D)
# print(E)

# X , Y= map(int,input().split())

# print(X+Y)
# print(X*Y)
# print(X-Y)


# A, B,C,D= map(int,input().split())
# X = (A*B)-(C*D)
# print("Difference =",X)


# pi = 3.141592653

# R = float(input())
 
# area = pi*(R**2)

# print(f"{area: .9f}")


# 

# 


# 


# A, B, C, = map(int,input().split())

# print(min(A, B, C), max(A, B, C))

# A, B = map(int,input().split())
 
# if A%B == 0:
#     print("Multiples") 
# else:
#     print("No Multiples")  

# f1, s1 = input().split()
# f2, s2= input().split()
# if s1 == s2:
#     print("ARE Brothers")
# else:
#     print("NOT")    
 

#

# X = input()

# if X.islower():
#     print(X.upper())
# else:
#     print(X.lower())  

# s = input().replace("", "")  

# for op in "+-*/":
#     if op in s:
#         a_str, b_str = s.split(op, 1)
#         A, B = int(a_str), int(b_str)
#         if op == "+":
#             print(A + B)
#         elif op == "-":
#             print(A - B)
#         elif op == "*":
#             print(A * B) 
#         else:
#             print(A // B) 
#         break            

# X_str = input()

# first_digit = int(X_str[0])
# if first_digit%2 == 0:
#     print("EVEN")
# else:
#     print("ODD")


# X, Y= map(float,input().split())

# if X == 0 and Y == 0:
#     print("Origem")
# elif X == 0:
#     print("Eixo Y")   
# elif Y == 0:
#     print("Exio X") 
# elif X > 0 and Y > 0:
#        print("Q1")
# elif X < 0 and Y < 0:
#      print("Q2")
# elif X < 0 and Y < 0:
#      print("Q3")           
# else:
#      print("Q4")     

# N = int(input())

# years= N //365
# N = N % 365

# months= N // 30
# days = N%30

# print(years,"years")
# print(months, "months")
# print(days,"days")
# X, Y= map(float,input().split())
 
# if X == 0 and Y == 0:
#     print("Origem")
# elif X == 0:
#     print("Exio Y")   
# elif Y == 0:
#     print("Exio X") 
# elif X > 0 and Y > 0:
#        print("Q1")
# elif X < 0 and Y < 0:
#      print("Q2")
# elif X < 0 and Y < 0:
#      print("Q3")           
# else:
#      print("Q4")     


# 

# A, B, C = map(int, input().split())
# arr = [A, B, C]
# for x in sorted(arr): 
#  print(x)
# print()

# print(A)
# print(B)
# print(C)
    
# N = input() 
# if '.' not in N:
#     print("int",N)
# else:
#     integer, decimal = N.split('.')
# if int(decimal) == 0:
#     print("int", integer)  
# else:
#     print("float", integer, "0." + decimal if not decimal.startwith("0.") else decimal)







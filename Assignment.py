    

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))


# max_num = a if (a > b and a > c) else (b if b > c else c)

# print("Maximum number is:", max_num)




# inches = float(input("Enter measurement in inches: "))

# feet = inches / 12                 
# yard = inches / 36                 
# centimetre = inches * 2.54         # def nth_term(a, d, n):
#     return a + (n - 1) * d

# def ap_sum(a, d, n):
#     return (n / 2) * (2 * a + (n - 1) * d)

# a = float(input("Enter first term (a): "))
# d = float(input("Enter common difference (d): "))
# n = int(input("Enter number of terms (n): "))


# nth = nth_term(a, d, n)
# sum_n = ap_sum(a, d, n)


# print(f"The {n}th term of the AP is: {nth}")
# print(f"The sum of the first {n} terms is: {sum_n}")

# Program to convert inches into different 
# meter = inches / 39.37             

# print(f"{inches} inches in feet       = {feet}")
# print(f"{inches} inches in yards      = {yard}")
# print(f"{inches} inches in centimetres = {centimetre}")
# print(f"{inches} inches in meters      = {meter}")


# val = 0xCAFE

# last4 = val & 0xF
# at_least_three_on = bin(last4).count("1") >= 3
# print("At least three LSB bits ON:", at_least_three_on)

# reversed_bytes = ((val & 0xFF) << 8) | ((val >> 8) & 0xFF)
# print("Reversed byte order:", hex(reversed_bytes))

# rot4 = ((val >> 4) | ((val & 0xF) << 12)) & 0xFFFF
# print("Rotated 4 bits (right):", hex(rot4))


# def reverse_num(n):
#     return int(str(n)[::-1])

# N = int(input())

# for _ in range(N):
#     a, b = input().split()
#     a = reverse_num(a)
#     b = reverse_num(b)
#     result = a + b
#     print(reverse_num(result))


amount = int(input())
start = int(input())

# all denominations in descending order
denoms = [100, 50, 20, 10, 5, 2, 1]

# find index of starting denomination
i = denoms.index(start)

# switch-case using match-case in Python
match start:
    case 100 | 50 | 20 | 10 | 5 | 2 | 1:
        for d in denoms[i:]:        # start from the given denomination onward
            count = amount // d
            print(f"{d} rupees note: {count}")
            amount %= d
    case _:
        print("Invalid denomination")

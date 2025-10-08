# Add your program code here.

print("Welcome to 3.1 Binary / Decimal Functions!")

def binary_to_decimal(binary_str):
    decimal_value = 0
    length = len(binary_str)
    for i in range(length):
        bit = binary_str[i]
        if bit == '1':
            power = length - 1 - i
            decimal_value += 2 ** power
        elif bit != '0':
            print("Must be a 1 or 0")
    return decimal_value
def decimal_to_binary(decimal_num):
    if not (0 <= decimal_num <= 255):
        print("Must be at least 0 and less than 255")
    binary_str = ""
    while decimal_num > 0:
        remainder = decimal_num % 2
        binary_str = str(remainder) + binary_str
        decimal_num = decimal_num // 2
    while len(binary_str) < 8:
        binary_str = "0" + binary_str
    return binary_str



value = binary_to_decimal(input("Enter a line of binary:"))
print(value)
value2 = decimal_to_binary(int(input("Enter a number between 0 and 255:")))
print(value2)
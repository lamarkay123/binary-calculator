decimal_num = int(input("Enter a non-negative integer: "))
if decimal_num < 0:
        print("Please enter a non-negative integer.")
# Outer loop (runs once for the given number, but could be extended for multiple numbers)
for num in [decimal_num]:
    binary_str = ""  # To store binary result
    
    # Inner loop: repeatedly divide by 2 and collect remainders
    temp = num
    if temp == 0:
        binary_str = "0"
    else:
        while temp > 0:
            remainder = temp % 2
            binary_str = str(remainder) + binary_str  # prepend remainder
            temp //= 2
    
    # Output result
    print(f"Binary of {num} is: {binary_str}")
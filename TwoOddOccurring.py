#Write a Program to find two numbers that are odd occurring
def find_two_odd_occurring(arr):
    xor_all = 0
    for num in arr:
        xor_all ^= num

    set_bit = xor_all & -xor_all

    num1 = 0
    num2 = 0
    for num in arr:
        if num & set_bit:
            num1 ^= num
        else:
            num2 ^= num

    return num1, num2
n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)
odd1, odd2 = find_two_odd_occurring(arr)
print(f"The two elements occurring odd number of times are: {odd1} and {odd2}")
#Write a Program to find the element not making a pair.
def find_odd_occurring(arr):
    result = 0
    for num in arr:
        result ^= num
    return result

n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)
odd_occurring_element = find_odd_occurring(arr)
print(f"The element occurring odd number of times is: {odd_occurring_element}")
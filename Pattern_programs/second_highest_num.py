numbers = [10, 20, 4, 45, 99]
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)
unique_numbers.sort()
print("Unique list:", unique_numbers)
print("Second highest number is:", unique_numbers[-2])
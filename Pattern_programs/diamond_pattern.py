# rows = 5
# alpha = 65

# # -----------upper half of the diamond----------------
# for i in range(rows):   # 5
#     for j in range(rows -i -1): # 5 - 0 - 1
#         print(" ", end="") # it will print 4 spaces
#     for j in range(i+1): # 0 + 1 = 1
#         print(chr(alpha + j), end="") # alpha = 65 + 0 = 65 = A it will print A
#     for j in range(i -1, -1, -1): # 0 -1, -1, -1
#         print(chr(alpha + j), end="") # it will print nothing because the loop will not execute as the starting point is less than the ending point
#     print() # it will print a new line after each row is printed

# # -----------lower half of the diamond----------------
# for i in range(rows - 2, -1, -1): # 5 - 2, -1, -1 = 3, -1, -1 here the loop will execute 3 times with i values 3, 2, 1
#     for j in range(rows -i - 1): # 5 - 3 -1 = 1 and j value is 1
#         print(" ", end="") # it will print 1 space in the first iteration and 2 spaces in the second iteration and 3 spaces in the third iteration
#     for j in range(i+1): # 3 + 1 = 4 and j value is 0, 1, 2, 3
#         print(chr(alpha + j), end="") # it will print A in the first iteration and AB in the second iteration and ABC in the third iteration and ABCD in the fourth iteration
#     for j in range(i -1, -1, -1): # 3 -1, -1, -1 = 2, -1, -1 here the loop will execute 2 times with j values 2, 1, 0
#         print(chr(alpha + j), end="") # it will print ABC in the first iteration and AB in the second iteration and A in the third iteration
#     print() # it will print a new line after each row is printed

from selenium import webdriver
import time

# Start timer
start_time = time.time()
print("Start time:", start_time)
# Open Chrome browser
driver = webdriver.Chrome()

# Open website
driver.get("https://www.google.com")

# Wait for 3 seconds
time.sleep(3)

# Close browser
driver.quit()

# End timer
end_time = time.time()
print("End time:", end_time)

# Calculate total time
total_time = end_time - start_time

print("Total execution time:", total_time, "seconds")
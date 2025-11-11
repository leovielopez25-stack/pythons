# The inputs are the number of slices each of the four family members will eat
#2 Slices Each
 
# Constants based on the problem statement
SLICES_PER_PIZZA = 8
 
# Test Case 1: Everyone eats the same number of slices (2)
print("--- Test Case 1: Everyone eats 2 slices ---")
person1_slices = 3
person2_slices = 2
person3_slices = 2
person4_slices = 2
 
total_slices_eaten = person1_slices + person2_slices + person3_slices + person4_slices
 
whole_pizzas = (total_slices_eaten + SLICES_PER_PIZZA - 1) // SLICES_PER_PIZZA
 
# Calculate leftover slices using the modulo operator
leftover_slices = (whole_pizzas * SLICES_PER_PIZZA) - total_slices_eaten
 
 
print(f"Total slices eaten: {total_slices_eaten}")
print(f"Number of whole pizzas to order: {whole_pizzas}")
print(f"Number of leftover slices: {leftover_slices}")
print("-" * 30)
 
# Test Case 2: Everyone eats the same number of slices (3)
print("--- Test Case 2: Everyone eats 3 slices ---")
person1_slices = 3
person2_slices = 3
person3_slices = 3
person4_slices = 3

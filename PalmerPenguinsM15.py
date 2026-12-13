# File Name: PalmerPenguinsM15.py
# Your Name: James Austin
# Submission Date: December 13, 2026
# Module 15 Lab and Programming Assignment

# Palmer Penguins species data
species = ["Adelie", "Chinstrap", "Gentoo"]
counts = [151, 68, 123]

print("Palmer Penguins Analysis")
print()

# Corrected: Add all three species counts to calculate the total
total = counts[0] + counts[1] + counts[2]

# Find the species with the largest count
# Corrected: Use max() instead of min() to find the largest population
largest_index = counts.index(max(counts))
largest_species = species[largest_index]
largest_count = counts[largest_index]

# Calculate the percentage of the largest species
percentage = largest_count / total * 100

# Display the results
print("Total penguins:", total)
print("Largest species:", largest_species)
print("Largest count:", largest_count)
print(f"Percentage of total: {percentage:.2f}%")

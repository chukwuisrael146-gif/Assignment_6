# creating a multiplication table of numbers from 2 to 12

# using a nested loop to print the multiplication table
for num in range(2, 13):
    print(f"\nMultiplication Table for {num}")
    print("_" * 25)

    for i in range(1, 13):
        print(f"{num} x {i} = {num * i}")
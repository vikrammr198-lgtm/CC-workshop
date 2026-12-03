data = [
    ["Name", "Role", "Age"],
    ["Alice", "Engineer", 28],
    ["Bob", "Designer", 34],
    ["Charlie", "Manager", 41]
]

# Print header
print(f"{data[0][0]:<10} | {data[0][1]:<10} | {data[0][2]:>5}")
print("-" * 31)

# Print rows
for row in data[1:]:
    print(f"{row[0]:<10} | {row[1]:<10} | {row[2]:>5}")

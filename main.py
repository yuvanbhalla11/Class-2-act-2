# My Secret Code Bit Scanner

print("===== My Secret Code Bit Scanner =====")

# Take inputs
secret_code = int(input("Enter the Secret Code (0-255): "))
access_key = int(input("Enter the Access Key (0-255): "))

# Display binary values
print("\nBinary Representation")
print("Secret Code :", format(secret_code, '08b'))
print("Access Key  :", format(access_key, '08b'))

# Count set bits
print("\nNumber of ON bits")
print("Secret Code :", bin(secret_code).count("1"))
print("Access Key  :", bin(access_key).count("1"))

# Compare using XOR
difference = secret_code ^ access_key
print("\nDifferent Bits (XOR):", format(difference, '08b'))

# Find common ON bits using AND
common = secret_code & access_key
print("Common ON Bits (AND):", format(common, '08b'))

# Find all ON bits using OR
combined = secret_code | access_key
print("Combined Bits (OR):", format(combined, '08b'))

# Flip all bits of the secret code (8-bit)
flipped = (~secret_code) & 0xFF
print("\nFlipped Secret Code:", format(flipped, '08b'))

# Left Shift
left_shift = (secret_code << 1) & 0xFF
print("Left Shift by 1:", format(left_shift, '08b'))

# Right Shift
right_shift = secret_code >> 1
print("Right Shift by 1:", format(right_shift, '08b'))

# Check each bit of the secret code
print("\nScanning Secret Code Bits:")
for i in range(7, -1, -1):
    mask = 1 << i
    if secret_code & mask:
        print("Bit", i, ": ON")
    else:
        print("Bit", i, ": OFF")
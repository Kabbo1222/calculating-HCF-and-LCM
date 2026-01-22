# Function to find HCF
def find_hcf(a, b):
    hcf = 1

    # Loop from 1 to the smaller number
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            hcf = i

    return hcf

# Function to find LCM
def find_lcm(a, b, hcf):
    lcm = (a * b) // hcf
    return lcm

# Main program starts here
print("HCF and LCM Calculator")
print("----------------------")

# Take input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Find HCF
hcf_result = find_hcf(num1, num2)

# Find LCM
lcm_result = find_lcm(num1, num2, hcf_result)

# Display results
print("\nResults:")
print("HCF of", num1, "and", num2, "is:", hcf_result)
print("LCM of", num1, "and", num2, "is:", lcm_result)
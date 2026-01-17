def find_hcf(a,b):
    hcf = 1

    for i in range(1,min(a,b)+1):
        if a % i == 0 and b % i == 0:
            hcf = 1
        return hcf
    
def find_lcm(a,b,hcf):
    lcm = (a * b) // hcf
    return lcm

print("HCF and LCM Calculator")
print("----------------------")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

hcf_result = find_hcf(num1,num2)

lcm_result = find_lcm(num1,num2,hcf_result)

print("\nResult: ")


print(f"LCM of {num1} and {num2} is {lcm_result}")
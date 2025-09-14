def consecutive(n): 
    binary = bin(n)[2:]  
    print(f"Binary representation of {n} is: {binary}")
    return max((len(seg) for seg in binary.split('0'))) 

num = int(input("Enter a number: ")) 
print(f"The maximum number of consecutive 1's in the binary representation of {num} is: {consecutive(num)}")

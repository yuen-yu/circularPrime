#This application is to show all circular prime numbers below 100.
import math

def get_circular_numbers(n: int) -> list[int]:
    s = str(n)
    # Generate all circular shifts, convert back to integers, and filter for unique values
    rotations = {int(s[i:] + s[:i]) for i in range(len(s))}
    return sorted(list(rotations))

def is_prime(num):
    # Prime numbers must be greater than 1
    if num <= 1:
        return False
        
    # Calculate the upper limit for checking factors
    # math.floor() returns an integer, which is perfect for range()
    limit = math.floor(math.sqrt(num) + 1)
    
    # Check for factors from 2 up to the calculated limit (exclusive)
    for i in range(2, limit):
        if num % i == 0:
            return False  # Found a factor, so it's not prime           
    return True  # No factors found, so it is prime

def circular_prime():
    boundary = 1000
    prime_list = []
    circular_list = []
    output_list = []

    for i in range (1, boundary):
        if is_prime(i):
            prime_list.append(i)
    #print(f"The prime_list: {prime_list}") 

    for i in prime_list:
        if i not in output_list:
          circular_list = get_circular_numbers(i)
    #     print(f"The circular_list: {circular_list}")
          if set(circular_list).issubset(prime_list):
            output_list.extend(circular_list)
    output_list.sort()
      
    print(f"All circular prime below {boundary}: {output_list}")

def main():
    circular_prime()
 
if __name__ == "__main__":
    main()
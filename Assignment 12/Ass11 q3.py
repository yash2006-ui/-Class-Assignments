def sum_of_digits(number):
    total = 0
    num = abs(number)

    while num > 0:
        digit = num % 10     
        total += digit        
        num = num // 10      

    return total

def main():
    num = int(input("Enter a number: "))
    
    result = sum_of_digits(num)
    print(f"Sum of digits: {result}")

if __name__ == "__main__":
    main()
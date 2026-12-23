def digit(num):
    if num == 0:
        return 1
    
    
    count = 0
    while num > 0:
        num = num // 10
        count += 1
        
    return count

def main():
    number = int(input("Enter the number"))
    result = digit(number)
    print("count of digit",result)
    
    
if __name__ == "__main__":
    main()
    
    
    
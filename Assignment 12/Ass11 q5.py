def CheckPalindrome(No):
    Original = No
    Reverse = 0
    
    while No > 0:
        Digit = No % 10
        Reverse = (Reverse * 10) + Digit
        No = No // 10
        
    if Original == Reverse:
        print("Palindrome")
    else:
        print("Not Palindrome")

def main():
    Value = int(input("Enter a number: "))
    CheckPalindrome(Value)

if __name__ == "__main__":
    main()
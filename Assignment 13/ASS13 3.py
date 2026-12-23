def main():
    num = int(input("Enter the number:"))
    
    div = 0
    
    for i in range(1,num):
        if num % i == 0:
            div +=i
            
    if div == num and num>0:
        print("Perfect number")
    else:
        print("Not Perfect")   
        
        
if __name__ == "__main__":
    main()                 
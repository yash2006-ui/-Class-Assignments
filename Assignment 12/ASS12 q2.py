def factorial(num):
    for i in range(1,num+1):
        if num % i == 0:
            print(i,end= " ")
def main():
    number= int(input("Enter the Number"))
    factorial(number) 
if __name__ == "__main__":
    main()    
               
            
    
def main():
    marks=int(input ("Enter the Marks:"))
    if marks>=75:
        print("It Distinction:")
    elif marks>=60:
        print("First class:")
    elif marks>=50:
        print("Second class:")
    elif marks<50:
        print("It is Fail:")
    else:
        ("Default value")  
if __name__ == "__main__":
    main()          
                    

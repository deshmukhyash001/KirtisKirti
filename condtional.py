def main():
    print("enter a number")
    a= input()
    b=str(a)
    b=b[-1::-1]
    b=int(b)
    a=int(a)
    
    if(a==b):
      print("the number is palindrome")
        
    else:
        print("the number is not palindrome")
        
    
    
    
    
if __name__ == "__main__":
    main()
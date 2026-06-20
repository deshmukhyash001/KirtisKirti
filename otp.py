import random 
def main():
    
    print("enter any number ")
    a= int(input())
    
    
    if a==3:
        print(random.randint(111,999))
        
    elif a==4:
        print(random.randint(1111,9999))
        
    elif a==5:
        print(random.randint(11111,99999))        
    
    elif a==6:
        print(random.randint(111111,999999))
        
    else:
        print("ghari ja")
        
                
if __name__ =="__main__":
    main()
    
    
def add(a,b):
    print(a+b)
    
def add2(a,b=0):
    print(a+b)
    
def add3(a,b,*c):
    d = a+b
    
    for i in c:
        d= d+i
        
    return d 
  
def main():
    add(10,11)
    add2(21)
    a = add3(1,2,3,15)
    print(a)
  
if __name__=="__main__":
    main()  
  
      
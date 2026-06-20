
def add(a,b,*c):
    add = a+b
    
    for i in c :
        add = add+i
    
    print(add)    
    
    
def main():
    
    add(10,11,12,13,14)
    
    
    
if __name__=="__main__":
    main()    
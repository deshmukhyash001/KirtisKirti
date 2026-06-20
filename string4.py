def main():
    
    a= "kirti prasad biwalkar"
    b= "yasha arun deshmukh"
    
    c= a.split()
    d= b.split()
    
    match = True 
    
    for i,j in zip(c,d):
        if len(j) != len(i):
            match = False
            
    print(match)
            
    

    
if __name__ =="__main__":
    main()    

def main():
    
    a = []
    b = []
    
    c="aeiou"
    d= "bdfchjklmnpqrstvwxyz"
    
    print("enter any sentance")
    e= input()
    
    for i in e:
        
        if i in c:
            a.append(i)
            
        elif i in d :
            b.append(i)
    
    print(a)
    print(b)
if __name__=="__main__":
    main()
def main():
    
    print("give any binary no")
    a= input()
    
    b= len(a)
    dec=0
    index=0

    for i in range(b-1,-1,-1):
        if(a[i]=="1"):
            dec += 2**index
            
        index +=1
    print(dec)
    
               
if __name__=="__main__":
    main()    
def main():
    
    print("enter any paragraph")
    a="bcdfghjklmnpqrstvwxyz"
    
    b="aioue"
    c= "0123456789"
    vowel=0
    consonent=0
    number=0
    other=0
    
    d=input()
    
    for i in d:
        
        if i in a :
            consonent = consonent+1
        
        elif i in b:
            vowel= vowel+1
        
        elif i in c:
            number= number+1
        
        else:
         other= other+1
        
    print("consonent = ", consonent)
    print("vowel = ", vowel)
    print("number = ", number)
    print("other = ", other)

        
if __name__=="__main__":
    main()
def main():
    print("enter any letter")
    a = "bcdfghjklmnpqrstvwxyz"
    b = "aeiou"
    
    c=input()
    if c in a:
        print("it is consonent")
        
    if c in b:
        print("it is vowel")
    
    else:
        print("it is not in alphabet")
        
if __name__ =="__main__":
    main()
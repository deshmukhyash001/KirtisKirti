def pyramid(depth= 4):
    for i in range(depth+1,1,-1):
        print("*"*i)
        
    for i in range(1,depth+1):
        print("*"*i)
        
def main():
    
    pyramid(depth=10)
    
if __name__=="__main__":
    main()    
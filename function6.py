def power(a):
    print(a**a)
    
def list_power(a,func):
    
    for i in a:
        func(i)
    
def main():
    
    # power(3)
    num = [1,2,3,4,5]
    list_power(num,power)
    
if __name__=="__main__":
     main()   
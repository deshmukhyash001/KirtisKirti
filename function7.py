Pi = 3.14

def areaofcircle(r):
    return Pi * r ** 2

hello = 1
def incrementor():
    global hello
    
    hello = hello+1
    return hello
      
def main():
    
    print("Enter a radius of circle")
    area = areaofcircle(3)
    
    # print(area," cm")
    
    a = incrementor()
    print(a)
    
if __name__=="__main__":
    main()    
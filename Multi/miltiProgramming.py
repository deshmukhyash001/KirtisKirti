import multiprocessing
import datetime
def fecto():
    
    k = []
    for i in range(1,500):
        fact=1
        for j in range(1,i+1):
            fact = fact*j
        k.append(fact)
    # print(k)    
        
def fact():
    
    y= []
    for i in range(1,1000):
        fact=1
        for j in range(1,i+1):
            fact = fact*j
        y.append(fact)
    # print(y)
            
def main():
    
    start = datetime.datetime.now()
    
    p1= multiprocessing.Process(target= fecto)
    p1.run()
    
    p2= multiprocessing.Process(target= fact)
    p2.run()
    
    total= datetime.datetime.now()-start
    print(total)
if __name__ == '__main__':
    main()

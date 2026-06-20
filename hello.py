import sys
def main():
    a = 10000000000
    size_of_a = sys.getsizeof(a)
    print(size_of_a)
    
    b = "ab"
    size_of_b =sys.getsizeof(b)
    print(size_of_b)
    
    c= 21.0
    size_of_c = sys.getsizeof(c)
    print(size_of_c)
    
if __name__ =="__main__":
    main()
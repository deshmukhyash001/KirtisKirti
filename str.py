def main():
    
    a="yash deshmukh"
    print(a[0:6])
    
    b="123456789"
    print(b[0:5])
    print(b[9::-1])
    print(b[0:9:2])
    print(b[9::-2])
    s1="hello kaise"
    s2="ji ho"

    # hello ji kaise ho 
    print(s1[0:5]+" "+s2[0:2]+" "+s1[6:11]+" "+s2[3:5])
    
    # olleh ij esiak oh
    print(s1[5::-1]+" "+s2[2::-1]+" "+s1[11:5:-1]+" "+s2[5:2:-1])
     
    s3 = s1[5::-1]+" "+s1[11:5:-1]
    print(s3)
    
    s4 = s2[2::-1]+" "+s2[5:2:-1]
    print(s4)
    
    print(s3+s4)
    
    print(s4+s3)
    #ij ollesh oh esiak
    s5= s2[2::-1] #ij
    s6 = s2[5:2:-1] #oh
    s7= s1[5::-1] #ollesh
    s8= s1[11:5:-1] #esiak
     
if __name__=="__main__":
    main()
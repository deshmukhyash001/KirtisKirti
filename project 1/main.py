def main():
    file= open("student.json","r")
    data= file.read()
    
    data = data.split("}")
    dataa = []
    
    for i in data:
        print(i)
        k = i+"}"
        
        dataa.append(dict(k))
        print(k)
        

if __name__=="__main__":
    main()    
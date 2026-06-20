
import schedule
import time

def hello():
    print("3.9")

def main():
    
    schedule.every(10).seconds.do(hello)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
        
if __name__ == '__main__':
    main()

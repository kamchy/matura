from datetime import datetime
def greet():
    print("Hello from matura!")

def main():
    greet()
    
    date = datetime.now()
    formatted = format_datetime(date)
    print(f'current date is {formatted}')

def format_datetime(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S")
if __name__ == "__main__":
    main()

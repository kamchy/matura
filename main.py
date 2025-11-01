from datetime import datetime

def greet():
    print("Hello from matura!")

def show_date(date):
    formatted = format_datetime(date)
    print(f'current date is {formatted}')

def format_datetime(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def main():
    greet()
    show_date(datetime.now())

if __name__ == "__main__":
    main()

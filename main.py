from datetime import datetime
def main():
    print("Hello from matura!")
    date = datetime.isoformat(datetime.now())
    print(f'current date is {date}')


if __name__ == "__main__":
    main()

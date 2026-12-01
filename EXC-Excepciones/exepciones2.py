if __name__ == "__main__":
    a,b = map(int,input().split()) # super util
    try:
        print(a/b)
    except ZeroDivisionError as ze:
        print(f"Error Code: {ze}")
    except ValueError as ve:
        print(f"Error Code: {ve}")
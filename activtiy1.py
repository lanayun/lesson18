try:
    age = int(input("input the number:"))
    if age <18:
        raise ValueError
    else:
        print("Valid")
except ValueError:
    print("error")
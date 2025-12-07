valid = False


try:

    num = int(input("input the number:"))


    while num %2 == 0:
        print("bye")
    valid = True
except ValueError:
    print("invalid")
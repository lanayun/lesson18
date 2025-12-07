try:
    num = int(input("input the number:"))
    print(num)
except ValueError:
    print("Error")
finally:
    print("finished")
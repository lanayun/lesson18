try:
    num1,num2 = eval(input("input the numebers by comma:"))
  
    a = num1/num2
    print(a)
except ValueError:
    print("ValueError")
except ZeroDivisionError:
    print("Zerorror")
except SyntaxError:
    print("SyntaxError")

except:
    print("Wrong input")
else:
    print("No exeption")
finally:
    print("program continue")
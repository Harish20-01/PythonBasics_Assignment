
try:
    n=int(input("Enter a number for division "))
    res = 100 / n
    
except ZeroDivisionError:
    print("You can't divide by zero!")
    
except Exception:
    print("Enter a valid number!")
    
else:
    print("Result is", res)
    
finally:
    print("Execution complete.")
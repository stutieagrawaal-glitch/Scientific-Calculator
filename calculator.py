name = input("What is your name? ")
print()
print("Hello, " + name + "!")
print()
import math
calculation_history = []
while True:
    print("what whould you like to do?")
    print("1. perform a calculation.")
    print("2. convert units")
    print("3. Save history")
    print("4. view you history.")
    print("5. exit the calculator")
    print()
    choice = input("enter your choice from the above menu:  ")
    if choice == '1':
# calculation starts here
        print("what function would you like to perform?")
        print("I. Basic Operations")
        print("II. Scientific Operations")
        print("III. Trigonometric Operations")
        operation = input("choose a operation from the following:").upper()
        if operation == 'I':
            r = float(input("choose a number:"))
            k = float(input("choose another number: "))
            print("addition(+)")
            print("subtraction(-)")
            print("multiplication(*)")
            print("division(/)")
            print("exponent(**)")
            print("modulus(%)")
            print("floor division(//)")
            print()
            j= input("give an operation from the above: ").lower()
            print()
# basic operations
            if j == "+" or j == "addition":
                result = r+k
                calculation_history.append(f"{r} + {k} = {result}")
                print(f"{r} + {k} = {result}")
            elif j == "-" or j == "subtraction":
                result = r - k
                calculation_history.append(f"{result}")
                print(f"{result}")
            elif j == "*" or j == "multiplication":
                result = r * k
                calculation_history.append(f"{result}")
                print(f"{result}")
            elif j == "/" or j == "division":
                result = r/k
                if k == 0:
                    print("error: division by zero")
                else:
                    calculation_history.append(f"{result}")
                print(f"{result}")
            elif j == "**" or j == "exponent":
                result = r**k
                calculation_history.append(f"{result}")
                print(f"{result}")
            elif j == "%" or j == "modulus":
                result = r % k
                calculation_history.append(f"{result}")
                print(f"{result}")
            elif j == "//" or j == "floor division":
                result = r // k
                calculation_history.append(f"{result}")
                print(f"{result}")
        elif operation == 'II':
                print("square root(sqrt)")
                print("value of pi")
                f= input("choose an operation from the above: ")
                print()
# scientific operations
                if f == "sqrt" or f == "sqaure root":
                    g= float(input("please input a value: "))
                    result = math.sqrt(g)
                    if g < 0:
                        print("invalid request cant find the square of negative numbers")
                    else:
                        calculation_history.append(result)
                        print(result)
                elif f == "pi":
                    s = int(input("enter a no to multiply: "))
                    p = math.pi
                    if s > 0 :
                    
                        result = s*p
                        calculation_history.append(result)
                        print(result)
                    else:
                        print("print invalid result")
 #trigonometric operations
        elif operation == 'III':
                t= float(input("please input a value:  "))
                print("sine(sin)")
                print("cosine(cos)")
                print("tangent(tan)")
                print("secant(sec)")
                print("cosecant(cosec)")
                print("cotangent(cot)")
                e= input("choose an operation from the above:  ")
                #Trigonometric Operations
                if e == "sin" or e == "sine":
                    result = math.sin(math.radians(t))
                    calculation_history.append(f"{result}")
                    print(f"{result}")
                elif e == "cos" or e == "cosine":
                    result = math.cos(math.radians(t))
                    calculation_history.append(f"{result}")
                    print(f"{result}")
                elif e == "tan" or e == "tangent":
                    result = math.tan(math.radians(t))
                    calculation_history.append(f"{result}")
                    print(f"{result}")
                elif e == "cosec" or e == "cosecant":
                    result = math.cosec(math.radians(t))
                    calculation_history.append(f"{result}")
                    print(f"{result}")
                elif e == "cot" or e == "cotangent":
                    result = math.cot(math.radians(t))
                    calculation_history.append(f"{result}")
                    print(f"{result}")
                elif e == "sec" or e == "secant":
                    result = math.sec(math.radians(t))
                    calculation_history.append(f"{result}")
                    print(f"{result}")
    elif choice == '2':
        print("what conversions would you like to perform?")
        print("I. celsius to farenheit")
        print("II. kilogram to pounds")
        conversion = input("please choose a unit to convert")
        if conversion == 'I':
            celsius = float(input("please insert a celsius"))
            farenheit = (celsius * 9/5) + 32
            print (f"{celsius}°C is equal to {farenheit}°F")
            calculation_history.append(f"{celsius}°C is equal to {farenheit}°F")
        elif conversion == 'II':
            kilogram = float(input("please enter the value to convert"))
            pounds = kilogram * 2.2042
            print(f"{kilogram}kgs is equal to {pounds} pounds")
            calculation_history.append(f"{kilogram}kgs is equal to {pounds}pounds")
        else:
            print("invalid request")
    elif choice == '3':
        if not calculation_history:
            print("no history unable to save")
        else:
            filename = input("enter a filename: ")
            try:    
                with open(filename, 'w') as file:   
                    for item in calculation_history: 
                        file.write(item + '/n')     
                print(f"history succesfully saved to {filename}")
            except Exception as e:        
                print(f"unexpected error tried to name file as {e}")
    elif choice == '4':
    #history view
        if not calculation_history:
            print("no history available")
            print()
        else:
            print("/n your calculation history")
            for item in calculation_history:
                print(item)
    elif choice == '5':
        print("goodbye!!")
        print("thank you")
        break
    else:
        print("invalid request")
        print()
        print("please choose from 1,2 or 3")
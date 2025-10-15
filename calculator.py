print("Calculator:")

while True: 
     a = int(input("first_number:"))
     b = int(input("Second_number:"))

     print("Operation: (+ , - , * , /)")
     op = input("write")

     if op == "+" :
        print("answer:", a + b )
     elif op == "-" :
        print("answer:", a - b )
     elif op == "*":
        print("answer:", a * b ) 
     elif op == "/":
        print("answer:", a/b)
     else:
        print("wrong operatiion")

     again = input("(yes/no) Do you want to continue?")     
     if again == "no":
        print("Bye then")
        break

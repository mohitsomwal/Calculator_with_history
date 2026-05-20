HISTORY_FILE = "History.txt"
def show_history():
    file = open(HISTORY_FILE, "r")
    lines = file.readlines()
    if len(lines) == 0:
        print("No History Found")
    else :
        for line in reversed(lines):
            print(lines.strip())
    file.close()

def cleared_history():
    file= open(HISTORY_FILE, "w")
    file.close()
    print("istory cleared suchessfully")

def saved_to_history(expression , resilt):
    file= open(HISTORY_FILE , "a")
    file.write( eqautoin + "=" + str(result) + "\n")
    file.close()

def calculate(user_input):
    parts = user_input.split()
    if len(parts) !=3:
        print("Invalid input. Please enter in the format: number operator number")
        return
    
    num1 = float(parts[0])
    op = parts[1]   
    num2= float(parts[2])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2    
    elif op == "*":
        result = num1 * num2
    elif op == "/": 
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2 

    else:
        print("Invalid operator. Please use +, -, *, or /.")
        return
     
     if int(result)== result:
        result = int(result)
    print(f"Result: {result}")

    saved_to_history(user_input , result)   

def main():
    while True:
        user_input = input("Enter a calculation (or 'history' to view history, 'clear' to clear history, 'exit' to quit): ").strip().lower()
        if user_input == "exit":
            print("Exiting the calculator. Goodbye!")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            cleared_history()
        else:
            calculate(user_input)

# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.

#"Valentina Burbano ID:1138524126"

# Creamos la pila
class EverestStack:
    def __init__(self, height):
        self.height = height
        self.stack = []
        
    # La pila esta vacia
    def is_empty(self):
        return len(self.stack) == 0
    
    # La pila esta llena
    def is_full(self):
        return len(self.stack) == self.height
    
    # Primero colocamos el metodo push
    def push(self, element):
        if self.is_full():
            print("I reached the top of Everest")
        else: 
            self.stack.append(element)
            print(f"{element} climbed up one level in Everest")
        
    #Ahora sigue el Pop
    def pop(self):
        if self.is_empty():
            print("The stack is empty")
        else:
            element = self.stack.pop()
            print(f"{element} climbed down from Everest")
            return element
        
        
    # LLego al top
    def peek(self):
        if self.is_empty():
            print("No climbers at the top of Everest")
        else:
            print(f"At the top is: {self.stack[-1]}")
        
    # Mirar la pila
    def show(self):
        if self.is_empty():
            print("The stack is empty")
        else:
            print("Climbers on Everest (base to top):")
            for level, element in enumerate(self.stack, start=1):
                print(f"Level {level}: {element}")
            

# MENU
#def menu():
height = int(input("Enter the maximum capacity of Mount Everest (stack size): "))
everest = EverestStack(height)

while True:
    print("\n--------- MENU MONTAÑA EVEREST --------")
    print("1. El escalador sube ")
    print("2. El escalador baja ")
    print("3. Ver quién está en la cima")
    print("4. Mostrar todos los escaladores del Everest")
    print("5. Salir")
    option = input("Choose an option: ")

    if option == "1":
        name = input("Enter climber name: ")
        everest.push(name)
    elif option == "2":
        everest.pop()
    elif option == "3":
        everest.peek()
    elif option == "4":
        everest.show()
    elif option == "5":    
        print("Program ended. Everest is now clear")
        break
    else:
        print("Invalid option")

# menu
#menu()

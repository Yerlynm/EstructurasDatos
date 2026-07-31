import os

class Node:
    def __init__(self,contenido): 
        self.data = contenido
        self.next = None #None ==NULL

class ListaSimplementeEnlazada:
    def __init__(self):
        self.inicio = None

    def insertarAlFinal(self, contenido):
        nuevoNodo= Node(contenido) #Genera el nodo con el dato
        if self.inicio is None: #Si la lista está vacía
            self.inicio = nuevoNodo #El nodo creado se convierte en el primer nodo de la lista
        else:
            actual = self.inicio #Se crea un nodo temporal para recorrer la lista
            while actual.next is not None: #Mientras el siguiente nodo no sea nulo
                actual = actual.next #Se recorre la lista
            actual.next = nuevoNodo #Se agrega el nuevo nodo al final de la lista

    def display(self):
        actual=self.inicio
        while actual:
            print(actual.data, end=" -> ")
            actual=actual.next
        print("None")
        
    def insertarAlInicio(self, contenido):
        nuevoNodo = Node(contenido)      # Crear el nuevo nodo
        nuevoNodo.next = self.inicio     # El nuevo nodo apunta al primer nodo actual
        self.inicio = nuevoNodo          # El nuevo nodo se convierte en el inicio

    def insertarEnPosicion(self, contenido, posicion):
        nuevoNodo = Node(contenido)
        # Si la posición es 0, insertar al inicio
        if posicion == 0:
            nuevoNodo.next = self.inicio
            self.inicio = nuevoNodo
            return

        actual = self.inicio
        contador = 0

        # Recorrer hasta el nodo anterior a la posición indicada
        while actual is not None and contador < posicion - 1:
            actual = actual.next
            contador += 1

        # Verificar si la posición es válida
        if actual is None:
            print("Posición fuera de rango.")
            return

        # Insertar el nuevo nodo
        nuevoNodo.next = actual.next
        actual.next = nuevoNodo

    def eliminarEnPosicion(self, posicion):
    # Lista vacía
        if self.inicio is None:
            print("La lista está vacía.")
            return
    # Eliminar el primer nodo
        if posicion == 0:
            self.inicio = self.inicio.next
            return
        actual = self.inicio
        contador = 0
    # Buscar el nodo anterior a la posición
        while actual.next is not None and contador < posicion - 1:
            actual = actual.next
            contador += 1
    # Verificar si la posición existe
        if actual.next is None:
            print("Posición fuera de rango.")
            return
    # Saltar el nodo que se desea eliminar
        actual.next = actual.next.next

    def eliminarAlInicio(self):
        if self.inicio is None:
            print("La lista está vacía.")
            return
        actual = self.inicio
        self.inicio = self.inicio.next 
        actual = actual.next

    #En esta funcion se elimina el ultimo nodo de la lista 
    def eliminarAlFinal(self):
        if self.inicio is None:
            print("La lista está vacía.")
            return

        if self.inicio.next is None:
            self.inicio = None
            return

        actual = self.inicio

        while actual.next.next is not None:
            actual = actual.next

        actual.next = None

    def listaVacia(self):
        return self.inicio is None

    def buscarElemento(self, contenido):
        actual = self.inicio
        while actual is not None:
            if actual.data == contenido:
                return True
            actual = actual.next
        return False



Lista1=ListaSimplementeEnlazada()

Lista1.insertarAlFinal(10)
Lista1.insertarAlFinal(20)
Lista1.insertarAlFinal(30)
Lista1.insertarAlFinal(40)
Lista1.insertarAlFinal(50)
Lista1.display()
Lista1.insertarAlFinal(60)
Lista1.insertarAlInicio(5)
Lista1.display()

print("\nInsertar en la posición 3 el valor 13:")
Lista1.insertarEnPosicion(13,3)
Lista1.display()

print("\nEliminar en la posición 3:")
Lista1.eliminarEnPosicion(3)
Lista1.display()

print("\nPrimero verifique si la lista estaba vacia, luego elimine el primer nodo creando un actual " \
"que apunta al primer nodo y luego el inicio apunta al siguiente nodo, eliminando el primer nodo de la lista:")
print("\nEliminar al inicio:")
Lista1.eliminarAlInicio()
Lista1.display()

print("\nPrimero verifica si la lista esta vacia, luego verifica si el primer nodo es el unico nodo de la " \
"lista, si es asi elimina el primer nodo, si no es asi crea un actual que apunta al primer nodo y recorre" \
" la lista hasta llegar al penultimo nodo, para luego eliminar el ultimo nodo:")
print("\nEliminar el último nodo:")
Lista1.eliminarAlFinal()
Lista1.display()

print("\nVerificar si la lista esta vacia:")
print(Lista1.listaVacia()) 

print("\nBuscar el elemento 30 en la lista:")
print(Lista1.buscarElemento(30)) 


while True:
    print("Menú de opciones:")
    print("1. Insertar al final")
    print("2. Insertar al inicio")  
    print("3. Insertar en posición")
    print("4. Eliminar en posición")
    print("5. Eliminar al inicio")
    print("6. Eliminar al final")
    print("7. Verificar si la lista está vacía")
    print("8. Buscar elemento")
    print("9. Mostrar lista") 
    print("10. Salir")

    option = int(input("Seleccione una opción: ")) 
    match option:
        case 1:
            valor = int(input("Ingrese el valor a insertar al final: "))
            Lista1.insertarAlFinal(valor)
            Lista1.display()
        case 2:
            valor = int(input("Ingrese el valor a insertar al inicio: "))
            Lista1.insertarAlInicio(valor)
            Lista1.display() 
        case 3:
            valor = int(input("Ingrese el valor a insertar: "))
            Lista1.insertarEnPosicion(valor, int(input("Ingrese la posición: "))) 
            Lista1.display()
        case 4:
            Lista1.eliminarEnPosicion(int(input("Ingrese la posición a eliminar: ")))
            Lista1.display()
        case 5:
            Lista1.eliminarAlInicio()
            Lista1.display()
        case 6:
            Lista1.eliminarAlFinal()
            Lista1.display()
        case 7:
            print(Lista1.listaVacia()) 
        case 8:
            valor = int(input("Ingrese el valor a buscar: "))
            print(Lista1.buscarElemento(valor))
        case 9:
            Lista1.display()
        case 10:
            print("Saliendo del programa")
            break

   
    


from Empleado import Empleado
from AdministradorEmpleados import AdministradorEmpleados


def mostrar_menu():
    """
    Muestra el menú principal del sistema de gestión de empleados.
    """
    print("\\n" + "="*40)
    print("SISTEMA DE GESTIÓN DE EMPLEADOS")
    print("="*40)
    print("1. Agregar empleado")
    print("2. Mostrar salarios de todos")
    print("3. Mostrar información completa")
    print("4. Salir")
    print("="*40)


def leer_numero(mensaje):
    """
    Solicita al usuario un número y valida que sea correcto.

    :param mensaje: Texto que se mostrará al solicitar el dato.
    :return: Valor numérico ingresado por el usuario.
    """
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: Ingrese un número válido")


def agregar_empleado(administrador):
    """
    Crea un nuevo empleado con los datos ingresados por el usuario
    y lo agrega al administrador.

    :param administrador: Instancia de AdministradorEmpleados encargada de gestionar la lista de empleados.
    """
    print("\\n--- AGREGAR NUEVO EMPLEADO ---")
    
    nombre = input("Nombre: ")
    edad = int(leer_numero("Edad: "))
    salario_base = leer_numero("Salario base mensual: ")
    bonificaciones = leer_numero("Bonificaciones (0 si no tiene): ")
    deducciones = leer_numero("Deducciones (0 si no tiene): ")
    
    empleado = Empleado(nombre, edad, salario_base, bonificaciones, deducciones)
    administrador.agregar_empleado(empleado)


def main():
    """
    Función principal del sistema. Controla el Taller Clean Codeflujo del programa y
    gestiona las opciones del menú.
    """
    administrador = AdministradorEmpleados()
    
    while True:
        mostrar_menu()
        opcion = input("\\nSeleccione opción: ")
        
        if opcion == "1":
            agregar_empleado(administrador)
        elif opcion == "2":
            administrador.calcular_y_mostrar_salarios()
        elif opcion == "3":
            administrador.mostrar_informacion_todos()
        elif opcion == "4":
            print("\\nSaliendo del sistema...")
            break
        else:
            print("\\nOpción inválida")


if __name__ == "__main__":
    main()

class Empleado:
    """
    Representa a un empleado con su información básica y salarial.
    """
    
    def __init__(self, nombre, edad, salario_base_mensual, bonificaciones=0, deducciones=0):
        """
        Inicializa un nuevo empleado.

        :param nombre: Nombre completo del empleado.
        :param edad: Edad del empleado.
        :param salario_base_mensual: Salario base mensual.
        :param bonificaciones: Total de bonificaciones (opcional).
        :param deducciones: Total de deducciones (opcional).
        """
        self.nombre = nombre
        self.edad = edad
        self.salario_base_mensual = salario_base_mensual
        self.bonificaciones = bonificaciones
        self.deducciones = deducciones
    
    def calcular_salario_mensual(self):
        """
        Calcula el salario mensual neto (base + bonificaciones - deducciones).
        """
        return self.salario_base_mensual + self.bonificaciones - self.deducciones
    
    
    def mostrar_informacion(self):
        """
        Muestra la información completa del empleado y su salario neto.
        """
        salario = self.calcular_salario_mensual()
        print(f"\\nNombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Salario Base: ${self.salario_base_mensual:,.2f}")
        print(f"Bonificaciones: ${self.bonificaciones:,.2f}")
        print(f"Deducciones: ${self.deducciones:,.2f}")
        print(f"Salario Mensual: ${salario:,.2f}")
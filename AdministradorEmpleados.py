from Empleado import Empleado


class AdministradorEmpleados:
    '''
    Gestiona una colección de empleados y coordina sus operaciones.
    
    Aplica el Patrón Controlador (GRASP): coordina las operaciones
    sobre múltiples empleados sin exponer su implementación interna.
    '''
    
    def __init__(self):
        # Lista que almacena todos los empleados registrados
        self.empleados = []
    
    def agregar_empleado(self, empleado):
        '''
        Agrega un nuevo empleado al sistema.
        
        Parámetros:
            empleado: Instancia de la clase Empleado a registrar
        '''
        self.empleados.append(empleado)
        print(f"\\nEmpleado {empleado.nombre} agregado exitosamente")
    
    def calcular_y_mostrar_salarios(self):
        '''
        Calcula y muestra el salario mensual de todos los empleados registrados.
        Incluye el total de la nómina mensual.
        
        Aplica DRY: reutiliza el método calcular_salario_mensual() de cada empleado
        en lugar de duplicar la lógica de cálculo.
        '''
        if not self.empleados:
            print("\\nNo hay empleados registrados")
            return
        
        print("\\n" + "="*50)
        print("SALARIOS DE TODOS LOS EMPLEADOS")
        print("="*50)
        
        total = 0
        for empleado in self.empleados:
            salario = empleado.calcular_salario_mensual()
            total += salario
            print(f"{empleado.nombre}: ${salario:,.2f}")
        
        print(f"\\nTotal nómina: ${total:,.2f}")
    
    def mostrar_informacion_todos(self):
        '''
        Muestra la información detallada de todos los empleados registrados.
        
        Aplica DRY: delega la responsabilidad de mostrar información a cada
        empleado en lugar de duplicar la lógica de presentación.
        '''
        if not self.empleados:
            print("\\nNo hay empleados registrados")
            return
        
        print("\\n" + "="*50)
        print(f"INFORMACIÓN DE TODOS LOS EMPLEADOS ({len(self.empleados)})")
        print("="*50)
        
        for empleado in self.empleados:
            empleado.mostrar_informacion()


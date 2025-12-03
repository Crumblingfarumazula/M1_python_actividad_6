import csv
import os

# Configuraciones y Carga de Archivos

ARCHIVO_LOGIN = "login.csv"
ARCHIVO_USUARIOS = "usuarios.csv"
USUARIOS_HEADERS = ["nombre", "apellido", "correo"]


def verificar_archivos_existentes():
    """
    Verifica si los archivos CSV existen y los crea con sus cabeceras 
    si no existen, cumpliendo con el Requerimiento 6.
    """
    # 1. Verificar archivo de login
    if not os.path.exists(ARCHIVO_LOGIN):
        print(f"Creando archivo {ARCHIVO_LOGIN} con credenciales de ejemplo (admin/1234)...")
        with open(ARCHIVO_LOGIN, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["usuario", "contrasena"])
            writer.writerow(["admin", "1234"])
            writer.writerow(["prueba", "pass"])

    # 2. Verificar archivo de usuarios (CRUD)
    if not os.path.exists(ARCHIVO_USUARIOS):
        print(f"Creando archivo {ARCHIVO_USUARIOS} con la cabecera...")
        with open(ARCHIVO_USUARIOS, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(USUARIOS_HEADERS)


def cargar_datos_csv(nombre_archivo):
    """Carga y retorna los datos de un archivo CSV en una lista de diccionarios."""
    datos = []
    try:
        with open(nombre_archivo, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                datos.append(row)
    except FileNotFoundError:
        # Esto solo debería ocurrir si el archivo es borrado después de la verificación inicial.
        print(f"Error: El archivo {nombre_archivo} no se encuentra.")
    except Exception as e:
        print(f"Ocurrió un error al cargar {nombre_archivo}: {e}")
        
    return datos


def guardar_datos_csv(datos, nombre_archivo, fieldnames):
    """Guarda una lista de diccionarios en un archivo CSV, sobrescribiendo el contenido."""
    try:
        with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(datos)
        return True
    except Exception as e:
        print(f"Error al guardar los datos en {nombre_archivo}: {e}")
        return False


# 3. MÓDULO DE INICIO DE SESIÓN (Requerimientos 1, 2, 3)

def validar_credenciales(usuario, contrasena):
    """Busca las credenciales en login.csv para validar el acceso."""
    credenciales = cargar_datos_csv(ARCHIVO_LOGIN)
    for cred in credenciales:
        if cred.get("usuario") == usuario and cred.get("contrasena") == contrasena:
            return True
    return False


def iniciar_sesion():
    """Muestra el 'formulario' de inicio de sesión y gestiona la validación."""
    print("      INICIO DE SESIÓN DEL SISTEMA")

    # Simulación del formulario (Requerimiento 1)
    usuario = input("Usuario: ")
    contrasena = input("Contraseña: ")
    
    # Validación (Requerimiento 2 y 3)
    if validar_credenciales(usuario, contrasena):
        print("\n ¡Inicio de sesión exitoso!")
        menu_crud_usuarios()
    else:
        print("\nCredenciales incorrectas. Acceso denegado.")


# MÓDULO CRUD DE USUARIOS (Requerimiento 4 y 5)

# 5.1 Funciones de Acción del CRUD 

def crear_usuario():
    """Función para registrar un nuevo usuario (CRUD: Create)."""
    print("\n1. Crear Usuario")
    
    nombre = input("Ingrese nombre: ").strip()
    apellido = input("Ingrese apellido: ").strip()
    correo = input("Ingrese correo (será clave única): ").strip().lower()
    
    if not all([nombre, apellido, correo]):
        print("Todos los campos son obligatorios.")
        return

    datos = cargar_datos_csv(ARCHIVO_USUARIOS)
    
    # Validación de unicidad del correo
    if any(user.get("correo") == correo for user in datos):
        print(f"Error: Ya existe un usuario registrado con el correo '{correo}'.")
        return

    nuevo_usuario = {
        "nombre": nombre,
        "apellido": apellido,
        "correo": correo
    }
    
    datos.append(nuevo_usuario)
    if guardar_datos_csv(datos, ARCHIVO_USUARIOS, USUARIOS_HEADERS):
        print(f"Usuario {nombre} {apellido} creado con éxito.")

def listar_usuarios():
    """Función para mostrar todos los usuarios registrados (CRUD: Read/Listar)."""
    print("\n2. Listar Usuarios")
    datos = cargar_datos_csv(ARCHIVO_USUARIOS)
    
    if not datos:
        print("No hay usuarios registrados.")
        return
        
    print(f"| {'Nombre':<15} | {'Apellido':<15} | {'Correo':<30} |")
    print("-" * 65)
    for user in datos:
        print(f"| {user['nombre']:<15} | {user['apellido']:<15} | {user['correo']:<30} |")

def actualizar_usuario():
    """Función para modificar datos de un usuario por su correo (CRUD: Update)."""
    print("\n3. Actualizar Usuario por Correo")
    correo_clave = input("Ingrese el correo del usuario a actualizar: ").strip().lower()

    datos = cargar_datos_csv(ARCHIVO_USUARIOS)
    
    usuario_encontrado = None
    indice = -1
    for i, user in enumerate(datos):
        if user.get("correo") == correo_clave:
            usuario_encontrado = user
            indice = i
            break
    
    if not usuario_encontrado:
        print(f"Usuario con correo '{correo_clave}' no encontrado.")
        return
        
    print(f"\nEditando a {usuario_encontrado['nombre']} {usuario_encontrado['apellido']}")
    
    # Solicitar nuevos valores (permitir dejar en blanco para no modificar)
    nuevo_nombre = input(f"Nuevo nombre (actual: {usuario_encontrado['nombre']}): ").strip()
    nuevo_apellido = input(f"Nuevo apellido (actual: {usuario_encontrado['apellido']}): ").strip()
    
    # El correo no se actualiza, es la clave.

    if nuevo_nombre:
        datos[indice]["nombre"] = nuevo_nombre
    if nuevo_apellido:
        datos[indice]["apellido"] = nuevo_apellido

    if guardar_datos_csv(datos, ARCHIVO_USUARIOS, USUARIOS_HEADERS):
        print(f"Usuario con correo '{correo_clave}' actualizado con éxito.")

def eliminar_usuario():
    """Función para eliminar un usuario por su correo (CRUD: Delete)."""
    print("\n4. Eliminar Usuario por Correo")
    correo_clave = input("Ingrese el correo del usuario a eliminar: ").strip().lower()

    datos = cargar_datos_csv(ARCHIVO_USUARIOS)
    
    datos_actualizados = [user for user in datos if user.get("correo") != correo_clave]
    
    if len(datos_actualizados) == len(datos):
        print(f"Usuario con correo '{correo_clave}' no encontrado.")
        return
        
    if guardar_datos_csv(datos_actualizados, ARCHIVO_USUARIOS, USUARIOS_HEADERS):
        print(f"Usuario con correo '{correo_clave}' eliminado con éxito.")


def buscar_usuario():
    """Función para buscar y listar un usuario por su correo (CRUD: Read/Buscar)."""
    print("\n5. Buscar Usuario por Correo")
    correo_clave = input("Ingrese el correo del usuario a buscar: ").strip().lower()
    
    datos = cargar_datos_csv(ARCHIVO_USUARIOS)
    
    usuario_encontrado = None
    for user in datos:
        if user.get("correo") == correo_clave:
            usuario_encontrado = user
            break
            
    if usuario_encontrado:
        print("\nDatos del Usuario")
        print(f"Nombre: {usuario_encontrado['nombre']}")
        print(f"Apellido: {usuario_encontrado['apellido']}")
        print(f"Correo: {usuario_encontrado['correo']}")
    else:
        print(f"Usuario con correo '{correo_clave}' no encontrado.")

# 5.2 Menú CRUD

def menu_crud_usuarios():
    """Muestra el menú CRUD y maneja las opciones de gestión de usuarios."""
    while True:
        print("""
**************************************
      MENÚ DE GESTIÓN DE USUARIOS
**************************************
1. Crear usuario
2. Listar usuarios
3. Actualizar usuario por correo
4. Eliminar usuario por correo
5. Buscar usuario por correo
6. Cerrar Sesión
""")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            listar_usuarios()
        elif opcion == "3":
            actualizar_usuario()
        elif opcion == "4":
            eliminar_usuario()
        elif opcion == "5":
            buscar_usuario()
        elif opcion == "6":
            print("\nCerrando sesión. Volviendo a la pantalla de inicio.")
            break
        else:
            print("⚠ Opción no válida. Por favor, intente de nuevo.")



# 6. PUNTO DE ENTRADA DEL PROGRAMA


if __name__ == "__main__":
    verificar_archivos_existentes() # Asegura que los CSV existan (Requerimiento 6)
    iniciar_sesion() # Ejecuta el flujo principal del programa
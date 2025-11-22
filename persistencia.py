import csv
import os

# --- CONSTANTES GLOBALES ---
ARCHIVO_LOGIN = 'login.csv'
ARCHIVO_USUARIOS = 'usuarios.csv'
CAMPOS_USUARIOS = ['id', 'nombre', 'apellido', 'correo']
CAMPOS_LOGIN = ['usuario', 'contrasena']

def inicializar_archivos():
    """Crea los archivos CSV si no existen y añade credenciales por defecto."""
    
    # Inicializar login.csv
    if not os.path.exists(ARCHIVO_LOGIN):
        with open(ARCHIVO_LOGIN, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=CAMPOS_LOGIN)
            writer.writeheader()
            writer.writerow({'usuario': 'admin', 'contrasena': '1234'}) # Credenciales por defecto
        print(f"Archivo '{ARCHIVO_LOGIN}' creado (admin/1234).")

    # Inicializar usuarios.csv
    if not os.path.exists(ARCHIVO_USUARIOS):
        with open(ARCHIVO_USUARIOS, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=CAMPOS_USUARIOS)
            writer.writeheader()
        print(f"Archivo '{ARCHIVO_USUARIOS}' creado.")

def cargar_datos(nombre_archivo):
    """Carga todos los registros de un archivo CSV a una lista de diccionarios."""
    if not os.path.exists(nombre_archivo):
        return []
    try:
        with open(nombre_archivo, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            return list(reader)
    except Exception as e:
        print(f"Error al cargar {nombre_archivo}: {e}")
        return []

def guardar_datos(datos, nombre_archivo, campos):
    """Guarda una lista de diccionarios a un archivo CSV."""
    try:
        with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=campos)
            writer.writeheader()
            writer.writerows(datos)
        return True
    except Exception as e:
        print(f"Error al guardar {nombre_archivo}: {e}")
        return False
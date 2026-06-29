import sqlite3
import hashlib
import os

# Definimos el nombre de la base de datos respetando el formato del equipo
DB_NAME = "database/prociegos_eduardo_angela_daniel.db"

def init_db():
    """Inicializa la base de datos y crea la tabla de usuarios si no existe."""
    os.makedirs("database", exist_ok=True)
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            xp INTEGER DEFAULT 0,
            gemas INTEGER DEFAULT 0,
            progreso_bioma INTEGER DEFAULT 1
        )
    ''')
    
    conn.commit()
    conn.close()
    print("[DB-SETUP] Base de datos inicializada correctamente.")

def _hash_password(password):
    """Encripta la contraseña usando SHA-256 (Nativo de Python, 100% compatible con Android)."""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def registrar_usuario(username, password):
    """Intenta registrar un nuevo usuario en el sistema."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO usuarios (username, password_hash) 
            VALUES (?, ?)
        ''', (username, _hash_password(password)))
        conn.commit()
        exito = True
        mensaje = "Usuario registrado exitosamente."
    except sqlite3.IntegrityError:
        exito = False
        mensaje = "El nombre de usuario ya está en uso."
    finally:
        conn.close()
        
    return exito, mensaje

def verificar_login(username, password):
    """Verifica las credenciales y devuelve los datos del usuario."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, username, xp, gemas, progreso_bioma 
        FROM usuarios 
        WHERE username = ? AND password_hash = ?
    ''', (username, _hash_password(password)))
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        user_data = {
            "id": user[0],
            "username": user[1],
            "xp": user[2],
            "gemas": user[3],
            "progreso_bioma": user[4]
        }
        return True, user_data
    else:
        return False, None
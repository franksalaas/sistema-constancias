import sqlite3
import os


# ==========================================
# CONFIGURACIÓN
# ==========================================

BASE_DATOS = "constancias.db"


# ==========================================
# CREAR BASE DE DATOS
# ==========================================

def crear_base_datos():

    conexion = sqlite3.connect(BASE_DATOS)

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS constancias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT UNIQUE NOT NULL,
            docente TEXT NOT NULL,
            escuela TEXT NOT NULL,
            semestre TEXT NOT NULL,
            fecha TEXT NOT NULL,
            archivo TEXT NOT NULL
        )
    """)

    conexion.commit()

    conexion.close()


# ==========================================
# REGISTRAR CONSTANCIA
# ==========================================

def registrar_constancia(
    codigo,
    docente,
    escuela,
    semestre,
    fecha,
    archivo
):

    conexion = sqlite3.connect(BASE_DATOS)

    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO constancias
        (
            codigo,
            docente,
            escuela,
            semestre,
            fecha,
            archivo
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        codigo,
        docente,
        escuela,
        semestre,
        fecha,
        archivo
    ))

    conexion.commit()

    conexion.close()


# ==========================================
# OBTENER TODAS LAS CONSTANCIAS
# ==========================================

def obtener_constancias():

    conexion = sqlite3.connect(BASE_DATOS)

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            codigo,
            docente,
            escuela,
            semestre,
            fecha,
            archivo
        FROM constancias
        ORDER BY id DESC
    """)

    resultados = cursor.fetchall()

    conexion.close()

    return resultados


# ==========================================
# BUSCAR CONSTANCIA POR CÓDIGO
# ==========================================

def buscar_constancia(codigo):

    conexion = sqlite3.connect(BASE_DATOS)

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            codigo,
            docente,
            escuela,
            semestre,
            fecha,
            archivo
        FROM constancias
        WHERE codigo = ?
    """, (codigo,))

    resultado = cursor.fetchone()

    conexion.close()

    return resultado


# ==========================================
# CREAR BASE DE DATOS AL INICIAR
# ==========================================

crear_base_datos()
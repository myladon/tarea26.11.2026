"""Registro e inicio de sesión con contraseñas protegidas (hash scrypt + sal única por usuario).

Las contraseñas NUNCA se guardan: solo su hash, que no se puede revertir. Para comprobar un
inicio de sesión se calcula el hash de lo que escribió la persona y se compara con el guardado.
"""

import getpass
import hashlib
import hmac
import json
import os
import re
import secrets
import tempfile
import time
from pathlib import Path

ARCHIVO_USUARIOS = Path(__file__).with_name("usuarios.json")

# Parámetros de scrypt (se guardan junto a cada usuario, así se pueden subir más adelante)
SCRYPT_N = 2 ** 14
SCRYPT_R = 8
SCRYPT_P = 1
LARGO_HASH = 32

MAX_INTENTOS = 5
SEGUNDOS_BLOQUEO = 60
LARGO_MINIMO_PASSWORD = 8

PATRON_USUARIO = re.compile(r"^[a-z0-9_.-]{3,30}$")


class ErrorAutenticacion(Exception):
    """Error de registro o de inicio de sesión."""


# Intentos fallidos, solo en memoria: {usuario: (cantidad_de_fallos, bloqueado_hasta)}
_intentos = {}


def _calcular_hash(password, sal, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P):
    return hashlib.scrypt(password.encode("utf-8"), salt=sal, n=n, r=r, p=p, dklen=LARGO_HASH)


# Sal falsa: sirve para gastar el mismo tiempo cuando el usuario no existe
_SAL_FALSA = secrets.token_bytes(16)


# ---------- almacenamiento ----------

def _cargar_usuarios():
    if not ARCHIVO_USUARIOS.exists():
        return {}
    try:
        with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        raise ErrorAutenticacion(f"No se pudo leer la base de usuarios: {e}")


def _guardar_usuarios(usuarios):
    """Escribe en un archivo temporal y lo reemplaza, para no dejar el JSON a medias."""
    fd, ruta_tmp = tempfile.mkstemp(dir=ARCHIVO_USUARIOS.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(usuarios, f, indent=2)
        os.replace(ruta_tmp, ARCHIVO_USUARIOS)
    except Exception:
        if os.path.exists(ruta_tmp):
            os.remove(ruta_tmp)
        raise


# ---------- bloqueo por intentos fallidos ----------

def _revisar_bloqueo(usuario):
    estado = _intentos.get(usuario)
    if estado and estado[1] > time.monotonic():
        restante = int(estado[1] - time.monotonic()) + 1
        raise ErrorAutenticacion(f"Demasiados intentos fallidos. Espere {restante} s")


def _registrar_fallo(usuario):
    cantidad = _intentos.get(usuario, (0, 0))[0] + 1
    if cantidad >= MAX_INTENTOS:
        _intentos[usuario] = (0, time.monotonic() + SEGUNDOS_BLOQUEO)
    else:
        _intentos[usuario] = (cantidad, 0)


# ---------- operaciones públicas ----------

def registrar_usuario(usuario, password):
    usuario = usuario.strip().lower()

    if not PATRON_USUARIO.match(usuario):
        raise ErrorAutenticacion(
            "El usuario debe tener entre 3 y 30 caracteres: letras, números, '.', '_' o '-'"
        )
    if len(password) < LARGO_MINIMO_PASSWORD:
        raise ErrorAutenticacion(
            f"La contraseña debe tener al menos {LARGO_MINIMO_PASSWORD} caracteres"
        )
    if password.lower() == usuario:
        raise ErrorAutenticacion("La contraseña no puede ser igual al usuario")

    usuarios = _cargar_usuarios()
    if usuario in usuarios:
        raise ErrorAutenticacion("Ese usuario ya existe")

    sal = secrets.token_bytes(16)
    usuarios[usuario] = {
        "sal": sal.hex(),
        "hash": _calcular_hash(password, sal).hex(),
        "n": SCRYPT_N,
        "r": SCRYPT_R,
        "p": SCRYPT_P,
    }
    _guardar_usuarios(usuarios)


def iniciar_sesion(usuario, password):
    """Devuelve el nombre de usuario normalizado, o lanza ErrorAutenticacion."""
    usuario = usuario.strip().lower()
    _revisar_bloqueo(usuario)

    datos = _cargar_usuarios().get(usuario)
    if datos is None:
        # Mismo trabajo que una comprobación real: el tiempo no revela si el usuario existe
        _calcular_hash(password, _SAL_FALSA)
        valido = False
    else:
        calculado = _calcular_hash(
            password, bytes.fromhex(datos["sal"]), datos["n"], datos["r"], datos["p"]
        )
        valido = hmac.compare_digest(calculado, bytes.fromhex(datos["hash"]))

    if not valido:
        _registrar_fallo(usuario)
        # Mismo mensaje para "no existe" y "contraseña mala"
        raise ErrorAutenticacion("Usuario o contraseña incorrectos")

    _intentos.pop(usuario, None)
    return usuario


# ---------- interfaz de consola ----------

def menu_acceso(permitir_registro=True):
    """Muestra el menú de acceso. Devuelve el usuario que inició sesión, o None si elige salir.

    Con permitir_registro=False el menú no ofrece crear cuentas: solo iniciar sesión o salir.
    """
    while True:
        print("\n=== Acceso ===")
        print("1. Iniciar sesión")
        if permitir_registro:
            print("2. Crear cuenta")
            print("3. Salir")
            opcion_salir = "3"
        else:
            print("2. Salir")
            opcion_salir = "2"
        opcion = input("Elija una opción: ").strip()

        try:
            if opcion == "1":
                usuario = input("Usuario: ")
                password = getpass.getpass("Contraseña: ")
                usuario = iniciar_sesion(usuario, password)
                print(f"Bienvenido, {usuario}")
                return usuario

            elif opcion == "2" and permitir_registro:
                usuario = input("Nuevo usuario: ")
                password = getpass.getpass(
                    f"Contraseña (mínimo {LARGO_MINIMO_PASSWORD} caracteres): "
                )
                if getpass.getpass("Repita la contraseña: ") != password:
                    raise ErrorAutenticacion("Las contraseñas no coinciden")
                registrar_usuario(usuario, password)
                print("Cuenta creada. Ahora inicie sesión.")

            elif opcion == opcion_salir:
                return None

            else:
                print("Opción inválida")

        except ErrorAutenticacion as e:
            print("Error:", e)

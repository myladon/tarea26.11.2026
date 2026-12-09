"""Crea cuentas de usuario para main.py. Es lo único que hace este programa.

Las contraseñas NUNCA se guardan: solo su hash scrypt con una sal única por usuario.
Los usuarios se guardan en usuarios.json, junto a este archivo (el mismo que lee main.py).

Uso:  python crear_usuario.py
"""

import getpass
import hashlib
import json
import os
import re
import secrets
import tempfile
from pathlib import Path

ARCHIVO_USUARIOS = Path(__file__).with_name("usuarios.json")

# Parámetros de scrypt. main.py lee n, r y p de cada usuario guardado, pero
# LARGO_HASH debe ser el mismo en los dos archivos.
SCRYPT_N = 2 ** 14
SCRYPT_R = 8
SCRYPT_P = 1
LARGO_HASH = 32

LARGO_MINIMO_PASSWORD = 8

PATRON_USUARIO = re.compile(r"^[a-z0-9_.-]{3,30}$")


class ErrorUsuario(Exception):
    """Error al crear un usuario."""


def _calcular_hash(password, sal):
    return hashlib.scrypt(
        password.encode("utf-8"),
        salt=sal,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=LARGO_HASH
    )


# ---------- almacenamiento ----------

def _cargar_usuarios():
    if not ARCHIVO_USUARIOS.exists():
        return {}
    try:
        with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        raise ErrorUsuario(f"No se pudo leer la base de usuarios: {e}")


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


# ---------- creación de usuarios ----------

def registrar_usuario(usuario, password):
    usuario = usuario.strip().lower()

    if not PATRON_USUARIO.match(usuario):
        raise ErrorUsuario(
            "El usuario debe tener entre 3 y 30 caracteres: letras, números, '.', '_' o '-'"
        )
    if len(password) < LARGO_MINIMO_PASSWORD:
        raise ErrorUsuario(
            f"La contraseña debe tener al menos {LARGO_MINIMO_PASSWORD} caracteres"
        )
    if password.lower() == usuario:
        raise ErrorUsuario("La contraseña no puede ser igual al usuario")

    usuarios = _cargar_usuarios()
    if usuario in usuarios:
        raise ErrorUsuario("Ese usuario ya existe")

    sal = secrets.token_bytes(16)
    usuarios[usuario] = {
        "sal": sal.hex(),
        "hash": _calcular_hash(password, sal).hex(),
        "n": SCRYPT_N,
        "r": SCRYPT_R,
        "p": SCRYPT_P,
    }
    _guardar_usuarios(usuarios)

    return usuario


# ---------- interfaz de consola ----------

def main():
    print("=== Crear usuarios ===")

    try:
        while True:
            usuario = input("\nNuevo usuario (Enter para terminar): ")

            if not usuario.strip():
                break

            try:
                password = getpass.getpass(
                    f"Contraseña (mínimo {LARGO_MINIMO_PASSWORD} caracteres): "
                )

                if getpass.getpass("Repita la contraseña: ") != password:
                    raise ErrorUsuario("Las contraseñas no coinciden")

                creado = registrar_usuario(usuario, password)
                print(f"Usuario '{creado}' creado correctamente.")

            except ErrorUsuario as e:
                print("Error:", e)

    except KeyboardInterrupt:
        print("\nCancelado")
        return

    print("Listo.")


if __name__ == "__main__":
    main()

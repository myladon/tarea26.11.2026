import getpass
import hashlib
import hmac
import json
import os
import re
import secrets
import tempfile
import time
from datetime import date, datetime
from pathlib import Path

import oracledb
import requests
from dotenv import load_dotenv


load_dotenv()


# =========================================================
# CLASES
# =========================================================

class Empleado:
    def __init__(
        self,
        nombre: str,
        apellido: str,
        idEmpleado: str,
        correoElectronico: str,
        Access_Empleado: str,
        fechainiciocontrato: date,
        ultimoAcesso: datetime
    ):
        self.nombre = nombre
        self.apellido = apellido
        self.idEmpleado = idEmpleado
        self.Access_Empleado = Access_Empleado
        self.CorreoElectronico = correoElectronico
        self.FechaInicioContrato = fechainiciocontrato
        self.ultimoAcesso = ultimoAcesso

    # Getters

    def get_nombre(self) -> str:
        return self.nombre

    def get_apellido(self) -> str:
        return self.apellido

    def get_idEmpleado(self) -> str:
        return self.idEmpleado

    def get_correoElectronico(self) -> str:
        return self.CorreoElectronico

    def get_Access_Empleado(self) -> str:
        return self.Access_Empleado

    def get_FechaInicioContrato(self) -> date:
        return self.FechaInicioContrato

    def get_ultimoAcesso(self) -> datetime:
        return self.ultimoAcesso

    # Setters

    def set_nombre(self, nombre: str) -> None:
        self.nombre = nombre

    def set_apellido(self, apellido: str) -> None:
        self.apellido = apellido

    def set_idEmpleado(self, idEmpleado: str) -> None:
        self.idEmpleado = idEmpleado

    def set_correoElectronico(
        self,
        correoElectronico: str
    ) -> None:
        self.CorreoElectronico = correoElectronico

    def set_Access_Empleado(
        self,
        Access_Empleado: str
    ) -> None:
        self.Access_Empleado = Access_Empleado

    def set_FechaInicioContrato(
        self,
        fechainiciocontrato: date
    ) -> None:
        self.FechaInicioContrato = fechainiciocontrato

    def set_ultimoAcesso(
        self,
        ultimoAcesso: datetime
    ) -> None:
        self.ultimoAcesso = ultimoAcesso


class Admin(Empleado):
    def __init__(
        self,
        nombre: str,
        apellido: str,
        idEmpleado: str,
        correoElectronico: str,
        Access_Empleado: str,
        fechainiciocontrato: date,
        ultimoAcesso: datetime,
        PermisoAdministrar: bool
    ):
        super().__init__(
            nombre,
            apellido,
            idEmpleado,
            correoElectronico,
            Access_Empleado,
            fechainiciocontrato,
            ultimoAcesso
        )

        self.PermisoAdministrar = PermisoAdministrar

    def get_PermisoAdministrar(self) -> bool:
        return self.PermisoAdministrar

    def set_PermisoAdministrar(
        self,
        PermisoAdministrar: bool
    ) -> None:
        self.PermisoAdministrar = PermisoAdministrar


class TrabajadorDDHH(Empleado):
    def __init__(
        self,
        nombre: str,
        apellido: str,
        idEmpleado: str,
        correoElectronico: str,
        Access_Empleado: str,
        fechainiciocontrato: date,
        ultimoAcesso: datetime,
        departamentoAsignado: str
    ):
        super().__init__(
            nombre,
            apellido,
            idEmpleado,
            correoElectronico,
            Access_Empleado,
            fechainiciocontrato,
            ultimoAcesso
        )

        self.departamentoAsignado = departamentoAsignado

    def get_departamentoAsignado(self) -> str:
        return self.departamentoAsignado

    def set_departamentoAsignado(
        self,
        departamentoAsignado: str
    ) -> None:
        self.departamentoAsignado = departamentoAsignado


class Departamento:
    def __init__(
        self,
        nombredept: str,
        idDepartamento: str
    ):
        self.idDepartamento = idDepartamento
        self.nombredept = nombredept

    # Getters

    def get_idDepartamento(self) -> str:
        return self.idDepartamento

    def get_nombredept(self) -> str:
        return self.nombredept

    # Setters

    def set_idDepartamento(
        self,
        idDepartamento: str
    ) -> None:
        self.idDepartamento = idDepartamento

    def set_nombredept(
        self,
        nombredept: str
    ) -> None:
        self.nombredept = nombredept


class Projecto:
    def __init__(
        self,
        idProyecto: str,
        nombreProyecto: str,
        descripcion: str,
        projectolocation: str,
        precioUSD: int,
        fechaInicio: date,
        fechaFin: date | None,
        activo: str
    ):
        self.idProyecto = idProyecto
        self.nombreProyecto = nombreProyecto
        self.descripcion = descripcion
        self.projectolocation = projectolocation
        self.precioUSD = precioUSD
        self.fechaInicio = fechaInicio
        self.fechaFin = fechaFin
        self.activo = activo

    # Getters

    def get_idProyecto(self) -> str:
        return self.idProyecto

    def get_nombreProyecto(self) -> str:
        return self.nombreProyecto

    def get_descripcion(self) -> str:
        return self.descripcion

    def get_projectolocation(self) -> str:
        return self.projectolocation

    def get_precioUSD(self) -> int:
        return self.precioUSD

    def get_fechaInicio(self) -> date:
        return self.fechaInicio

    def get_fechaFin(self) -> date | None:
        return self.fechaFin

    def get_activo(self) -> str:
        return self.activo

    # Setters

    def set_idProyecto(
        self,
        idProyecto: str
    ) -> None:
        self.idProyecto = idProyecto

    def set_nombreProyecto(
        self,
        nombreProyecto: str
    ) -> None:
        self.nombreProyecto = nombreProyecto

    def set_descripcion(
        self,
        descripcion: str
    ) -> None:
        self.descripcion = descripcion

    def set_projectolocation(
        self,
        projectolocation: str
    ) -> None:
        self.projectolocation = projectolocation

    def set_precioUSD(
        self,
        precioUSD: int
    ) -> None:
        self.precioUSD = precioUSD

    def set_fechaInicio(
        self,
        fechaInicio: date
    ) -> None:
        self.fechaInicio = fechaInicio

    def set_fechaFin(
        self,
        fechaFin: date | None
    ) -> None:
        self.fechaFin = fechaFin

    def set_activo(
        self,
        activo: str
    ) -> None:
        self.activo = activo


# =========================================================
# CONEXIÓN A ORACLE
# =========================================================

class Database:
    def __init__(
        self,
        user: str,
        password: str,
        dsn: str
    ):
        self.user = user
        self.password = password
        self.dsn = dsn

    # Getters

    def get_user(self) -> str:
        return self.user

    def get_password(self) -> str:
        return self.password

    def get_dsn(self) -> str:
        return self.dsn

    # Setters

    def set_user(self, user: str) -> None:
        self.user = user

    def set_password(self, password: str) -> None:
        self.password = password

    def set_dsn(self, dsn: str) -> None:
        self.dsn = dsn

    def get_connection(self):
        return oracledb.connect(
            user=self.user,
            password=self.password,
            dsn=self.dsn
        )


# =========================================================
# FUNCIONES CREATE
# =========================================================

def create_new_empleado(
    db: Database,
    empleado: Empleado
) -> None:

    query = """
        INSERT INTO empleado (
            nombre,
            apellido,
            idEmpleado,
            correoElectronico,
            Access_Empleado,
            fechainiciocontrato,
            ultimoAcesso
        )
        VALUES (
            :nombre,
            :apellido,
            :idEmpleado,
            :correoElectronico,
            :Access_Empleado,
            :fechainiciocontrato,
            :ultimoAcesso
        )
    """

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            query,
            nombre=empleado.get_nombre(),
            apellido=empleado.get_apellido(),
            idEmpleado=empleado.get_idEmpleado(),
            correoElectronico=empleado.get_correoElectronico(),
            Access_Empleado=empleado.get_Access_Empleado(),
            fechainiciocontrato=(
                empleado.get_FechaInicioContrato()
            ),
            ultimoAcesso=empleado.get_ultimoAcesso()
        )

        connection.commit()
        print("Empleado creado correctamente.")

    except oracledb.Error as error:
        if connection is not None:
            connection.rollback()

        print(f"Error al crear empleado: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def create_new_admin(
    db: Database,
    admin: Admin
) -> None:

    empleado_query = """
        INSERT INTO empleado (
            nombre,
            apellido,
            idEmpleado,
            correoElectronico,
            Access_Empleado,
            fechainiciocontrato,
            ultimoAcesso
        )
        VALUES (
            :nombre,
            :apellido,
            :idEmpleado,
            :correoElectronico,
            :Access_Empleado,
            :fechainiciocontrato,
            :ultimoAcesso
        )
    """

    admin_query = """
        INSERT INTO admin (
            idEmpleado,
            PermisoAdministrar
        )
        VALUES (
            :idEmpleado,
            :PermisoAdministrar
        )
    """

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            empleado_query,
            nombre=admin.get_nombre(),
            apellido=admin.get_apellido(),
            idEmpleado=admin.get_idEmpleado(),
            correoElectronico=admin.get_correoElectronico(),
            Access_Empleado=admin.get_Access_Empleado(),
            fechainiciocontrato=(
                admin.get_FechaInicioContrato()
            ),
            ultimoAcesso=admin.get_ultimoAcesso()
        )

        cursor.execute(
            admin_query,
            idEmpleado=admin.get_idEmpleado(),
            PermisoAdministrar=(
                1 if admin.get_PermisoAdministrar() else 0
            )
        )

        connection.commit()
        print("Administrador creado correctamente.")

    except oracledb.Error as error:
        if connection is not None:
            connection.rollback()

        print(f"Error al crear administrador: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def create_new_trabajador_ddhh(
    db: Database,
    trabajador: TrabajadorDDHH
) -> None:

    empleado_query = """
        INSERT INTO empleado (
            nombre,
            apellido,
            idEmpleado,
            correoElectronico,
            Access_Empleado,
            fechainiciocontrato,
            ultimoAcesso
        )
        VALUES (
            :nombre,
            :apellido,
            :idEmpleado,
            :correoElectronico,
            :Access_Empleado,
            :fechainiciocontrato,
            :ultimoAcesso
        )
    """

    trabajador_query = """
        INSERT INTO trabajador_ddhh (
            idEmpleado,
            departamentoAsignado
        )
        VALUES (
            :idEmpleado,
            :departamentoAsignado
        )
    """

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            empleado_query,
            nombre=trabajador.get_nombre(),
            apellido=trabajador.get_apellido(),
            idEmpleado=trabajador.get_idEmpleado(),
            correoElectronico=(
                trabajador.get_correoElectronico()
            ),
            Access_Empleado=(
                trabajador.get_Access_Empleado()
            ),
            fechainiciocontrato=(
                trabajador.get_FechaInicioContrato()
            ),
            ultimoAcesso=trabajador.get_ultimoAcesso()
        )

        cursor.execute(
            trabajador_query,
            idEmpleado=trabajador.get_idEmpleado(),
            departamentoAsignado=(
                trabajador.get_departamentoAsignado()
            )
        )

        connection.commit()
        print("Trabajador de DDHH creado correctamente.")

    except oracledb.Error as error:
        if connection is not None:
            connection.rollback()

        print(f"Error al crear trabajador de DDHH: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def create_new_departamento(
    db: Database,
    departamento: Departamento
) -> None:

    query = """
        INSERT INTO departamento (
            idDepartamento,
            nombredept
        )
        VALUES (
            :idDepartamento,
            :nombredept
        )
    """

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            query,
            idDepartamento=departamento.get_idDepartamento(),
            nombredept=departamento.get_nombredept()
        )

        connection.commit()
        print("Departamento creado correctamente.")

    except oracledb.Error as error:
        if connection is not None:
            connection.rollback()

        print(f"Error al crear departamento: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def create_new_projecto(
    db: Database,
    projecto: Projecto
) -> None:

    query = """
        INSERT INTO projecto (
            idProyecto,
            nombreProyecto,
            descripcion,
            projectolocation,
            precioUSD,
            fechaInicio,
            fechaFin,
            activo
        )
        VALUES (
            :idProyecto,
            :nombreProyecto,
            :descripcion,
            :projectolocation,
            :precioUSD,
            :fechaInicio,
            :fechaFin,
            :activo
        )
    """

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()

        cursor.execute(
            query,
            idProyecto=projecto.get_idProyecto(),
            nombreProyecto=projecto.get_nombreProyecto(),
            descripcion=projecto.get_descripcion(),
            projectolocation=projecto.get_projectolocation(),
            precioUSD=projecto.get_precioUSD(),
            fechaInicio=projecto.get_fechaInicio(),
            fechaFin=projecto.get_fechaFin(),
            activo=projecto.get_activo()
        )

        connection.commit()
        print("Projecto creado correctamente.")

    except oracledb.Error as error:
        if connection is not None:
            connection.rollback()

        print(f"Error al crear projecto: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# =========================================================
# FUNCIONES READ (MOSTRAR TABLAS)
# =========================================================

# Los nombres de tabla no se pueden pasar como parámetros en SQL,
# por eso se validan contra esta lista fija antes de armar el SELECT.
TABLAS = [
    "empleado",
    "admin",
    "trabajador_ddhh",
    "departamento",
    "projecto"
]


def mostrar_tabla(db: Database, tabla: str) -> None:
    if tabla not in TABLAS:
        raise ValueError(f"Tabla no permitida: {tabla}")

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()

        cursor.execute(f"SELECT * FROM {tabla}")

        columnas = [col[0] for col in cursor.description]
        filas = cursor.fetchall()

    except oracledb.Error as error:
        print(f"Error al leer la tabla {tabla}: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

    print(f"\n=== {tabla.upper()} ({len(filas)} filas) ===")

    if not filas:
        print("(sin datos)")
        return

    # Convertir todo a texto y calcular el ancho de cada columna
    texto = [
        ["NULL" if v is None else str(v) for v in fila]
        for fila in filas
    ]
    anchos = [
        max(len(columnas[i]), *(len(f[i]) for f in texto))
        for i in range(len(columnas))
    ]

    encabezado = " | ".join(
        col.ljust(anchos[i]) for i, col in enumerate(columnas)
    )
    print(encabezado)
    print("-+-".join("-" * ancho for ancho in anchos))

    for fila in texto:
        print(
            " | ".join(
                valor.ljust(anchos[i])
                for i, valor in enumerate(fila)
            )
        )


def mostrar_todas_las_tablas(db: Database) -> None:
    for tabla in TABLAS:
        try:
            mostrar_tabla(db, tabla)
        except oracledb.Error:
            # El error ya se imprimió; seguimos con la siguiente tabla
            continue


# =========================================================
# CLIENTES DE API (CLIMA Y MONEDAS)
# =========================================================

class APIClima:
    def __init__(self, token):
        self.__base_url = "https://api.weatherapi.com/v1/current.json"
        self.__token = token

    def obtener_clima(self, location: str):
        payload = {"q": location, "lang": "es", "key": self.__token}
        response = requests.get(
            url=self.__base_url,
            params=payload,
            timeout=10
        )
        data = response.json()

        # WeatherAPI devuelve la clave "error" para ubicaciones inválidas, key incorrecta, etc.
        if "error" in data:
            return {"error": data["error"]["message"]}

        return {
            "ubicacion": f"{data['location']['name']}, {data['location']['country']}",
            "condicion": data["current"]["condition"]["text"],
            "temp_c": data["current"]["temp_c"],
            "sensacion_c": data["current"]["feelslike_c"],
            "prob_lluvia": data["current"].get("chance_of_rain"),
        }


class APICurrency:
    """Cliente para currencyapi.net (API v2)."""

    def __init__(self, token):
        self.__base_url = "https://currencyapi.net/api/v2/rates"
        self.__token = token

    def obtener_tasas(self, base_currency: str):
        payload = {
            "key": self.__token,  # currencyapi.net recibe la key como parametro "key"
            "base": base_currency.upper(),
            "output": "JSON",
        }
        response = requests.get(
            url=self.__base_url,
            params=payload,
            timeout=10
        )
        data = response.json()
        return data


# =========================================================
# LEER PROYECTOS DESDE LA BASE DE DATOS
# =========================================================

def _a_fecha(valor) -> date | None:
    """Oracle DATE llega como datetime; las clases usan date."""
    if isinstance(valor, datetime):
        return valor.date()

    return valor


def obtener_projectos(db: Database) -> list[Projecto]:
    query = """
        SELECT
            idProyecto,
            nombreProyecto,
            descripcion,
            projectolocation,
            precioUSD,
            fechaInicio,
            fechaFin,
            activo
        FROM projecto
        ORDER BY idProyecto
    """

    connection = None
    cursor = None

    try:
        connection = db.get_connection()
        cursor = connection.cursor()
        cursor.execute(query)
        filas = cursor.fetchall()

    except oracledb.Error as error:
        print(f"Error al leer los proyectos: {error}")
        raise

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

    return [
        Projecto(
            idProyecto=fila[0],
            nombreProyecto=fila[1],
            descripcion=fila[2],
            projectolocation=fila[3],
            precioUSD=fila[4],
            fechaInicio=_a_fecha(fila[5]),
            fechaFin=_a_fecha(fila[6]),
            activo=fila[7]
        )
        for fila in filas
    ]


# =========================================================
# CONFIGURACIÓN (BASE DE DATOS Y APIS)
# =========================================================

database = Database(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=os.getenv("ORACLE_DSN")
)

WEATHER_TOKEN = os.getenv("WEATHERAPI")
CURRENCY_TOKEN = os.getenv("token_currency_api")

api_clima = APIClima(token=WEATHER_TOKEN)
api_currency = APICurrency(token=CURRENCY_TOKEN)


# =========================================================
# AUTENTICACIÓN DE USUARIOS
# =========================================================
# Registro e inicio de sesión con contraseñas protegidas (hash scrypt + sal única
# por usuario). Las contraseñas NUNCA se guardan: solo su hash, que no se puede
# revertir. Los usuarios se guardan en usuarios.json, junto a este archivo.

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


def hay_usuarios() -> bool:
    """True si ya existe al menos una cuenta registrada."""
    return bool(_cargar_usuarios())


def crear_usuario_menu() -> None:
    """Crea una cuenta nueva desde dentro del programa (requiere sesión iniciada)."""
    print("\n--- Nuevo usuario ---")

    try:
        usuario = input("Nuevo usuario: ")
        password = getpass.getpass(
            f"Contraseña (mínimo {LARGO_MINIMO_PASSWORD} caracteres): "
        )

        if getpass.getpass("Repita la contraseña: ") != password:
            raise ErrorAutenticacion("Las contraseñas no coinciden")

        registrar_usuario(usuario, password)
        print(f"Usuario '{usuario.strip().lower()}' creado correctamente.")

    except ErrorAutenticacion as error:
        print("Error:", error)


# =========================================================
# ENTRADA DE DATOS (INPUT DEL USUARIO)
# =========================================================

def pedir_texto(mensaje: str, obligatorio: bool = True) -> str:
    while True:
        valor = input(f"{mensaje}: ").strip()

        if valor or not obligatorio:
            return valor

        print("Este campo es obligatorio.")


def pedir_entero(mensaje: str) -> int:
    while True:
        valor = input(f"{mensaje}: ").strip()

        try:
            return int(valor)
        except ValueError:
            print("Ingrese un número entero válido.")


def pedir_fecha(mensaje: str, opcional: bool = False) -> date | None:
    sufijo = " (AAAA-MM-DD)"
    if opcional:
        sufijo = " (AAAA-MM-DD, Enter para dejar vacío)"

    while True:
        valor = input(f"{mensaje}{sufijo}: ").strip()

        if not valor and opcional:
            return None

        try:
            return datetime.strptime(valor, "%Y-%m-%d").date()
        except ValueError:
            print("Formato inválido. Ejemplo: 2026-11-11")


def pedir_fecha_hora(mensaje: str) -> datetime:
    while True:
        valor = input(
            f"{mensaje} (AAAA-MM-DD HH:MM, Enter para ahora): "
        ).strip()

        if not valor:
            return datetime.now().replace(microsecond=0)

        try:
            return datetime.strptime(valor, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Formato inválido. Ejemplo: 2026-11-11 09:30")


def pedir_si_no(mensaje: str) -> bool:
    while True:
        valor = input(f"{mensaje} (s/n): ").strip().lower()

        if valor in ("s", "si", "sí"):
            return True

        if valor in ("n", "no"):
            return False

        print("Responda 's' o 'n'.")


def pedir_datos_empleado() -> dict:
    """Pide los campos comunes de Empleado, Admin y TrabajadorDDHH."""
    return {
        "nombre": pedir_texto("Nombre"),
        "apellido": pedir_texto("Apellido"),
        "idEmpleado": pedir_texto("ID de empleado (ej. EMP001)"),
        "correoElectronico": pedir_texto("Correo electrónico"),
        "Access_Empleado": pedir_texto(
            "Nivel de acceso (ej. EMPLEADO, ADMIN, DDHH)"
        ).upper(),
        "fechainiciocontrato": pedir_fecha("Fecha de inicio de contrato"),
        "ultimoAcesso": pedir_fecha_hora("Último acceso")
    }


# =========================================================
# MENÚS
# =========================================================

def insertar_empleado() -> None:
    print("\n--- Nuevo empleado ---")
    datos = pedir_datos_empleado()
    create_new_empleado(database, Empleado(**datos))


def insertar_admin() -> None:
    print("\n--- Nuevo administrador ---")
    datos = pedir_datos_empleado()
    permiso = pedir_si_no("¿Tiene permiso para administrar?")
    create_new_admin(
        database,
        Admin(**datos, PermisoAdministrar=permiso)
    )


def insertar_trabajador_ddhh() -> None:
    print("\n--- Nuevo trabajador de DDHH ---")
    datos = pedir_datos_empleado()
    departamento = pedir_texto("ID del departamento asignado (ej. DEP001)")
    create_new_trabajador_ddhh(
        database,
        TrabajadorDDHH(**datos, departamentoAsignado=departamento)
    )


def insertar_departamento() -> None:
    print("\n--- Nuevo departamento ---")
    id_departamento = pedir_texto("ID del departamento (ej. DEP001)")
    nombre = pedir_texto("Nombre del departamento")
    create_new_departamento(
        database,
        Departamento(nombredept=nombre, idDepartamento=id_departamento)
    )


def insertar_projecto() -> None:
    print("\n--- Nuevo proyecto ---")
    id_proyecto = pedir_texto("ID del proyecto (ej. PRO001)")
    nombre = pedir_texto("Nombre del proyecto")
    descripcion = pedir_texto("Descripción")
    ubicacion = pedir_texto("Ubicación")
    precio = pedir_entero("Precio en USD")
    fecha_inicio = pedir_fecha("Fecha de inicio")
    fecha_fin = pedir_fecha("Fecha de fin", opcional=True)
    activo = "S" if pedir_si_no("¿Está activo?") else "N"

    create_new_projecto(
        database,
        Projecto(
            idProyecto=id_proyecto,
            nombreProyecto=nombre,
            descripcion=descripcion,
            projectolocation=ubicacion,
            precioUSD=precio,
            fechaInicio=fecha_inicio,
            fechaFin=fecha_fin,
            activo=activo
        )
    )


# Monedas que se muestran por defecto al convertir un precio
MONEDAS_COMUNES = ["CLP", "EUR", "GBP", "BRL", "ARS", "MXN", "JPY", "CNY"]


def elegir_projectos(projectos: list[Projecto]) -> list[Projecto]:
    """Muestra los proyectos y devuelve el elegido, todos, o [] si vuelve."""
    for i, p in enumerate(projectos, start=1):
        print(
            f"  {i}. {p.get_idProyecto()} - {p.get_nombreProyecto()} "
            f"({p.get_projectolocation()}) - USD {p.get_precioUSD()}"
        )
    print("  A. Todos los proyectos")
    print("  0. Volver")

    while True:
        eleccion = input("Opción: ").strip().lower()

        if eleccion == "0":
            return []

        if eleccion == "a":
            return projectos

        if eleccion.isdigit() and 1 <= int(eleccion) <= len(projectos):
            return [projectos[int(eleccion) - 1]]

        print("Opción inválida.")


def consultar_clima_projecto() -> None:
    if not WEATHER_TOKEN:
        print("Falta la variable WEATHERAPI en el archivo .env.")
        return

    projectos = obtener_projectos(database)

    if not projectos:
        print("No hay proyectos registrados.")
        return

    print("\n¿De qué proyecto desea consultar el clima?")
    seleccion = elegir_projectos(projectos)

    for p in seleccion:
        print(f"\n--- {p.get_nombreProyecto()} ({p.get_idProyecto()}) ---")

        ubicacion = p.get_projectolocation()
        if not ubicacion:
            print("El proyecto no tiene ubicación registrada.")
            continue

        try:
            clima = api_clima.obtener_clima(location=ubicacion)
        except requests.RequestException as error:
            print(f"No se pudo conectar con la API del clima: {error}")
            continue

        if "error" in clima:
            print(f"Error: {clima['error']}")
            continue

        print(f"Ubicación: {clima['ubicacion']}")
        print(f"Condición: {clima['condicion']}")
        print(f"Temperatura: {clima['temp_c']} °C")
        print(f"Sensación térmica: {clima['sensacion_c']} °C")
        print(f"Probabilidad de lluvia: {clima['prob_lluvia']}%")


def consultar_precio_en_monedas() -> None:
    if not CURRENCY_TOKEN:
        print("Falta la variable token_currency_api en el archivo .env.")
        return

    projectos = obtener_projectos(database)

    if not projectos:
        print("No hay proyectos registrados.")
        return

    print("\n¿Qué proyecto desea convertir a otras monedas?")
    seleccion = elegir_projectos(projectos)

    if not seleccion:
        return

    destino = input(
        "Monedas destino separadas por coma (ej: CLP,EUR), "
        "Enter para las más comunes o 'todas': "
    ).strip()

    # El precio de los proyectos está en USD, así que la base es siempre USD
    try:
        resultado = api_currency.obtener_tasas(base_currency="USD")
    except requests.RequestException as error:
        print(f"No se pudo conectar con la API de monedas: {error}")
        return

    if not resultado.get("valid") or "rates" not in resultado:
        print("Error de la API:", resultado)
        return

    tasas = resultado["rates"]

    if destino.lower() == "todas":
        codigos = list(tasas.keys())
    elif destino:
        codigos = [c.strip().upper() for c in destino.split(",") if c.strip()]
    else:
        codigos = MONEDAS_COMUNES

    for p in seleccion:
        print(f"\n--- {p.get_nombreProyecto()} ({p.get_idProyecto()}) ---")

        precio = p.get_precioUSD()
        if precio is None:
            print("El proyecto no tiene precio registrado.")
            continue

        precio = float(precio)

        for codigo in codigos:
            if codigo in tasas:
                convertido = precio * tasas[codigo]
                print(f"{precio:,.2f} USD = {convertido:,.4f} {codigo}")
            else:
                print(f"{codigo}: moneda no encontrada")


def ejecutar_accion(accion) -> None:
    """Corre una acción y evita que un error de Oracle o de red cierre el programa."""
    try:
        accion()
    except oracledb.Error:
        # Las funciones ya imprimieron el detalle del error
        print("La operación no se pudo completar.")
    except requests.RequestException as error:
        print(f"Error de conexión con la API: {error}")


def menu_escribir() -> None:
    opciones = {
        "1": ("Empleado", insertar_empleado),
        "2": ("Administrador", insertar_admin),
        "3": ("Trabajador de DDHH", insertar_trabajador_ddhh),
        "4": ("Departamento", insertar_departamento),
        "5": ("Proyecto", insertar_projecto)
    }

    while True:
        print("\n¿En qué tabla desea escribir?")
        for clave, (nombre, _) in opciones.items():
            print(f"  {clave}. {nombre}")
        print("  0. Volver")

        eleccion = input("Opción: ").strip()

        if eleccion == "0":
            return

        if eleccion in opciones:
            ejecutar_accion(opciones[eleccion][1])
        else:
            print("Opción inválida.")


def main() -> None:
    if not all([database.get_user(), database.get_password(), database.get_dsn()]):
        print(
            "Faltan variables en el archivo .env: "
            "ORACLE_USER, ORACLE_PASSWORD u ORACLE_DSN."
        )
        return

    try:
        # --- Inicio de sesión ---
        # Solo se permite crear cuenta en la pantalla de acceso cuando todavía no
        # existe ningún usuario (primera ejecución). Después, las cuentas nuevas se
        # crean desde el menú principal por alguien que ya inició sesión.
        try:
            primera_vez = not hay_usuarios()
        except ErrorAutenticacion as error:
            print("Error:", error)
            return

        if primera_vez:
            print("\nNo hay usuarios registrados. Cree la primera cuenta para comenzar.")

        usuario_actual = menu_acceso(permitir_registro=primera_vez)

        if usuario_actual is None:
            print("Saliendo del programa")
            return

        # --- Menú principal ---
        while True:
            print(
                "\n===== GESTIÓN DE EMPLEADOS Y PROYECTOS "
                f"(sesión: {usuario_actual}) ====="
            )
            print("  1. Mostrar todas las tablas")
            print("  2. Escribir en una tabla")
            print("  3. Consultar el clima de un proyecto")
            print("  4. Convertir el precio de un proyecto a otras monedas")
            print("  5. Crear un nuevo usuario")
            print("  0. Salir")

            eleccion = input("Opción: ").strip()

            if eleccion == "1":
                ejecutar_accion(lambda: mostrar_todas_las_tablas(database))
            elif eleccion == "2":
                menu_escribir()
            elif eleccion == "3":
                ejecutar_accion(consultar_clima_projecto)
            elif eleccion == "4":
                ejecutar_accion(consultar_precio_en_monedas)
            elif eleccion == "5":
                crear_usuario_menu()
            elif eleccion == "0":
                print("Saliendo del programa")
                break
            else:
                print("Opción inválida.")

    except KeyboardInterrupt:
        print("\nSaliendo del programa")


if __name__ == "__main__":
    main()

import os
from datetime import date, datetime

import oracledb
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
# CONFIGURACIÓN DE BASE DE DATOS
# =========================================================

database = Database(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=os.getenv("ORACLE_DSN")
)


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


def ejecutar_accion(accion) -> None:
    """Corre una acción y evita que un error de Oracle cierre el programa."""
    try:
        accion()
    except oracledb.Error:
        # Las funciones ya imprimieron el detalle del error
        print("La operación no se pudo completar.")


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


def menu_mostrar() -> None:
    while True:
        print("\n¿Qué desea ver?")
        print("  1. Todas las tablas")
        for i, tabla in enumerate(TABLAS, start=2):
            print(f"  {i}. {tabla}")
        print("  0. Volver")

        eleccion = input("Opción: ").strip()

        if eleccion == "0":
            return

        if eleccion == "1":
            mostrar_todas_las_tablas(database)
        elif eleccion.isdigit() and 2 <= int(eleccion) < 2 + len(TABLAS):
            tabla = TABLAS[int(eleccion) - 2]
            ejecutar_accion(lambda: mostrar_tabla(database, tabla))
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
        while True:
            print("\n===== GESTIÓN DE EMPLEADOS Y PROYECTOS =====")
            print("  1. Mostrar tablas")
            print("  2. Escribir en una tabla")
            print("  0. Salir")

            eleccion = input("Opción: ").strip()

            if eleccion == "1":
                menu_mostrar()
            elif eleccion == "2":
                menu_escribir()
            elif eleccion == "0":
                print("Saliendo del programa")
                break
            else:
                print("Opción inválida.")

    except KeyboardInterrupt:
        print("\nSaliendo del programa")


if __name__ == "__main__":
    main()
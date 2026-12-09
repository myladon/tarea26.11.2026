-- ---------------------------------------------------------
-- DEPARTAMENTO
-- ---------------------------------------------------------
CREATE TABLE departamento (
    idDepartamento  VARCHAR2(20)   NOT NULL,
    nombredept      VARCHAR2(100)  NOT NULL,
    CONSTRAINT pk_departamento PRIMARY KEY (idDepartamento)
);
 
-- ---------------------------------------------------------
-- EMPLEADO (tabla padre de admin y trabajador_ddhh)
-- ---------------------------------------------------------
CREATE TABLE empleado (
    idEmpleado           VARCHAR2(20)   NOT NULL,
    nombre               VARCHAR2(100)  NOT NULL,
    apellido             VARCHAR2(100)  NOT NULL,
    correoElectronico    VARCHAR2(150)  NOT NULL,
    Access_Empleado      VARCHAR2(20)   NOT NULL,
    fechainiciocontrato  DATE           NOT NULL,
    ultimoAcesso         TIMESTAMP,
    CONSTRAINT pk_empleado        PRIMARY KEY (idEmpleado),
    CONSTRAINT uq_empleado_correo UNIQUE (correoElectronico),
    CONSTRAINT ck_empleado_access CHECK (Access_Empleado IN ('EMPLEADO', 'ADMIN', 'DDHH'))
);
 
-- ---------------------------------------------------------
-- ADMIN (subtipo de empleado)
-- ---------------------------------------------------------
CREATE TABLE admin (
    idEmpleado          VARCHAR2(20)  NOT NULL,
    PermisoAdministrar  NUMBER(1)     DEFAULT 0 NOT NULL,
    CONSTRAINT pk_admin          PRIMARY KEY (idEmpleado),
    CONSTRAINT fk_admin_empleado FOREIGN KEY (idEmpleado)
        REFERENCES empleado (idEmpleado) ON DELETE CASCADE,
    CONSTRAINT ck_admin_permiso  CHECK (PermisoAdministrar IN (0, 1))
);
 
-- ---------------------------------------------------------
-- TRABAJADOR_DDHH (subtipo de empleado)
-- ---------------------------------------------------------
CREATE TABLE trabajador_ddhh (
    idEmpleado            VARCHAR2(20)  NOT NULL,
    departamentoAsignado  VARCHAR2(20)  NOT NULL,
    CONSTRAINT pk_trabajador_ddhh          PRIMARY KEY (idEmpleado),
    CONSTRAINT fk_trabajador_ddhh_empleado FOREIGN KEY (idEmpleado)
        REFERENCES empleado (idEmpleado) ON DELETE CASCADE,
    CONSTRAINT fk_trabajador_ddhh_dept     FOREIGN KEY (departamentoAsignado)
        REFERENCES departamento (idDepartamento)
);
 
-- ---------------------------------------------------------
-- PROJECTO
-- ---------------------------------------------------------
CREATE TABLE projecto (
    idProyecto      VARCHAR2(20)    NOT NULL,
    nombreProyecto  VARCHAR2(150)   NOT NULL,
    descripcion     VARCHAR2(500),
    projectolocation varchar2(500) not null,
    precioUSD INTEGER not null,
    fechaInicio    DATE            NOT NULL,
    fechaFin       DATE,
    activo          CHAR(1)         DEFAULT 'S' NOT NULL,
    CONSTRAINT pk_projecto        PRIMARY KEY (idProyecto),
    CONSTRAINT ck_projecto_activo CHECK (activo IN ('S', 'N')),
    CONSTRAINT ck_projecto_fechas CHECK (fechaFin IS NULL OR fechaFin >= fechaInicio)
);
 


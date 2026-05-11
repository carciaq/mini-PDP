
CREATE TABLE IF NOT EXISTS Corresponsal(
    id_corresponsal SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    lugar VARCHAR(255) NOT NULL,
    tope BIGINT NOT NULL DEFAULT 5000000,
    acumulado_diario BIGINT NOT NULL DEFAULT 0,
    operaciones_diarias INT NOT NULL DEFAULT 0,
    n_fallos INT NOT NULL DEFAULT 0,
    bloqueado_hasta TIMESTAMPTZ  NULL
);

CREATE TABLE IF NOT EXISTS Cliente (
    id_cliente SERIAL PRIMARY KEY,
    nombre  VARCHAR(255) NOT NULL,
    apellido  VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    telefono VARCHAR(20)  NOT NULL
);

CREATE TABLE IF NOT EXISTS Cuenta (
    id_cuenta SERIAL PRIMARY KEY,
    numero_cuenta  VARCHAR(255) UNIQUE NOT NULL,
    contraseña VARCHAR(255) NOT NULL,
    saldo BIGINT NOT NULL DEFAULT 0,
    cliente_id INT NOT NULL REFERENCES Cliente(id_cliente)
);

CREATE TABLE IF NOT EXISTS Retiro (
    id_retiro SERIAL PRIMARY KEY,
    monto BIGINT NOT NULL,
    fecha TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    cuenta_id INT NOT NULL REFERENCES Cuenta(id_cuenta),
    cliente_id INT NOT NULL REFERENCES Cliente(id_cliente),
    corresponsal_id INT NOT NULL REFERENCES Corresponsal(id_corresponsal),
    canal_atencion  VARCHAR(100) NOT NULL
);

#Datos de prueba
INSERT INTO Corresponsal (nombre, lugar, tope) VALUES
    ('Punto Norte', 'Bogotá - Chapinero', 3000000),
    ('Punto Sur',   'Bogotá - Kennedy',   5000000)
ON CONFLICT DO NOTHING;

INSERT INTO Cliente (nombre, apellido, email, telefono) VALUES
    ('juan',  'perez', 'juan@example.com', '3001234567'),
    ('maria', 'lopez', 'maria@example.com','3109876543')
ON CONFLICT DO NOTHING;

INSERT INTO Cuenta (numero_cuenta, contraseña, saldo, cliente_id) VALUES
    ('0001-0001', 'clave123', 2000000, 1),
    ('0002-0001', 'clave456', 500000,  2)
ON CONFLICT DO NOTHING;
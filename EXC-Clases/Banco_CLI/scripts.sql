use bancocli;

create table clientes (
	id  int auto_increment not null,
	nombre varchar(255) not null,
	apellido varchar(255),
	correo varchar(255) not null,
	passwrd varchar(255) not null,
	
	-- restricciones
	constraint pk_clientes_id primary  key(id),
	constraint unq_clientes_email unique(correo)
)engine=innodb;

 select * from  clientes;

create table cuentas (
	numero_cuenta int not null,
	cliente_id int not null,
	
	capital numeric(12,2),
	fecha_apertura datetime default CURRENT_TIMESTAMP(),
	
	constraint pk_cuentas primary key(numero_cuenta),
	constraint fk_cuentas_clientes
	foreign key (cliente_id) references clientes(id)
	on update cascade
	on delete no action
) engine=innodb;


select * from cuentas c;
-- trigger de deposito, se crearan los datos al momento de registrarsee
-- Si el campo capital pertenece a la misma tabla cuentas, no necesitas un INSERT. Debes modificar el valor antes de que se guarde usando BEFORE INSERT y asignando el valor directamente con SET.

delimiter //

CREATE TRIGGER trg_deposito_apertura
BEFORE INSERT ON cuentas -- antes de insertar en cuentas
FOR EACH ROW
BEGIN
    SET new.capital = 500; -- ¡Aquí faltaba el punto y coma!
END//

delimiter ; -- ¡Aquí faltaba el espacio antes del punto y coma!

-- revisa una lista de valores y devuelve el primer valor que no sea nulo 
  SELECT nombre, COALESCE(telefono, 'Sin teléfono') AS telefono_contacto
  
  
-- condiciones simples , tambien se puede usar el is null
  SELECT IF(estado = 'activo', nombre, 'Usuario inactivo') AS resultado
FROM usuarios;

-- complejas con case when

SELECT 
    CASE 
        WHEN estado = 'activo' THEN nombre
        WHEN estado = 'suspendido' THEN 'Cuenta bloqueada'
        ELSE 'Sin acceso'
    END AS estado_usuario
FROM usuarios;


FROM usuarios;


-- Verificar que exista la cuenta origen.
-- Verificar que exista la cuenta destino.
-- Verificar que el saldo sea suficiente.

DELIMITER //

CREATE PROCEDURE if not exists proc_transferir (
	v_cantidad int,
	v_cuenta_destino int,
	v_cuenta_origen int
)
begin
	declare d_capital_actual decimal(12,2);
    -- verificar que las cuentas existan
			if exists (select 1 from cuentas where numero_cuenta = v_cuenta_origen) then
			
				if exists (select 1 from cuentas where numero_cuenta = v_cuenta_destino) then
				
					-- capturar capital y verificar que sea mayor al de traspaso
				
					select capital into d_capital_actual from cuentas where  numero_cuenta = v_cuenta_origen;
				
						if  (d_capital_actual >= cantidad) then
						-- impresionante uso del case con el update, tambine es recomendable transacciones aqui
							UPDATE cuentas
							-- ¿Cómo le dices a SQL que cada fila reciba un cálculo diferente?, para eso esta set capital = case
								SET capital = CASE
								WHEN numero_cuenta = v_cuenta_origen THEN  capital  - v_cantidad
								WHEN numero_cuenta = v_cuenta_destino THEN  capital  + v_cantidad
								END
							WHERE numero_cuenta IN (v_cuenta_origen, v_cuenta_destino);
						end if
				end if
			end if 
END //

DELIMITER ;

-- Para ejecutarlo:
CALL proc_transferir();
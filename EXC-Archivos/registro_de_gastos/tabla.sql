create table gastos(
    id gasto auto_increment not null primary key,
    cantidad decimal(12,3) check (cantidad > 0), -- 9 digitos 999,999,999
    concepto varchar(255) not null
)
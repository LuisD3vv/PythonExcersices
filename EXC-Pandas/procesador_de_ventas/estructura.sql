create table ventas (
    id int auto_increment primary key,
    producto varchar(100),
    cantidad int check(cantidad > 0),
    precio_unitario decimal(10,2),
    total decimal(10,2)
)
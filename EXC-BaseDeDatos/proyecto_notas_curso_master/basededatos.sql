CREATE DATABASE IF NOT EXISTS master_python;

use master_python;

-- usuarios

CREATE TABLE usuarios (
    id int(255) auto_increment not null,
    nombre varchar(100),
    apellidos varchar(255), -- violando una regla de normalizacion
    email varchar(255) not null,
    password varchar(255) not null,
    fecha date not null

    -- restriccion de identificador

    constraint pk_usuarios_id primary key(id)
    constraint uq_usuarios_email unique(email)
)ENGINE=InnoDB;


-- notas

create table notas (
    id int(25) auto_increment not null,

    -- crear union
    usuarios_id int(25) not null,
    titulo varchar(255) not null,
    decripcion mediumtext,
    feca date not null

    -- restricciones

    constraint pk_notas_id primary key(id)

    constraint fk_usuario_notas foreign key(usuarios_id)
    references usuarios(id)
    on delete cascade
    on update cascade;

)ENGINE=InnoDB;
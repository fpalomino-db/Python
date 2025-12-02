CREATE DATABASE Tienda;

CREATE TABLE Productos(
 clave int primary key,
 nombre varchar(100) unique NULL, 
 precio float
);

DROP DATABASE Tienda;
SELECT * FROM Productos;
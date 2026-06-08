<?php
/*
    Funcionamiento: abre la conexión a la base de datos con PDO y crea la tabla
    de productos si todavía no existe. Se incluye desde las demás páginas.
    Conceptos: PDO, conexión a base de datos, includes.
    Nota: usamos SQLite para no tener que instalar un servidor MySQL.
*/

// Conexión a SQLite mediante PDO
$db = new PDO("sqlite:tienda.db");
$db->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

// Creo la tabla de productos si no existe
$db->exec("CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    precio REAL,
    stock INTEGER
)");

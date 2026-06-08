<?php
/*
    Funcionamiento: accede a una base de datos SQLite desde PHP usando PDO y
    realiza un CRUD de clientes. La acción se elige con ?accion=...
    Conceptos: acceso a BBDD con el estándar PDO, conexión, consultas preparadas.

    Preparación:
      sudo apt install php-sqlite3
    Ejemplos:
      ?accion=crear&nombre=Ana&apellidos=Lopez&email=ana@mail.com
      ?accion=listar
      ?accion=actualizar&id=1&email=nuevo@mail.com
      ?accion=borrar&id=1
*/

header('Content-Type: application/json; charset=utf-8');

try {
    // Conexión a la base de datos SQLite mediante PDO
    $db = new PDO("sqlite:empresa.db");
    $db->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

    // Me aseguro de que la tabla existe
    $db->exec("CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        apellidos TEXT,
        email TEXT
    )");

    // Leo la acción (por defecto, listar)
    $accion = $_GET['accion'] ?? 'listar';

    if ($accion === 'crear') {
        // CREATE con consulta preparada
        $stmt = $db->prepare("INSERT INTO clientes (nombre, apellidos, email) VALUES (?, ?, ?)");
        $stmt->execute([
            $_GET['nombre'] ?? '',
            $_GET['apellidos'] ?? '',
            $_GET['email'] ?? ''
        ]);
        echo json_encode(['ok' => true, 'accion' => 'crear', 'id' => $db->lastInsertId()], JSON_UNESCAPED_UNICODE);

    } elseif ($accion === 'actualizar') {
        // UPDATE con consulta preparada
        $stmt = $db->prepare("UPDATE clientes SET email = ? WHERE id = ?");
        $stmt->execute([$_GET['email'] ?? '', $_GET['id'] ?? 0]);
        echo json_encode(['ok' => true, 'accion' => 'actualizar', 'modificados' => $stmt->rowCount()], JSON_UNESCAPED_UNICODE);

    } elseif ($accion === 'borrar') {
        // DELETE con consulta preparada
        $stmt = $db->prepare("DELETE FROM clientes WHERE id = ?");
        $stmt->execute([$_GET['id'] ?? 0]);
        echo json_encode(['ok' => true, 'accion' => 'borrar', 'borrados' => $stmt->rowCount()], JSON_UNESCAPED_UNICODE);

    } else {
        // READ: listo todos los clientes
        $stmt = $db->query("SELECT * FROM clientes");
        $clientes = $stmt->fetchAll();
        echo json_encode(['ok' => true, 'accion' => 'listar', 'clientes' => $clientes], JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
    }

    // Cierro la conexión
    $db = null;

} catch (Throwable $e) {
    http_response_code(500);
    echo json_encode(['ok' => false, 'error' => $e->getMessage()], JSON_UNESCAPED_UNICODE);
}

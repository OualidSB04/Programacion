<?php
/*
    CRUD completo de clientes en una base de datos SQLite, usando PDO.
    Con botones y formularios (ya no hace falta escribir ?accion=... en la URL).
    Crea el archivo "empresa.db" automáticamente la primera vez.
*/

$mensaje = "";
$clientes = [];

try {
    // Conexión a SQLite con PDO (crea el archivo si no existe)
    $db = new PDO("sqlite:empresa.db");
    $db->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

    // Creo la tabla si todavía no existe
    $db->exec("CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        apellidos TEXT,
        email TEXT
    )");

    $accion = $_POST['accion'] ?? '';

    // ---- CREAR ----
    if ($accion === 'crear' && trim($_POST['nombre'] ?? '') !== '') {
        $stmt = $db->prepare("INSERT INTO clientes (nombre, apellidos, email) VALUES (?, ?, ?)");
        $stmt->execute([$_POST['nombre'], $_POST['apellidos'] ?? '', $_POST['email'] ?? '']);
        $mensaje = "Cliente creado.";

    // ---- ACTUALIZAR email ----
    } elseif ($accion === 'actualizar' && !empty($_POST['id'])) {
        $stmt = $db->prepare("UPDATE clientes SET email = ? WHERE id = ?");
        $stmt->execute([$_POST['email'] ?? '', $_POST['id']]);
        $mensaje = "Cliente actualizado.";

    // ---- BORRAR ----
    } elseif ($accion === 'borrar' && !empty($_POST['id'])) {
        $stmt = $db->prepare("DELETE FROM clientes WHERE id = ?");
        $stmt->execute([$_POST['id']]);
        $mensaje = "Cliente borrado.";
    }

    // ---- LEER (siempre) ----
    $clientes = $db->query("SELECT * FROM clientes")->fetchAll();
    $db = null;

} catch (Throwable $e) {
    $mensaje = "Error: " . $e->getMessage();
}
?>
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Clientes · PDO + SQLite</title>
    <style>
      body{font-family:sans-serif;max-width:720px;margin:30px auto;padding:0 16px;color:#222;}
      h1,h2{color:#1b7a3d;}
      form.alta{display:flex;gap:8px;flex-wrap:wrap;background:#f4f4f4;padding:14px;border-radius:6px;}
      input{padding:8px;}
      input[type=submit],button{cursor:pointer;}
      .aviso{background:#e8f3ec;border-left:5px solid #1b7a3d;padding:10px;margin:12px 0;border-radius:4px;}
      table{width:100%;border-collapse:collapse;margin-top:12px;}
      th,td{border:1px solid #ccc;padding:8px;text-align:left;vertical-align:middle;}
      .fila-form{display:flex;gap:6px;align-items:center;margin:0;}
      .btn-borrar{background:#c0392b;color:#fff;border:none;padding:6px 10px;border-radius:4px;}
      .btn-act{background:#1b7a3d;color:#fff;border:none;padding:6px 10px;border-radius:4px;}
    </style>
  </head>
  <body>
    <h1>Clientes (PDO + SQLite)</h1>

    <?php if ($mensaje !== ''): ?>
      <div class="aviso"><?php echo htmlspecialchars($mensaje); ?></div>
    <?php endif; ?>

    <h2>Nuevo cliente</h2>
    <form class="alta" action="?" method="POST">
      <input type="hidden" name="accion" value="crear">
      <input type="text" name="nombre" placeholder="Nombre" required>
      <input type="text" name="apellidos" placeholder="Apellidos">
      <input type="email" name="email" placeholder="Email">
      <input type="submit" value="Crear cliente">
    </form>

    <h2>Clientes guardados (<?php echo count($clientes); ?>)</h2>
    <table>
      <tr><th>ID</th><th>Nombre</th><th>Apellidos</th><th>Email</th><th>Cambiar email</th><th>Borrar</th></tr>
      <?php foreach ($clientes as $c): ?>
        <tr>
          <td><?php echo htmlspecialchars((string)$c['id']); ?></td>
          <td><?php echo htmlspecialchars($c['nombre']); ?></td>
          <td><?php echo htmlspecialchars($c['apellidos']); ?></td>
          <td><?php echo htmlspecialchars($c['email']); ?></td>
          <td>
            <form class="fila-form" action="?" method="POST">
              <input type="hidden" name="accion" value="actualizar">
              <input type="hidden" name="id" value="<?php echo $c['id']; ?>">
              <input type="email" name="email" placeholder="nuevo email">
              <button class="btn-act" type="submit">Actualizar</button>
            </form>
          </td>
          <td>
            <form action="?" method="POST" style="margin:0">
              <input type="hidden" name="accion" value="borrar">
              <input type="hidden" name="id" value="<?php echo $c['id']; ?>">
              <button class="btn-borrar" type="submit">Borrar</button>
            </form>
          </td>
        </tr>
      <?php endforeach; ?>
    </table>
  </body>
</html>

<?php
/*
    Guarda libros como documentos en MongoDB. TÚ escribes los datos en el
    formulario. Puedes añadir y borrar libros, y se muestran todos en una tabla.
    Base de datos: "biblioteca"  ·  Colección: "libros"
*/

$mensaje = "";
$libros = [];

try {
    $manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1:27017');

    // ---- AÑADIR un libro (cuando se envía el formulario de alta) ----
    if (($_POST['accion'] ?? '') === 'crear' && trim($_POST['titulo'] ?? '') !== '') {
        $libro = [
            'titulo' => $_POST['titulo'],
            'autor'  => $_POST['autor'] ?? '',
            'anyo'   => (int)($_POST['anyo'] ?? 0),
            '_created_at' => new MongoDB\BSON\UTCDateTime((int)(microtime(true) * 1000))
        ];
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->insert($libro);
        $manager->executeBulkWrite('biblioteca.libros', $bulk);
        $mensaje = "Libro añadido correctamente.";
    }

    // ---- BORRAR un libro por su id (cuando se pulsa "Borrar") ----
    if (($_POST['accion'] ?? '') === 'borrar' && !empty($_POST['id'])) {
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->delete(['_id' => new MongoDB\BSON\ObjectId($_POST['id'])]);
        $r = $manager->executeBulkWrite('biblioteca.libros', $bulk);
        $mensaje = "Libro borrado (" . $r->getDeletedCount() . ").";
    }

    // ---- LEER todos los libros para mostrarlos ----
    $cursor = $manager->executeQuery('biblioteca.libros', new MongoDB\Driver\Query([]));
    foreach ($cursor as $d) {
        $libros[] = $d;
    }

} catch (Throwable $e) {
    $mensaje = "Error: " . $e->getMessage();
}
?>
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Biblioteca · MongoDB</title>
    <style>
      body{font-family:sans-serif;max-width:680px;margin:30px auto;padding:0 16px;color:#222;}
      h1,h2{color:#1b7a3d;}
      form.alta{display:flex;flex-direction:column;gap:8px;background:#f4f4f4;padding:16px;border-radius:6px;}
      input{padding:8px;}
      input[type=submit]{cursor:pointer;}
      .aviso{background:#e8f3ec;border-left:5px solid #1b7a3d;padding:10px;margin:12px 0;border-radius:4px;}
      table{width:100%;border-collapse:collapse;margin-top:12px;}
      th,td{border:1px solid #ccc;padding:8px;text-align:left;}
      .btn-borrar{background:#c0392b;color:#fff;border:none;padding:6px 10px;border-radius:4px;cursor:pointer;}
    </style>
  </head>
  <body>
    <h1>Biblioteca (MongoDB)</h1>

    <?php if ($mensaje !== ''): ?>
      <div class="aviso"><?php echo htmlspecialchars($mensaje); ?></div>
    <?php endif; ?>

    <h2>Añadir un libro</h2>
    <form class="alta" action="?" method="POST">
      <input type="hidden" name="accion" value="crear">
      <input type="text" name="titulo" placeholder="Título" required>
      <input type="text" name="autor" placeholder="Autor">
      <input type="number" name="anyo" placeholder="Año">
      <input type="submit" value="Guardar libro">
    </form>

    <h2>Libros guardados (<?php echo count($libros); ?>)</h2>
    <table>
      <tr><th>Título</th><th>Autor</th><th>Año</th><th>Acción</th></tr>
      <?php foreach ($libros as $l): ?>
        <tr>
          <td><?php echo htmlspecialchars($l->titulo ?? ''); ?></td>
          <td><?php echo htmlspecialchars($l->autor ?? ''); ?></td>
          <td><?php echo htmlspecialchars((string)($l->anyo ?? '')); ?></td>
          <td>
            <form action="?" method="POST" style="margin:0">
              <input type="hidden" name="accion" value="borrar">
              <input type="hidden" name="id" value="<?php echo htmlspecialchars((string)$l->_id); ?>">
              <button class="btn-borrar" type="submit">Borrar</button>
            </form>
          </td>
        </tr>
      <?php endforeach; ?>
    </table>
  </body>
</html>

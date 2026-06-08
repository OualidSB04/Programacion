<?php
/*
    Crear, listar, actualizar y borrar pedidos en MongoDB usando BOTONES y
    formularios (ya no hace falta escribir ?accion=... en la URL).
    Cada pedido tiene un número y un estado.
    Base de datos: "microtienda"  ·  Colección: "pedidos"
*/

$coleccion = 'microtienda.pedidos';
$mensaje = "";
$pedidos = [];

try {
    $manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1:27017');
    $accion = $_POST['accion'] ?? '';

    // ---- CREAR ----
    if ($accion === 'crear' && trim($_POST['numero'] ?? '') !== '') {
        $pedido = [
            'order_number' => $_POST['numero'],
            'status'       => $_POST['estado'] ?? 'pendiente',
            '_created_at'  => new MongoDB\BSON\UTCDateTime((int)(microtime(true) * 1000))
        ];
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->insert($pedido);
        $manager->executeBulkWrite($coleccion, $bulk);
        $mensaje = "Pedido creado.";

    // ---- ACTUALIZAR estado (botón en la fila) ----
    } elseif ($accion === 'actualizar' && !empty($_POST['id'])) {
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->update(
            ['_id' => new MongoDB\BSON\ObjectId($_POST['id'])],
            ['$set' => ['status' => $_POST['estado'] ?? 'pendiente']]
        );
        $r = $manager->executeBulkWrite($coleccion, $bulk);
        $mensaje = "Pedido actualizado (" . $r->getModifiedCount() . ").";

    // ---- BORRAR (botón en la fila) ----
    } elseif ($accion === 'borrar' && !empty($_POST['id'])) {
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->delete(['_id' => new MongoDB\BSON\ObjectId($_POST['id'])]);
        $r = $manager->executeBulkWrite($coleccion, $bulk);
        $mensaje = "Pedido borrado (" . $r->getDeletedCount() . ").";
    }

    // ---- LISTAR siempre ----
    $cursor = $manager->executeQuery($coleccion, new MongoDB\Driver\Query([]));
    foreach ($cursor as $d) {
        $pedidos[] = $d;
    }

} catch (Throwable $e) {
    $mensaje = "Error: " . $e->getMessage();
}
?>
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Pedidos · MongoDB</title>
    <style>
      body{font-family:sans-serif;max-width:720px;margin:30px auto;padding:0 16px;color:#222;}
      h1,h2{color:#1b7a3d;}
      form.alta{display:flex;gap:8px;flex-wrap:wrap;background:#f4f4f4;padding:14px;border-radius:6px;}
      input,select{padding:8px;}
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
    <h1>Pedidos (MongoDB)</h1>

    <?php if ($mensaje !== ''): ?>
      <div class="aviso"><?php echo htmlspecialchars($mensaje); ?></div>
    <?php endif; ?>

    <h2>Crear un pedido nuevo</h2>
    <form class="alta" action="?" method="POST">
      <input type="hidden" name="accion" value="crear">
      <input type="text" name="numero" placeholder="Número (ej MT-001)" required>
      <input type="text" name="estado" placeholder="Estado (ej pagado)">
      <input type="submit" value="Crear pedido">
    </form>

    <h2>Pedidos guardados (<?php echo count($pedidos); ?>)</h2>
    <table>
      <tr><th>Número</th><th>Estado</th><th>Cambiar estado</th><th>Borrar</th></tr>
      <?php foreach ($pedidos as $p): ?>
        <tr>
          <td><?php echo htmlspecialchars($p->order_number ?? ''); ?></td>
          <td><?php echo htmlspecialchars($p->status ?? ''); ?></td>
          <td>
            <!-- Formulario para ACTUALIZAR esta fila -->
            <form class="fila-form" action="?" method="POST">
              <input type="hidden" name="accion" value="actualizar">
              <input type="hidden" name="id" value="<?php echo htmlspecialchars((string)$p->_id); ?>">
              <input type="text" name="estado" placeholder="nuevo estado">
              <button class="btn-act" type="submit">Actualizar</button>
            </form>
          </td>
          <td>
            <!-- Formulario para BORRAR esta fila -->
            <form action="?" method="POST" style="margin:0">
              <input type="hidden" name="accion" value="borrar">
              <input type="hidden" name="id" value="<?php echo htmlspecialchars((string)$p->_id); ?>">
              <button class="btn-borrar" type="submit">Borrar</button>
            </form>
          </td>
        </tr>
      <?php endforeach; ?>
    </table>
  </body>
</html>

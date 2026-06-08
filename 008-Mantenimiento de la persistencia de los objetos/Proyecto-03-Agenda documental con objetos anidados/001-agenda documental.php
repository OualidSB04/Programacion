<?php
/*
    Guarda contactos como documentos. Cada contacto contiene un OBJETO anidado
    "direccion" (calle, ciudad, cp) y una COLECCIÓN "telefonos" (una lista).
    Rellenas el formulario y se muestran todos los contactos.
    Base de datos: "agenda"  ·  Colección: "contactos"
*/

$mensaje = "";
$contactos = [];

try {
    $manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1:27017');

    // ---- AÑADIR contacto ----
    if (($_POST['accion'] ?? '') === 'crear' && trim($_POST['nombre'] ?? '') !== '') {
        // Los teléfonos se escriben separados por comas y los convierto en lista
        $telefonos = array_filter(array_map('trim', explode(',', $_POST['telefonos'] ?? '')));

        $contacto = [
            'nombre'    => $_POST['nombre'],
            'apellidos' => $_POST['apellidos'] ?? '',
            'direccion' => [                       // OBJETO anidado
                'calle'  => $_POST['calle'] ?? '',
                'ciudad' => $_POST['ciudad'] ?? '',
                'cp'     => $_POST['cp'] ?? ''
            ],
            'telefonos' => array_values($telefonos), // COLECCIÓN (lista)
            '_created_at' => new MongoDB\BSON\UTCDateTime((int)(microtime(true) * 1000))
        ];
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->insert($contacto);
        $manager->executeBulkWrite('agenda.contactos', $bulk);
        $mensaje = "Contacto guardado.";
    }

    // ---- BORRAR contacto ----
    if (($_POST['accion'] ?? '') === 'borrar' && !empty($_POST['id'])) {
        $bulk = new MongoDB\Driver\BulkWrite();
        $bulk->delete(['_id' => new MongoDB\BSON\ObjectId($_POST['id'])]);
        $r = $manager->executeBulkWrite('agenda.contactos', $bulk);
        $mensaje = "Contacto borrado (" . $r->getDeletedCount() . ").";
    }

    // ---- LISTAR ----
    $cursor = $manager->executeQuery('agenda.contactos', new MongoDB\Driver\Query([]));
    foreach ($cursor as $d) {
        $contactos[] = $d;
    }

} catch (Throwable $e) {
    $mensaje = "Error: " . $e->getMessage();
}
?>
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Agenda · MongoDB</title>
    <style>
      body{font-family:sans-serif;max-width:680px;margin:30px auto;padding:0 16px;color:#222;}
      h1,h2{color:#1b7a3d;}
      form.alta{display:flex;flex-direction:column;gap:8px;background:#f4f4f4;padding:16px;border-radius:6px;}
      input{padding:8px;}
      input[type=submit],button{cursor:pointer;}
      .aviso{background:#e8f3ec;border-left:5px solid #1b7a3d;padding:10px;margin:12px 0;border-radius:4px;}
      .contacto{border:1px solid #ccc;border-radius:6px;padding:12px;margin:10px 0;position:relative;}
      .contacto small{color:#666;}
      .btn-borrar{position:absolute;top:10px;right:10px;background:#c0392b;color:#fff;border:none;padding:5px 9px;border-radius:4px;}
    </style>
  </head>
  <body>
    <h1>Agenda (MongoDB)</h1>

    <?php if ($mensaje !== ''): ?>
      <div class="aviso"><?php echo htmlspecialchars($mensaje); ?></div>
    <?php endif; ?>

    <h2>Nuevo contacto</h2>
    <form class="alta" action="?" method="POST">
      <input type="hidden" name="accion" value="crear">
      <input type="text" name="nombre" placeholder="Nombre" required>
      <input type="text" name="apellidos" placeholder="Apellidos">
      <input type="text" name="calle" placeholder="Calle">
      <input type="text" name="ciudad" placeholder="Ciudad">
      <input type="text" name="cp" placeholder="Código postal">
      <input type="text" name="telefonos" placeholder="Teléfonos separados por comas (ej 600111222, 961234567)">
      <input type="submit" value="Guardar contacto">
    </form>

    <h2>Contactos guardados (<?php echo count($contactos); ?>)</h2>
    <?php foreach ($contactos as $c): ?>
      <div class="contacto">
        <form action="?" method="POST" style="margin:0">
          <input type="hidden" name="accion" value="borrar">
          <input type="hidden" name="id" value="<?php echo htmlspecialchars((string)$c->_id); ?>">
          <button class="btn-borrar" type="submit">Borrar</button>
        </form>
        <strong><?php echo htmlspecialchars(($c->nombre ?? '') . ' ' . ($c->apellidos ?? '')); ?></strong><br>
        <?php if (isset($c->direccion)): ?>
          <small>
            <?php echo htmlspecialchars($c->direccion->calle ?? ''); ?>,
            <?php echo htmlspecialchars($c->direccion->ciudad ?? ''); ?>
            (<?php echo htmlspecialchars($c->direccion->cp ?? ''); ?>)
          </small><br>
        <?php endif; ?>
        <?php
          if (isset($c->telefonos)) {
              $tels = [];
              foreach ($c->telefonos as $t) { $tels[] = $t; }
              echo 'Tel: ' . htmlspecialchars(implode(', ', $tels));
          }
        ?>
      </div>
    <?php endforeach; ?>
  </body>
</html>

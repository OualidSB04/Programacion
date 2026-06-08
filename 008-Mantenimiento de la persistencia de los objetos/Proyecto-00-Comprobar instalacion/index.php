<?php
/*
    Comprueba 1) la extensión 'mongodb' de PHP y 2) que el servidor responde.
*/
?>
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Comprobar MongoDB</title>
    <style>
      body{font-family:sans-serif;max-width:640px;margin:40px auto;padding:0 16px;color:#222;}
      h1{color:#1b7a3d;}
      .ok{background:#e8f3ec;border-left:5px solid #1b7a3d;padding:12px;margin:10px 0;border-radius:4px;}
      .err{background:#fdecea;border-left:5px solid #c0392b;padding:12px;margin:10px 0;border-radius:4px;}
      code{background:#f4f4f4;padding:2px 5px;border-radius:3px;}
      .paso{font-weight:bold;margin-top:20px;}
      a.boton{display:inline-block;margin-top:20px;background:#1b7a3d;color:#fff;
              padding:10px 16px;border-radius:6px;text-decoration:none;}
    </style>
  </head>
  <body>
    <h1>Comprobación de MongoDB</h1>
    <?php
    echo '<div class="paso">Paso 1 · Extensión de PHP "mongodb"</div>';
    if (extension_loaded('mongodb')) {
        echo '<div class="ok">La extensión <code>mongodb</code> está instalada y cargada.</div>';
        echo '<div class="paso">Paso 2 · Servidor de MongoDB en localhost:27017</div>';
        try {
            $manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1:27017');
            $manager->executeCommand('admin', new MongoDB\Driver\Command(['ping' => 1]));
            echo '<div class="ok">El servidor responde. ¡Todo listo!</div>';
        } catch (Throwable $e) {
            echo '<div class="err">No se pudo conectar al servidor MongoDB.<br>'
               . htmlspecialchars($e->getMessage()) . '</div>';
        }
    } else {
        echo '<div class="err">La extensión <code>mongodb</code> NO está cargada.</div>';
    }
    ?>
    <hr>
    <p>Versión de PHP: <code><?php echo phpversion(); ?></code></p>
  </body>
</html>

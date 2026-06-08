<?php
/*
    Funcionamiento: los visitantes dejan un mensaje que se guarda en un archivo
    JSON en el disco. Todos los mensajes guardados se muestran debajo.
    Conceptos: persistencia, formularios POST, json_encode/json_decode, ficheros.
*/

// Nombre del archivo donde guardo todos los mensajes
$archivo_datos = "mensajes.json";

// Si el formulario se ha enviado, añado el mensaje
if (isset($_POST['nombre']) && isset($_POST['mensaje'])) {

  // Primero leo lo que ya había guardado (si existe)
  $mensajes = [];
  if (file_exists($archivo_datos)) {
    $contenido = file_get_contents($archivo_datos);
    $mensajes = json_decode($contenido, true);
  }

  // Añado el nuevo mensaje a la lista
  $mensajes[] = [
    "nombre" => $_POST['nombre'],
    "mensaje" => $_POST['mensaje'],
    "fecha" => date("Y-m-d H:i")
  ];

  // Guardo la lista completa de nuevo en el archivo
  $archivo = fopen($archivo_datos, "w");
  fwrite($archivo, json_encode($mensajes));
  fclose($archivo);
}
?>
<!doctype html>
<html lang="es">
  <head>
    <title>Libro de visitas</title>
    <meta charset="utf-8">
    <style>
      body,html{width:100%;min-height:100%;padding:0px;margin:0px;}
      body{display:flex;align-items:center;justify-content:flex-start;
           background:lightgray;flex-direction:column;gap:10px;padding-top:20px;}
      header,footer,main{width:400px;padding:20px;background:white;text-align:center;}
      form{display:flex;flex-direction:column;gap:10px;}
      input,textarea{padding:10px;}
      .mensaje{border-top:1px solid #ccc;padding:10px 0;text-align:left;}
    </style>
  </head>
  <body>
    <header>
      <h1>Libro de visitas</h1>
    </header>
    <main>
      <form action="?" method="POST">
        <label for="nombre">Tu nombre</label>
        <input type="text" name="nombre" id="nombre">
        <label for="mensaje">Tu mensaje</label>
        <textarea name="mensaje" id="mensaje"></textarea>
        <input type="submit" value="Firmar">
      </form>

      <h2>Mensajes</h2>
      <?php
        // Leo y muestro todos los mensajes guardados
        if (file_exists($archivo_datos)) {
          $contenido = file_get_contents($archivo_datos);
          $mensajes = json_decode($contenido, true);
          foreach ($mensajes as $m) {
            echo "<div class='mensaje'>";
            echo "<strong>" . htmlspecialchars($m['nombre']) . "</strong> ";
            echo "<small>(" . $m['fecha'] . ")</small><br>";
            echo htmlspecialchars($m['mensaje']);
            echo "</div>";
          }
        } else {
          echo "<p>Todavía no hay mensajes. ¡Sé el primero!</p>";
        }
      ?>
    </main>
    <footer>
      Oualid S'baai
    </footer>
  </body>
</html>

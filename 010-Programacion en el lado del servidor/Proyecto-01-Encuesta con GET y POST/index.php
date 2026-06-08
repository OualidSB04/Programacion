<?php
/*
    Un formulario que se envía a sí mismo por POST y responde según la nota.
    Conceptos: formularios, $_POST, isset, condiciones.
*/

// Recojo los datos del formulario (si se ha enviado)
$enviado = isset($_POST['nombre']) && isset($_POST['nota']);
$nombre = $_POST['nombre'] ?? '';
$nota = isset($_POST['nota']) ? (int)$_POST['nota'] : 0;
?>
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Encuesta</title>
    <style>
      body,html{width:100%;height:100%;padding:0;margin:0;}
      body{display:flex;align-items:center;justify-content:center;background:lightgray;flex-direction:column;font-family:sans-serif;}
      header,footer,main{width:400px;padding:20px;background:white;text-align:center;}
      form{display:flex;flex-direction:column;gap:10px;}
      input{padding:10px;}
    </style>
  </head>
  <body>
    <header><h1>Encuesta de satisfacción</h1></header>
    <main>
      <form action="?" method="POST">
        <label for="nombre">Tu nombre</label>
        <input type="text" name="nombre" id="nombre">
        <label for="nota">¿Cómo nos valoras? (1-10)</label>
        <input type="number" name="nota" id="nota">
        <input type="submit" value="Enviar">
      </form>

      <?php
        if ($enviado) {
          echo "<h2>¡Gracias, " . htmlspecialchars($nombre) . "!</h2>";
          if ($nota >= 7) {
            echo "<p>Nos alegra que nos valores con un " . $nota . "</p>";
          } else {
            echo "<p>Trabajaremos para mejorar tu " . $nota . "</p>";
          }
        } else {
          echo "<p>Rellena la encuesta y pulsa Enviar</p>";
        }
      ?>
    </main>
    <footer>Oualid S'baai</footer>
  </body>
</html>

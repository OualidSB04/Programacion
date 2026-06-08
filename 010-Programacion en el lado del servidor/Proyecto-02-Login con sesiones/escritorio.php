<?php
/*
    Funcionamiento: página protegida que solo se ve si hay sesión iniciada. Si no
    la hay, expulsa al formulario. Incluye un enlace para cerrar sesión.
    Conceptos: sesiones en PHP, protección de páginas, cierre de sesión.
*/

session_start();

// Si no hay sesión iniciada, no dejo pasar
if (!isset($_SESSION['usuario'])) {
  header("Location: index.php");
  exit;
}

// Si me piden salir, destruyo la sesión
if (isset($_GET['salir'])) {
  session_destroy();
  header("Location: index.php");
  exit;
}
?>
<!doctype html>
<html lang="es">
  <head>
    <title>Escritorio</title>
    <meta charset="utf-8">
    <style>
      body,html{width:100%;height:100%;padding:0px;margin:0px;}
      body{display:flex;align-items:center;justify-content:center;
           background:lightgray;flex-direction:column;}
      header,footer,main{width:400px;padding:20px;background:white;text-align:center;}
    </style>
  </head>
  <body>
    <header>
      <h1>Escritorio</h1>
    </header>
    <main>
      <h2>Bienvenido, <?php echo htmlspecialchars($_SESSION['usuario']); ?></h2>
      <p>Esta página solo la puedes ver si has iniciado sesión.</p>
      <a href="?salir=1">Cerrar sesión</a>
    </main>
    <footer>
      Oualid S'baai
    </footer>
  </body>
</html>

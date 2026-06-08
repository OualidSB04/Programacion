<?php
/*
    Funcionamiento: muestra el formulario de acceso. Al enviarlo, los datos van
    por POST al procesador (procesalogin.php).
    Conceptos: sesiones en PHP, formularios, POST.
*/
?>
<!doctype html>
<html lang="es">
  <head>
    <title>Acceso</title>
    <meta charset="utf-8">
    <style>
      body,html{width:100%;height:100%;padding:0px;margin:0px;}
      body{display:flex;align-items:center;justify-content:center;
           background:lightgray;flex-direction:column;}
      header,footer,main{width:400px;padding:20px;background:white;text-align:center;}
      form{display:flex;flex-direction:column;gap:10px;}
      input{padding:10px;}
    </style>
  </head>
  <body>
    <header>
      <h1>Zona privada</h1>
    </header>
    <main>
      <form action="procesalogin.php" method="POST">
        <label for="usuario">Usuario</label>
        <input type="text" name="usuario" id="usuario">
        <label for="clave">Contraseña</label>
        <input type="password" name="clave" id="clave">
        <input type="submit" value="Entrar">
      </form>
      <p>Pista: usuario <strong>Oualid</strong>, clave <strong>1234</strong></p>
    </main>
    <footer>
      Oualid S'baai
    </footer>
  </body>
</html>

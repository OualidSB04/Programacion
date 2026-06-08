<?php
/*
    Tienda con PDO - Añadir producto (crear)
    v0.1 (c) 2025 Jose Vicente Carratalá
    Funcionamiento: muestra un formulario para dar de alta un producto. Al
    enviarlo, lo inserta en la base de datos con una consulta preparada.
    Conceptos: PDO, INSERT con consulta preparada, formularios POST.
*/

include "inc/conexion.php";

// Si el formulario se ha enviado, inserto el producto
if (isset($_POST['nombre'])) {
  $stmt = $db->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
  $stmt->execute([
    $_POST['nombre'],
    (float)$_POST['precio'],
    (int)$_POST['stock']
  ]);
  header("Location: index.php");
  exit;
}

include "inc/cabecera.php";
?>

<h2>Añadir un producto nuevo</h2>
<form action="?" method="POST">
  <label for="nombre">Nombre</label>
  <input type="text" name="nombre" id="nombre">
  <label for="precio">Precio</label>
  <input type="number" step="0.01" name="precio" id="precio">
  <label for="stock">Stock</label>
  <input type="number" name="stock" id="stock">
  <input type="submit" value="Guardar producto">
</form>

<?php include "inc/piedepagina.php"; ?>

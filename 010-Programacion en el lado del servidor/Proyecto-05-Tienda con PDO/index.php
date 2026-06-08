<?php
/*
    Funcionamiento: muestra todos los productos de la base de datos en una tabla.
    Cada producto tiene un enlace para borrarlo.
    Conceptos: PDO, consulta SELECT, DELETE, includes.
*/

include "inc/conexion.php";

// Si me llega un id por GET para borrar, lo elimino con una consulta preparada
if (isset($_GET['borrar'])) {
  $stmt = $db->prepare("DELETE FROM productos WHERE id = ?");
  $stmt->execute([$_GET['borrar']]);
  header("Location: index.php");
  exit;
}

include "inc/cabecera.php";

// Leo todos los productos
$stmt = $db->query("SELECT * FROM productos");
$productos = $stmt->fetchAll();
?>

<h2>Catálogo de productos</h2>

<?php if (count($productos) === 0): ?>
  <p>Todavía no hay productos. Añade el primero.</p>
<?php else: ?>
  <table>
    <tr>
      <th>ID</th><th>Nombre</th><th>Precio</th><th>Stock</th><th>Acción</th>
    </tr>
    <?php foreach ($productos as $p): ?>
      <tr>
        <td><?php echo $p['id']; ?></td>
        <td><?php echo htmlspecialchars($p['nombre']); ?></td>
        <td><?php echo $p['precio']; ?> €</td>
        <td><?php echo $p['stock']; ?></td>
        <td><a href="?borrar=<?php echo $p['id']; ?>">Borrar</a></td>
      </tr>
    <?php endforeach; ?>
  </table>
<?php endif; ?>

<?php include "inc/piedepagina.php"; ?>

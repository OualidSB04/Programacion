<?php
/*
    Funcionamiento: recibe usuario y clave por POST, los comprueba y, si son
    correctos, guarda el acceso en una variable de sesión y va al escritorio.
    Conceptos: sesiones en PHP, $_SESSION, redirección con header.
*/

// Siempre que use sesiones, lo primero es arrancarlas
session_start();

// Usuario y clave válidos (en un proyecto real vendrían de una base de datos)
$usuario_correcto = "Oualid";
$clave_correcta = "1234";

// Recojo los datos del formulario
$usuario = $_POST['usuario'] ?? '';
$clave = $_POST['clave'] ?? '';

// Compruebo las credenciales
if ($usuario === $usuario_correcto && $clave === $clave_correcta) {
  // Guardo en la sesión que este usuario ha entrado
  $_SESSION['usuario'] = $usuario;
  // Le mando al escritorio
  header("Location: escritorio.php");
} else {
  // Si falla, vuelvo al formulario
  header("Location: index.php");
}

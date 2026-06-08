<?php
/*
    Funcionamiento: cada página incluye la misma cabecera y el mismo pie con
    include, de modo que no hay que repetir el código en cada archivo.
    Conceptos: includes en PHP (include), reutilización de código.
*/

// Traigo la cabecera común
include "inc/cabecera.php";
?>

<h2>Bienvenido a mi web</h2>
<p>Esta web está hecha con PHP usando includes: la cabecera y el pie de página
   se escriben una sola vez y se reutilizan en todas las páginas.</p>

<?php
// Traigo el pie común
include "inc/piedepagina.php";
?>

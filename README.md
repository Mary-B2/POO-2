POO II CASO 12 Préstamo de equipos del laboratorio
Integrantes: Daniela Corte, María Bravo
Cómo ejecutar
Requisitos:Python 3.12 o 3.13 y PyQt6.
pip install PyQt6
cd caso_01
python main.py

El programa guarda equipos.txt y prestamos.txt en la misma carpeta del código. Los datos se guardan después de cada registro, reserva o devuelve.
Al abrir el programa se vuelven a leer.
Si equipos.txt no existe, se crean 3 equipos iniciales. En ese caso también se reinicia prestamos.txt.

Modelo	modelo.py (clases Equipo, Prestamo y Laboratorio)	Datos, reglas (ValueError), búsqueda, reporte y archivos .txt
Vista	vista.py y ventana_laboratorio.ui	Ventana de Qt Designer: lee lo escrito y muestra resultados
Controlador	controlador.py (clase ControladorLaboratorio)	Conecta los botones con el modelo y le dice a la vista qué mostrar

Pruebas
# Préstamo de equipos del laboratorio

## Capturas de pantalla

![Registro de equipos](capturas/registro_equipos.jpeg)

![Error: nombre obligatorio](capturas/error_nombre.jpeg)

![Error: valor de reposición](capturas/error_valor.jpeg)

![Error: cantidad disponible](capturas/error_cantidad.jpeg)

![Selección del equipo a prestar](capturas/realizar_prestamo.jpeg)

![Listado de préstamos](capturas/prestamos.jpeg)

![Préstamo nuevo registrado](capturas/prestamo_nuevo.jpeg)

![Selección de préstamo para devolver](capturas/devolucion.jpeg)

![Confirmación de anulación](capturas/confirmar.jpeg)

![Cambio de estado a devuelto](capturas/cambiaestado.jpeg)

![Reporte general](capturas/reporte.jpeg)


QUE HIZO CADA INTEGRANTE
Daniela: modelo, main
Maria: vista, controlador, ventana

#Pre entrega del proyecto
El propósito del proyecto es probar el funcionamiento de la sección del login, el contenido del catálogo y el carrito de compras. Para este test utilizamos las siguientes tecnologías:
-Python
-Pytest
-Selenium Web Driver

Primero se debe instalar los siguientes comandos:
pip install pytest pytest-html selenium
En el comando de arriba estamos instalando el framework de pytest, luego pedimos que instale "pytest-html" que genera reportes en formato HTML. Por último, selenium es una libreria para automatizar navegadores web.

Para generar los reportes en formato HTML utilizamos el siguiente comando en la consola:
pytest -v --html=reporte/reports
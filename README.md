
# Proyecto Final - Automation Testing

## Descripción
Proyecto de automatización de pruebas QA utilizando Python, Pytest, Selenium WebDriver y Requests.

## Tecnologías utilizadas
- Python
- Pytest
- Selenium WebDriver
- Requests
- Page Object Model (POM)
- Pytest HTML
- Git y GitHub

## Sitio web utilizado
https://www.saucedemo.com/

## API utilizada
https://jsonplaceholder.typicode.com/

## Estructura del proyecto

```text
proyecto-final-automation-testing-marco-ascanio/
├── pages/
├── tests/
│   ├── ui/
│   └── api/
├── utils/
├── datos/
├── reports/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Casos de prueba

### Pruebas UI
- Login exitoso.
- Login con credenciales inválidas.
- Visualización de productos.
- Visualización del menú.
- Visualización del filtro.
- Agregar producto al carrito.
- Verificar producto en el carrito.

### Pruebas API
- GET: consultar un post.
- POST: crear un post.
- DELETE: eliminar un post.

## Funcionalidades implementadas
- Page Object Model (POM).
- Pruebas automatizadas UI y API.
- Reportes HTML.
- Registro de logs.
- Capturas de pantalla automáticas ante fallos.

## Instalación

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de pruebas

Ejecutar todas las pruebas:

```bash
python -m pytest
```

Ejecutar solamente UI:

```bash
python -m pytest tests/ui -v
```

Ejecutar solamente API:

```bash
python -m pytest tests/api -v
```

## Reportes

El reporte HTML se genera en:

`reports/reporte.html`

Los logs se guardan en:

`reports/pytest.log`

Las capturas de pantalla se guardan en:

`screenshots/`

## Estado del proyecto

- 7 pruebas UI implementadas.
- 3 pruebas API implementadas.
- Reporte HTML configurado.
- Logs de ejecución configurados.
- Capturas automáticas ante fallos.

## Parametrización y datos externos

Se implementó parametrización utilizando Pytest.

### Archivo CSV
- datos/usuarios.csv
- Contiene diferentes usuarios y contraseñas.
- Permite validar login exitoso, credenciales incorrectas y usuario bloqueado.

### Archivo JSON
- datos/posts.json
- Contiene los datos utilizados en las pruebas API.
- Permite reutilizar información para GET, POST y DELETE.

### Lectura de datos
Se implementaron funciones en utils/helpers.py para leer archivos CSV y JSON.

# To-Do List - Gestión de Tareas y Test

## Descripción

Aplicación de gestión de tareas (To-Do List) implementada en **Python** que cubre **tres enfoques de testing**: caja negra, caja blanca y caja gris. Esta aplicación permite agregar, listar, completar y eliminar tareas con validaciones en su flujo de trabajo.

---

## Lenguaje y versión usados

- **Lenguaje:** Python 3.10+
  
- **Dependencias:**
  - `pytest` (Testing)
  - `coverage` (Cobertura de tests)

---

## Instrucciones de instalación

### 1) Clona o descarga el repositorio:
```bash
git clone https://github.com/JannPi10/ToDo-Testing-Jann-LastVersion.git
cd Jann-ToDo
```

### 2) Crea un entorno virtual (opcional pero recomendado):
```bash
python3 -m venv .venv
source .venv/bin/activate  
.venv\Scriptsctivate     
```

### 3) Instala las dependencias:
```bash
python3 -m pip install -U pip
python3 -m pip install -r requirements.txt
```

> Si prefieres instalar los paquetes directamente, puedes usar:
```bash
python3 -m pip install pytest coverage
```

---

## Cómo ejecutar los tests

Para ejecutar las pruebas con **pytest** y generar un reporte de cobertura, sigue estos pasos:

### 1) Ejecuta los tests:
```bash
python3 -m pytest -q
```

### 2) Genera un reporte de cobertura:
```bash
python3 -m coverage run -m pytest -q
python3 -m coverage html
```

El reporte de cobertura será generado en la carpeta `htmlcov`. Puedes abrir el archivo `index.html` dentro de esa carpeta para ver el reporte visualmente.

### 3) Genera el archivo `coverage.html` (opcional):
```bash
cp htmlcov/index.html coverage.html
```

---

## Resumen de resultados

El proyecto está cubierto por **más del 85%** de pruebas y cubre los siguientes enfoques de testing:

- **Caja Negra:** Pruebas funcionales sin ver el código interno, cubriendo casos como la adición de tareas sin título, prioridad inválida, eliminación de ID inexistente, y listado con lista vacía.

- **Caja Blanca:** Pruebas internas que verifican las condiciones en el código, como la validación de título vacío, ramas de descripción con `None` y pruebas de idempotencia en la completación de tareas.

- **Caja Gris:** Pruebas de integración, manejo de estados internos, y pruebas de rendimiento con concurrencia básica (agregar tareas en paralelo).

---

## Capturas de pantalla

### 1) Ejemplo de ejecución de la aplicación (CLI):

![alt text](image.png)

### 2) Reporte de cobertura (HTML):

![Reporte de Cobertura](./docs/coverage_screenshot.png)

![alt text](coverage.png)
---

### Tips adicionales:

- **Configura tu entorno:** Si trabajas con un entorno virtual, asegúrate de activarlo cada vez que inicies el proyecto.
  

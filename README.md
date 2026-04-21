# Mi API de Prueba con FastAPI

Esta es una API REST sencilla pero funcional construida con [FastAPI](https://fastapi.tiangolo.com/) y Python.

## Requisitos Previos

- Python 3.10 o superior instalado en tu sistema.
- `pip` (gestor de paquetes de Python).
- Git (para control de versiones).

## Instrucciones para clonar el repositorio

Si este código está alojado en un repositorio remoto (como GitHub), puedes clonarlo con el siguiente comando:

```bash
git clone <URL_DEL_REPOSITORIO>
cd ApiPrueba
```

*(Si has creado el proyecto localmente, solo necesitas navegar hasta la carpeta con la terminal).*

## Instalación de dependencias

Es una buena práctica utilizar un entorno virtual para instalar las dependencias:

```bash
# Opcional: Crear y activar entorno virtual
python -m venv venv

# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate
```

Una vez en tu entorno (o directamente en tu sistema local), instala las librerías necesarias:

```bash
pip install -r requirements.txt
```

## Cómo ejecutar la API localmente

Para levantar el servidor de desarrollo en modo recarga automática (ideal al programar):

```bash
uvicorn main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`.
FastAPI genera documentación automática de tus endpoints. Puedes verla entrando a:
- Swagger UI (interactiva): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc (alternativa): [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Ejemplo de peticiones

### Usando cURL

**GET - Mensaje de bienvenida**
```bash
curl http://127.0.0.1:8000/
```

**GET - Health Check**
```bash
curl http://127.0.0.1:8000/health
```

**POST - Enviar datos**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/data' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Teclado Mecánico",
  "description": "Teclado RGB con switches azules",
  "price": 45.99
}'
```

## Pasos básicos para subir el código a GitHub

1. Crea un archivo `.gitignore` si aún no lo tienes (asegúrate de que ignore el entorno virtual `venv/` y cachés de python `__pycache__/`).
2. Ingresa a [GitHub](https://github.com/) y crea un nuevo repositorio vacío (por ejemplo, `api-prueba`).
3. Abre la terminal en el directorio principal de tu proyecto (`ApiPrueba`).
4. Inicializa el repositorio local, añade los archivos y haz el primer commit:

```bash
git init
git add .
git commit -m "feat: commit inicial con endpoints básicos de la API"
```

5. Configura la rama principal a `main` y añade el origen remoto:
```bash
git branch -M main
git remote add origin https://github.com/TU_USUARIO/api-prueba.git
```

6. Sube los cambios al repositorio remoto:
```bash
git push -u origin main
```

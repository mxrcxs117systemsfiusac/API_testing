from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import logging

# Configurar logging básico
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear instancia de la aplicación
app = FastAPI(
    title="Mi API de Prueba",
    description="Una API REST sencilla construida con FastAPI",
    version="1.0.0"
)

# Modelo de datos para el endpoint POST
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float

@app.get("/", summary="Ruta Raíz", tags=["General"])
async def root():
    """
    Devuelve un mensaje de bienvenida.
    """
    logger.info("Se ha accedido a la ruta raíz.")
    return {"message": "¡Bienvenido a la API REST construida con FastAPI!"}

@app.get("/health", summary="Estado de Salud", tags=["General"])
async def health_check():
    """
    Ruta para verificar el estado del servicio.
    Útil para balanceadores de carga y monitoreo.
    """
    return {"status": "ok"}

@app.post("/data", summary="Procesar Datos", tags=["Datos"], status_code=status.HTTP_201_CREATED)
async def process_data(item: Item):
    """
    Recibe un objeto JSON con los datos del item, los valida y devuelve una confirmación.
    """
    try:
        logger.info(f"Procesando item: {item.name} con un precio de {item.price}")
        
        # Validación de negocio simple
        if item.price < 0:
            logger.error("El precio no puede ser negativo.")
            raise HTTPException(status_code=400, detail="El precio no puede ser negativo")

        return {
            "message": "Datos recibidos y procesados correctamente",
            "data": item
        }
    except Exception as e:
        logger.error(f"Error procesando la petición: {str(e)}")
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error interno del servidor"
        )

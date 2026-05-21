from fastapi import FastAPI, Security, HTTPException
from fastapi.security.api_key import APIKeyHeader
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Token de seguridad
API_KEY = "GrupoAG-2026-SAP-Token"
api_key_header = APIKeyHeader(name="X-API-Key")

app = FastAPI(
    title="SAP Web Services - Grupo AG",
    description="Web Services temporales para integración con SAP - Desarrollado por Grupo AG",
    version="1.0.0"
)

def verificar_token(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Token inválido o no autorizado")
    return api_key

class Factura(BaseModel):
    numero_factura: str
    proveedor: str
    monto: float
    moneda: str = "GTQ"
    fecha: str
    centro_costo: Optional[str] = None
    referencia: Optional[str] = None

class PropuestaPago(BaseModel):
    id_propuesta: str
    proveedor: str
    monto_total: float
    moneda: str = "GTQ"
    fecha_pago: str
    facturas: list[str]
    banco: Optional[str] = None

@app.post("/api/v1/contabilizar-factura", tags=["WS3 - Contabilización de Facturas"])
def contabilizar_factura(factura: Factura, api_key: str = Security(verificar_token)):
    return {
        "status": "success",
        "mensaje": f"Factura {factura.numero_factura} contabilizada correctamente",
        "datos": factura,
        "timestamp": datetime.now().isoformat(),
        "nota": "Pendiente conexión SAP"
    }

@app.post("/api/v1/crear-propuesta-pago", tags=["WS4 - Creación de Propuesta de Pago"])
def crear_propuesta_pago(propuesta: PropuestaPago, api_key: str = Security(verificar_token)):
    return {
        "status": "success",
        "mensaje": f"Propuesta {propuesta.id_propuesta} creada correctamente",
        "datos": propuesta,
        "timestamp": datetime.now().isoformat(),
        "nota": "Pendiente conexión SAP"
    }

@app.get("/api/v1/documentos-pago/{proveedor}", tags=["WS5 - Consultar Documentos de Pago"])
def consultar_documentos_pago(proveedor: str, api_key: str = Security(verificar_token), fecha_desde: Optional[str] = None, fecha_hasta: Optional[str] = None):
    return {
        "status": "success",
        "proveedor": proveedor,
        "fecha_desde": fecha_desde,
        "fecha_hasta": fecha_hasta,
        "documentos": [],
        "timestamp": datetime.now().isoformat(),
        "nota": "Pendiente conexión SAP"
    }

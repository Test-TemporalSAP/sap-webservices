from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

app = FastAPI(
    title="SAP Web Services - Grupo AG",
    description="Web Services temporales para integración con SAP - Desarrollado por Grupo AG",
    version="1.0.0"
)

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
def contabilizar_factura(factura: Factura):
    return {
        "status": "success",
        "mensaje": f"Factura {factura.numero_factura} contabilizada correctamente",
        "datos": factura,
        "timestamp": datetime.now().isoformat(),
        "nota": "Pendiente conexión SAP"
    }

@app.post("/api/v1/crear-propuesta-pago", tags=["WS4 - Creación de Propuesta de Pago"])
def crear_propuesta_pago(propuesta: PropuestaPago):
    return {
        "status": "success",
        "mensaje": f"Propuesta {propuesta.id_propuesta} creada correctamente",
        "datos": propuesta,
        "timestamp": datetime.now().isoformat(),
        "nota": "Pendiente conexión SAP"
    }

@app.get("/api/v1/documentos-pago/{proveedor}", tags=["WS5 - Consultar Documentos de Pago"])
def consultar_documentos_pago(proveedor: str, fecha_desde: Optional[str] = None, fecha_hasta: Optional[str] = None):
    return {
        "status": "success",
        "proveedor": proveedor,
        "fecha_desde": fecha_desde,
        "fecha_hasta": fecha_hasta,
        "documentos": [],
        "timestamp": datetime.now().isoformat(),
        "nota": "Pendiente conexión SAP"
    }

"""Contratos de entrada y salida de la API."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class SocioEntrada(BaseModel):
    # DONE TODO C1
    #pass
    model_config = ConfigDict(extra='forbid')

    edad: int = Field(ge=16, le=90)
    meses_antiguedad: int = Field(ge=0, le=240)
    visitas_mes: int = Field(ge=0, le=31)
    plan: Literal["basico", "estandar", "premium"]
    cuota_mensual: float = Field(gt=0, le=200)
    entrenador_personal: Literal["si", "no"]
    quejas_ultimo_anio: int = Field(ge=0, le=20)


    #Regla entre campos : si plan == "basico" 
    # y entrenador_personal == "si", lanza un ValueError
    #  (el mensaje lo eliges tú).
    #  Si todo es correcto, devuelve self.
    @model_validator(mode="after")
    def basico_entrenador_personal(self):
        if self.plan == "basico":
            if self.entrenador_personal == "si":
                raise ValueError("El plan basico no puede tner un entrenador")
        return self

class PrediccionSalida(BaseModel):
    # TODO C1
    #pass
    probabilidad_baja: float = Field(ge=0, le=1)
    riesgo: Literal["solo", "bajo", "medio", "alto"]
    version_modelo: str
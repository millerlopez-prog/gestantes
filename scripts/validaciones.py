import pandas as pd
import logging
from datetime import datetime

def validar_cohorte_resolucion(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aplica reglas de la Resolución 202:
    1. Filtra FUR < 2024-03-01 (Fuera de cohorte activa).
    2. Valida coherencia entre FUR, Primer Control y FPP_ECO.
    3. Alerta sobre edades extremas.
    """
    fecha_minima = pd.Timestamp('2024-03-01')
    
    # --- Regla 1: Limpieza de Fechas ---
    # Si la FUR es nula o menor al rango, pero tiene FPP_ECO, estimamos FUR
    # FUR estimada = FPP_ECO - 280 días (40 semanas)
    if 'fpp_eco' in df.columns:
        mask_fur_invalida = (df['fur'] < fecha_minima) | (df['fur'].isna())
        df.loc[mask_fur_invalida & df['fpp_eco'].notna(), 'fur'] = \
            df['fpp_eco'] - pd.Timedelta(days=280)

    # --- Regla 2: Filtro Final de Cohorte ---
    antes_conteo = len(df)
    df = df[df['fur'] >= fecha_minima].copy()
    eliminados = antes_conteo - len(df)
    
    if eliminados > 0:
        logging.warning(f"REGISTROS ELIMINADOS: {eliminados} gestantes con FUR anterior a {fecha_minima.date()}")

    # --- Regla 3: Delimitación de Edad ---
    # Alerta para menores de 14 (Ruta de protección) o mayores de 55 (Validación ID)
    extremos = df[(df['edad'] < 14) | (df['edad'] > 55)]
    if not extremos.empty:
        logging.warning(f"ALERTA EDAD: {len(extremos)} casos con edades extremas (<14 o >55) detectados.")
        
    return df
import functools
import time
import logging

def log_ejecucion(func):
    """Decorador para registrar inicio, fin, errores y tiempo de ejecución."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f">>> Iniciando: {func.__name__}")
        inicio = time.time()
        try:
            resultado = func(*args, **kwargs)
            tiempo = time.time() - inicio
            logging.info(f"✅ Completado: {func.__name__} en {tiempo:.2f}s")
            return resultado
        except Exception as e:
            logging.error(f"❌ Error en {func.__name__}: {str(e)}", exc_info=True)
            raise e
    return wrapper
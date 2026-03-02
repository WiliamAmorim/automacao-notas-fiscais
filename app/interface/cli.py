from app.application import run
from app.core.log import configurar_logger

if __name__ == "__main__":
    logger = configurar_logger()
    run()
from loguru import logger

logger.add(
    "jarvis.log",
    format="{time} | {level} | {message}",
    level="INFO",
    rotation="1 MB"
)

log = logger
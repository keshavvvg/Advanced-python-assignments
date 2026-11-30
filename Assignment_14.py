import logging

# 1. Create a custom logger and set its base level to DEBUG
logger = logging.getLogger("MyLogger")
logger.setLevel(logging.DEBUG)

# 2. Create handlers (one for console, one for a log file)
console_handler = logging.StreamHandler()
file_handler = logging.FileHandler("app.log", mode="w", encoding="utf-8")

# 3. Set level for handlers
console_handler.setLevel(logging.DEBUG)
file_handler.setLevel(logging.DEBUG)

# 4. Create a formatter and add it to the handlers
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

# 5. Add handlers to the logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# 6. Log messages of all five severity levels
logger.debug("This is a DEBUG message: Detailed diagnostic info.")
logger.info("This is an INFO message: Program is running normally.")
logger.warning("This is a WARNING message: Something unexpected happened.")
logger.error("This is an ERROR message: A serious problem occurred.")
logger.critical("This is a CRITICAL message: Program may not be able to continue.")



'''
CONSOLE OUTPUT:

2026-11-30 08:16:10 - MyLogger - DEBUG - This is a DEBUG message: Detailed diagnostic info.
2026-11-30 08:16:10 - MyLogger - INFO - This is an INFO message: Program is running normally.
2026-11-30 08:16:10 - MyLogger - WARNING - This is a WARNING message: Something unexpected happened.
2026-11-30 08:16:10 - MyLogger - ERROR - This is an ERROR message: A serious problem occurred.
2026-11-30 08:16:10 - MyLogger - CRITICAL - This is a CRITICAL message: Program may not be able to continue.

FILE OUTPUT:

2026-11-30 08:16:10 - MyLogger - DEBUG - This is a DEBUG message: Detailed diagnostic info.
2026-11-30 08:16:10 - MyLogger - INFO - This is an INFO message: Program is running normally.
2026-11-30 08:16:10 - MyLogger - WARNING - This is a WARNING message: Something unexpected happened.
2026-11-30 08:16:10 - MyLogger - ERROR - This is an ERROR message: A serious problem occurred.
2026-11-30 08:16:10 - MyLogger - CRITICAL - This is a CRITICAL message: Program may not be able to continue.

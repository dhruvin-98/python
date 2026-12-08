import logging


#logging to a file 
logging.basicConfig(level=logging.DEBUG ,filename='log.log' , filemode='w' , format="%(asctime)s %(levelname)s %(message)s")


# logging.debug("debug")
# logging.info("info...")
# logging.warning("warning...")
# logging.error("error...")
# logging.critical("critical...")


#custom logger


logger = logging.getLogger(__name__)


# #handler  - for seperate file
# handler = logging.FileHandler("test.log")

# #formatter
# formatter = logging.Formatter('%(asctime)s %(name)s %(levelname)s %(message)s')

# handler.setFormatter(formatter)
# logger.addHandler(handler)

# logger.info("Tester.....")


# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     logger.error("Calculation failed")


# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     logger.exception("Calculation failed")
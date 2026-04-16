import logging
logging.basicConfig(level=logging.DEBUG, filename='day29file.txt', filemode='a')

try:
    age=int(input("enter your age: "))
except Exception as obj:
    logging.error(obj)
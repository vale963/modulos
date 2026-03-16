import pyodbc

server = 'LAPTOP-V16CKKAA\\SQLEXPRESS'
database = 'shalva'

conexion = pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=' + server + ';'
    'DATABASE=' + database + ';'
    'Trusted_Connection=yes;'
)

cursor = conexion.cursor()
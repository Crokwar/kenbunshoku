import glob
import pandas as pd

report = glob.glob('Reports/DetalleTickets*.xlsx')
report_tickets = report[0]


tickets = pd.read_excel(report_tickets)
data_sites = pd.read_excel('Data/DatosSemaforo.xlsx', sheet_name='Data')

cruzado = pd.merge(
    tickets,
    data_sites[['CÓDIGO CONTRATISTA', 'OPERADOR', 'HORARIO']],
    left_on='Código Operador',
    right_on='CÓDIGO CONTRATISTA',
    how='left'
)

print(cruzado[['#Ticket', 'Código Operador', 'OPERADOR', 'HORARIO', 'Estado']].head())
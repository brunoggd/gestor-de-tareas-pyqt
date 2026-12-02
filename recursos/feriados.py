from PyQt5.QtCore import *
from translate import Translator

import sys
import os
import requests
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtMultimedia import *
from PyQt5.QtMultimediaWidgets import *

api_key = "m8vkw03Vv8kbOmPQ8jtzvWdXXjzpbIKi"
pais = "AR"
anio_actual = QDate.currentDate().year()
mes_actual = QDate.currentDate().month()
meses_diccionario = {
                        "Enero": 1,
                        "Febrero": 2,
                        "Marzo": 3,
                        "Abril": 4,
                        "Mayo": 5,
                        "Junio": 6,
                        "Julio": 7,
                        "Agosto": 8,
                        "Septiembre": 9,
                        "Octubre": 10,
                        "Noviembre": 11,
                        "Diciembre": 12
                        }

def obtener_feriados():
        url = 'https://calendarific.com/api/v2/holidays'
        parametros = {
            "api_key": api_key,
            "country": pais,
            "year": anio_actual
        }

        response = requests.get(url, params=parametros)
        data = response.json()

        feriados = []
        translator = Translator(to_lang="es")
        for feriado in data['response']['holidays']:
            fecha = feriado['date']['datetime']
            razon = feriado['description']
            #razon = translator.translate(razon) 
            feriados.append((fecha['year'], fecha['month'], fecha['day'], razon))

        return feriados
    
def marcar_feriados(feriados,calendario):
    formato = QTextCharFormat()
    formato.setBackground(QBrush(QColor("#66F6FF")))

    for year, month, day, _ in feriados:
        fecha = QDate(year, month, day)
        calendario.setDateTextFormat(fecha, formato)

def mostrar_fecha(date,label,feriados):
    festividad = ""

    for year, month, day, razon in feriados:
        if year == date.year() and month == date.month() and day == date.day():
            festividad = f"Festividad: {razon}"
            break

    formato_fecha_configurada = date.toString("dd-MM-yyyy")
    label.setText(f"Fecha seleccionada: {formato_fecha_configurada}\n{festividad}")
import requests
import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QCalendarWidget, QLabel, QMessageBox, QComboBox, QGridLayout
from PyQt5.QtGui import QTextCharFormat, QBrush, QColor
from PyQt5.QtCore import QDate

api_key = "m8vkw03Vv8kbOmPQ8jtzvWdXXjzpbIKi"
pais = "AR"
año = 2025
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

class Calendario(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calendario")
        self.resize(400, 300)

        #INTERFAZ - SELECCION MES Y AÑO
        layout = QGridLayout()

        self.lblMes = QLabel("Mes:")
        layout.addWidget(self.lblMes,0,0)
        self.cbMes = QComboBox()
        
        #En la lista "meses", se agrega todas las claves del diccionario "meses_diccionario" como items
        meses=[]
        for mes in meses_diccionario:
            meses.append(mes)
        self.cbMes.addItems(meses)
        
        layout.addWidget(self.cbMes,0,1)
        self.setLayout(layout)

        self.lblAño = QLabel("Año:")
        layout.addWidget(self.lblAño,0,2)
        self.cbAño = QComboBox()

        años=["2025","2026"]
        self.cbAño.addItems(años)
        layout.addWidget(self.cbAño,0,3)
        self.setLayout(layout)
        
        #INTERFAZ - CALENDARIO
        self.calendario = QCalendarWidget()
        self.calendario.setGridVisible(True)
        self.calendario.setVerticalHeaderFormat(QCalendarWidget.NoVerticalHeader)
        self.calendario.setHorizontalHeaderFormat(QCalendarWidget.LongDayNames)

        self.calendario.showToday() #Marcar dia hoy
        self.mes_test="Enero"
        #Configuracion inicial del Widget calendario
        self.calendario.setCurrentPage(año,meses_diccionario[self.mes_test]) #Configurar fecha default cuando se abre el calendario (2025, octubre)
        self.cbMes.setCurrentIndex(meses_diccionario[self.mes_test]-1) #Cuando inicia el scrip, configura el mes en "Octubre"
        #Tengo que poner el -1 para que se sincronicen los meses, sino muestra 1 mes adelantado
        #Abstento a modificaciones self.cbMes.setCurrent
        self.cbAño.setCurrentText(str(año)) #Cuando inicia el script, configura el año segun el valor de la variable "año"

        layout.addWidget(self.calendario,1,0,1,4)

        self.label = QLabel("Selecciona una fecha\n")
        layout.addWidget(self.label,2,0,2,4) #El spanning de 2,4 es para que no se muevan los labels de fila 0
        
        #MAIN
        self.feriados = self.obtener_feriados()

        self.marcar_feriados()

        self.calendario.clicked.connect(self.mostrar_fecha)
        self.calendario.setNavigationBarVisible(False) #Des-habilitar seleccion de mes y año del calendario por defecto
        self.cbMes.currentTextChanged.connect(self.actualizar_fechas)
        self.cbAño.currentTextChanged.connect(self.actualizar_fechas) #Evento "currentTextChanged": Cuando se cambia el texto del item, hace una accion
    
    def actualizar_fechas(self):
        self.mes_actual=meses_diccionario[self.cbMes.currentText()]
        self.año_actual=int(self.cbAño.currentText())
        self.calendario.setCurrentPage(self.año_actual,self.mes_actual)

    def obtener_feriados(self):
        url = 'https://calendarific.com/api/v2/holidays'
        parametros = {
            "api_key": api_key,
            "country": pais,
            "year": año
        }

        response = requests.get(url, params=parametros)
        data = response.json()

        self.feriados = []
        
        for feriado in data['response']['holidays']:
            fecha = feriado['date']['datetime']
            razon = feriado['description'] #obtener descripcion de los dias feriados
            self.feriados.append((fecha['year'], fecha['month'], fecha['day'], razon)) #agregar a la lista feriados cada feriado con; año,mes,dia,descripcion

        return self.feriados
    
    def marcar_feriados(self):
        formato = QTextCharFormat()
        formato.setBackground(QBrush(QColor("lightcoral"))) #Color de los dias marcados como feriado en el calendario

        for year, month, day, _ in self.feriados:
            fecha = QDate(year, month, day)
            self.calendario.setDateTextFormat(fecha, formato)

    def mostrar_fecha(self, date):
        festividad = ""

        for year, month, day, razon in self.feriados:
            if year == date.year() and month == date.month() and day == date.day():
                festividad = f"Festividad: {razon}"
                break

        self.label.setText(f"Fecha seleccionada: {date.toString()}\n{festividad}")

if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = Calendario()
    ventana.show()

    sys.exit(app.exec_())

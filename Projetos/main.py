import sys
import datetime
from PyQt5.QtCore import QTimer, QTime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QVBoxLayout, QTimeEdit, QMessageBox, QWidget, QLineEdit, QTableView
)

alarme_hora = []



# Funções
def atualizar_hora():
    now = QTime.currentTime()
    text_hour = now.toString("HH:mm:ss")
    label_hora.setText(text_hour)

    for alarme in alarme_hora:
        if now.toString("HH:mm") == alarme.toString("HH:mm"):
            disparar_alarme()


def disparar_alarme():
    global alarme_hora
    QTimer.singleShot(2000, limpar)
    QMessageBox.information(window, "ALARME!", "⏰ALARME! Hora de acordar!")

def defenir_alarme():
    global alarme_hora
    alarme = input_alarme.time()
    alarme_hora.append(alarme)
    atualizar_lista()

def atualizar_lista():
    lista_alarme.clear()
    for alarme in alarme_hora:
        lista_alarme.addItem(alarme.toString("HH:mm"))

def editar_alarme

def remover_alarme():
    index = lista_alarmes.currentRow()
    if index < 0:
        return
    alarme_hora.pop(index)
    atualizar_lista()

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("PyQt Clock")
window.setGeometry(300, 300, 300, 300)

central = QWidget()
layout = QVBoxLayout()

label_hora = QLabel()
label_hora.setStyleSheet("font-size:32px; text-align:center;")
layout.addWidget(label_hora)

label_alarme = QLabel("Alarme: (nenhum definido)")
layout.addWidget(label_alarme)

input_alarme = QTimeEdit()
input_alarme.setDisplayFormat("HH:mm")
layout.addWidget(input_alarme)

btn_add_alarme = QPushButton("Add Alarm")
btn_add_alarme.clicked.connect(defenir_alarme)
layout.addWidget(btn_add_alarme)

btn_editar = QPushButton("Editar Alarme")
btn_editar.clicked.connect()

central.setLayout(layout)
window.setCentralWidget(central)

timer = QTimer()
timer.timeout.connect(atualizar_hora)
timer.start(1000)

window.show()
sys.exit(app.exec_())

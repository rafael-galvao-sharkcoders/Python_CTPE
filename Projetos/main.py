import sys
import datetime
from PyQt5.QtCore import QTimer, QTime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QVBoxLayout, QTimeEdit, QMessageBox, QWidget, QLineEdit
)

alarme_hora = None

# Funções
def atualizar_hora():
    now = QTime.currentTime()
    text_hour = now.toString("HH:mm:ss")
    label_hora.setText(text_hour)

    if alarme_hora and now.toString("HH:mm") == alarme_hora.toString("HH:mm"):
        disparar_alarme

def disparar_alarme():
    global alarme_hora
    QTimer.singleShot(2000, limpar)
    QMessageBox.information(window, "ALARME!", "⏰ALARME! Hora de acordar!")

def limpar():
    global alarme_hora
    alarme_hora = input_alarme.time()
    label_alarme.setText("Alarme: (Nenhum definido)")

def defenir_alarme():
    global alarme_hora
    alarme_hora = input_alarme.time()
    label_alarme.setText("Alarme:" , alarme_hora.strftime("HH.mm"))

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

central.setLayout(layout)
window.setCentralWidget(central)

timer = QTimer()
timer.timeout.connect(atualizar_hora)
timer.start(1000)

window.show()
sys.exit(app.exec_())
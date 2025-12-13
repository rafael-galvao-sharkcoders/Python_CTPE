import sys
from PyQt5.QtCore import QTimer, QTime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QPushButton, QLabel,
    QVBoxLayout, QTimeEdit, QMessageBox
)

alarmes = []

def atualizar_hora():
    now = QTime.currentTime()
    label_hora.setText(now.toString("HH:mm:ss"))

    for alarme in alarmes[:]:
        if now.toString("HH:mm") == alarme.toString("HH:mm"):
            disparar_alarme(alarme)

def disparar_alarme(alarme):
    alarmes.remove(alarme)
    atualizar_label_alarmes()
    QMessageBox.information(window, "ALARME!", "Hora de acordar")

def definir_alarme():
    alarmes.append(input_alarme.time())
    atualizar_label_alarmes()

def atualizar_label_alarmes():
    if not alarmes:
        label_alarme.setText("Alarmes: (nenhum definido)")
    else:
        horarios = ", ".join(a.toString("HH:mm") for a in alarmes)
        label_alarme.setText(f"Alarmes: {horarios}")

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("PyQt Clock")
window.setGeometry(300, 300, 300, 300)

central = QWidget()
layout = QVBoxLayout()

label_hora = QLabel()
label_hora.setStyleSheet("font-size:32px; text-align:center;")
layout.addWidget(label_hora)

label_alarme = QLabel("Alarmes: (nenhum definido)")
layout.addWidget(label_alarme)

input_alarme = QTimeEdit()
input_alarme.setDisplayFormat("HH:mm")
layout.addWidget(input_alarme)

btn_add_alarme = QPushButton("Adicionar Alarme")
btn_add_alarme.clicked.connect(definir_alarme)
layout.addWidget(btn_add_alarme)

central.setLayout(layout)
window.setCentralWidget(central)

timer = QTimer()
timer.timeout.connect(atualizar_hora)
timer.start(1000)

window.show()
sys.exit(app.exec())
#pip install pyqt5 - в терминал
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
import random
app = QApplication([]) #Приложение
window = QWidget() # Окно приложение
window.resize(400, 400)
window.setWindowTitle('Number generator')
label_winner = QLabel('Победитель:')
label_number = QLabel('?')
button_winner = QPushButton('Сгенерировать')
layout = QVBoxLayout()
layout.addWidget(label_winner)
layout.addWidget(label_number)
layout.addWidget(button_winner)

prizes = {
    1: "East german kitel",
    2: "Crye Presicion AOR1",
    3: "govno",
    4: "drysnya",
    5: "nigga",
    6: "Jamal",
    7: "altyshka",
    8: "dengi",
    9: "10 po informatike",
    10: "Ссанина",
}

def generate_winner():
    number = random.randint(1, 10)
    win = random.choice(prizes)
    label_number.setText(str(number))
    label_winner.setText(f"Приз: {win}")


button_winner.clicked.connect(generate_winner)
window.setLayout(layout)
window.show()
app.exec()

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QMessageBox

class Calculatrice(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculatrice - PyQt5")
        self.setGeometry(200, 200, 300, 200)

        # Champs de saisie
        self.input1 = QLineEdit()
        self.input2 = QLineEdit()
        self.result_label = QLabel("Résultat : ")

        # Boutons
        self.btn_add = QPushButton("Addition (+)")
        self.btn_sub = QPushButton("Soustraction (-)")
        self.btn_mul = QPushButton("Multiplication (×)")
        self.btn_div = QPushButton("Division (÷)")

        # Connexion des boutons aux méthodes
        self.btn_add.clicked.connect(self.addition)
        self.btn_sub.clicked.connect(self.soustraction)
        self.btn_mul.clicked.connect(self.multiplication)
        self.btn_div.clicked.connect(self.division)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Nombre 1 :"))
        layout.addWidget(self.input1)
        layout.addWidget(QLabel("Nombre 2 :"))
        layout.addWidget(self.input2)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_sub)
        btn_layout.addWidget(self.btn_mul)
        btn_layout.addWidget(self.btn_div)

        layout.addLayout(btn_layout)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def get_inputs(self):
        try:
            n1 = float(self.input1.text())
            n2 = float(self.input2.text())
            return n1, n2
        except ValueError:
            QMessageBox.warning(self, "Erreur", "Veuillez entrer deux nombres valides.")
            return None, None

    def addition(self):
        n1, n2 = self.get_inputs()
        if n1 is not None:
            self.result_label.setText(f"Résultat : {n1 + n2}")

    def soustraction(self):
        n1, n2 = self.get_inputs()
        if n1 is not None:
            self.result_label.setText(f"Résultat : {n1 - n2}")

    def multiplication(self):
        n1, n2 = self.get_inputs()
        if n1 is not None:
            self.result_label.setText(f"Résultat : {n1 * n2}")

    def division(self):
        n1, n2 = self.get_inputs()
        if n1 is not None:
            if n2 == 0:
                QMessageBox.warning(self, "Erreur", "Division par zéro impossible.")
            else:
                self.result_label.setText(f"Résultat : {n1 / n2}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculatrice()
    calc.show()
    sys.exit(app.exec_())

import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import QSize, Qt
import paramiko

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("VPS Server GUI")

        self.title = QLabel("VPS Server GUI")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        vbox1 = QVBoxLayout()
        vbox1.addWidget(self.title)

        hbox1 = QHBoxLayout()

        self.ip_adress_title = QLabel("IP Adress:")
        self.ip_adress_line_edit = QLineEdit()

        hbox1.addWidget(self.ip_adress_title)
        hbox1.addWidget(self.ip_adress_line_edit)

        vbox1.addLayout(hbox1)

        hbox2 = QHBoxLayout()

        self.password_title = QLabel("Password:")
        self.password_line_edit = QLineEdit()
        self.password_line_edit.setEchoMode(QLineEdit.EchoMode.Password)

        hbox2.addWidget(self.password_title)
        hbox2.addWidget(self.password_line_edit)

        vbox1.addLayout(hbox2)

        self.connect_button = QPushButton("Connect")
        vbox1.addWidget(self.connect_button)

        self.setLayout(vbox1)

    def connect_to_vps(ip_address, password):
        client = paramiko.SSHClient()
        try:
            client.connect(hostname=ip_address, port=22, username="root", password=password)
            ssh_client = client.invoke_shell()
            
        except Exception as ex:
            print(ex)
        
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
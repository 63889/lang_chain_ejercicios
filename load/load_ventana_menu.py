from PyQt5 import QtWidgets, uic
from load.load_ventana_modelos_basicos import Load_ventana_modelos_basicos
from load.new_load_ventana_langchain import Load_ventana_langchain

class Load_ventana_menu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        #Cargar la interfaz UI
        uic.loadUi("interfaces/ventana_menu.ui", self)
        #Maximizar la ventana
        self.showMaximized()

        #Crear la conexión para los eventos del menu
        self.actionBasicos.triggered.connect(self.abrirVentanaBasicos)
        self.actionLangChain.triggered.connect(self.abrirVentanaLangChain)
        self.actionSalir.triggered.connect(self.cerrarVentana)

    def abrirVentanaBasicos(self):
        self.basicos = Load_ventana_modelos_basicos()
        self.basicos.exec_()

    def abrirVentanaLangChain(self):
        self.langchain = Load_ventana_langchain()
        self.langchain.exec_()

    def cerrarVentana(self):
        self.close()
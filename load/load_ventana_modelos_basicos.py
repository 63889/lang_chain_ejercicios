from PyQt5 import QtWidgets, uic
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation

#from apis.gemini_api import GeminiAPI
from apis.groq_api import GroqAPI

class Load_ventana_modelos_basicos(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        #Cargar la interfaz UI
        self.ui = uic.loadUi("interfaces/ventana_modelos_basicos.ui", self)
        self.show()
        #
        #3.- Configurar contenedores
        #
        #eliminar barra y de titulo - opacidad
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        #Cerrar ventana
        self.boton_salir.clicked.connect(lambda: self.close())
        # mover ventana
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        #menu lateral
        self.boton_menu.clicked.connect(self.mover_menu)
        #Botones para cambiar de página
        self.boton_basico.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_basicos))
        self.boton_historial.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_historial))
        self.boton_chat.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_chat))
        
        # Line editing
        #self.line_edit_basico.editingFinished.connect(self.getText)

        # Botones
        self.boton_procesar_basico.clicked.connect(self.chat_basico)
        self.boton_procesar_chat.clicked.connect(self.chat_chat)
        self.boton_procesar_historial.clicked.connect(self.chat_historial)

        #APIs
        #self.gapi = GeminiAPI()
        self.gapi = GroqAPI() 

        #prompt = ""

    def chat_basico(self):
        #prompt = self.inp_basico
        prompt = self.ui.line_edit_basico.text()
        self.gapi.pregunta(prompt)
        respuesta = self.gapi.imprimir_respuesta()
        #self.ui.text_edit_basico.setPlainText(respuesta)
        self.imprimir(self.ui.text_edit_basico, prompt, respuesta)
        self.ui.line_edit_basico.setText("")

    def chat_chat(self):
        prompt = self.ui.line_edit_chat.text()
        print(prompt)
        self.gapi.historial_limitado(prompt)
        respuesta = self.gapi.imprimir_respuesta()
        print(respuesta)
        #self.ui.text_edit_chat.setPlainText(respuesta)
        self.imprimir(self.ui.text_edit_chat, prompt, respuesta)
        self.ui.line_edit_chat.setText("")
    
    def chat_historial(self):
        prompt = self.ui.line_edit_historial.text()
        print(prompt)
        self.gapi.historial_ilimitado(prompt)
        respuesta = self.gapi.imprimir_respuesta()
        #print(respuesta)
        #self.ui.text_edit_historial.setPlainText(respuesta)
        self.imprimir(self.ui.text_edit_historial, prompt, respuesta)
        self.ui.line_edit_historial.setText("")

    def imprimir(self, text_edit, prompt, respuesta):
        text_edit.append(f"""
                                        <p style='color: green;'><b>Tú:</b> {prompt}</p>
                                        <p style='color: blue;'><b>Groq:</b> {respuesta}</p>""")

    # 6.- mover ventana
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()

    def mover_ventana(self, event):
        if self.isMaximized() == False:			
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

        if event.globalPos().y() <=20:
            self.showMaximized()
        else:
            self.showNormal()

    #7.- Mover menú
    def mover_menu(self):
        if True:			
            width = self.frame_lateral.width()
            widthb = self.boton_menu.width()
            normal = 0
            if width==0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()
            
            self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        
            self.animacionb.setStartValue(width)
            self.animacionb.setEndValue(extender)
            self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacionb.start()
            
from PyQt5 import QtWidgets, uic
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from apis.groq_api import GroqAPI

class Load_ventana_langchain(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        #Cargar la interfaz UI
        self.ui = uic.loadUi("interfaces/ventana_langchain.ui", self)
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
        self.btn_l1.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l1))
        self.btn_l2.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l2))
        # Line editing
        #self.line_edit_basico.editingFinished.connect(self.getText)

        # Botones
        self.btn_procesar_l1.clicked.connect(self.procesar_l1)
        self.btn_procesar_l2.clicked.connect(self.procesar_l2)

        # APIs
        self.gapi = GroqAPI()

    def procesar_l1(self):
        contexto = self.ui.le_l1_contexto.text()
        tema = self.ui.le_l1_tema.text()
        print(f"El contexto es: {contexto} y el tema es: {tema}")
        self.gapi.langchain_simple(contexto=contexto, tema=tema)
        respuesta = self.gapi.imprimir_respuesta()
        #self.ui.text_edit_l1.setPlainText(respuesta)
        self.imprimir(self.ui.text_edit_l1, contexto, tema, respuesta)
        self.ui.le_l1_contexto.setText("")
        self.ui.le_l1_tema.setText("")

    def procesar_l2(self):
        prompt = self.ui.te_texto_l2.toPlainText()
        self.gapi.langchain_2(prompt=prompt)
        respuesta = self.gapi.imprimir_respuesta()
        self.ui.te_resultado_l2.setText(respuesta)
    
    def imprimir(self, text_edit, contexto, tema, respuesta):
        text_edit.append(f"""
                                        <p style='color: green;'><b>Tú:</b> {contexto}<br><b>{tema}</b></p>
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
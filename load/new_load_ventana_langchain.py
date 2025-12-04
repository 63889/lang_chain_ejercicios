from PyQt5 import QtWidgets, uic
from PyQt5 import QtCore
from PyQt5.QtCore import QPropertyAnimation
from apis.groq_api import GroqAPI
from PyQt5.QtWidgets import QFileDialog

class Load_ventana_langchain(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("interfaces/my_very_own_ventana_langchain.ui", self)
        self.show()

        #elimina la barra de titulo y el marco de la ventana
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        #establece la opacidad de la ventana en 1, de modo que nada detrás pueda transparentarse
        self.setWindowOpacity(1)
        self.ui.showMaximized()

        #cerrar la ventana
        self.btn_volver.clicked.connect(lambda: self.close())

        #Botones para cada una de las opciones
        self.btn_l1.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l1))
        self.btn_l2.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l2))
        self.btn_l3.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l3))
        self.btn_l4.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l4))
        self.btn_l5.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l5))
        self.btn_l6.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l6))
        self.btn_l7.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l7))
        self.btn_l8.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_l8))

        #Botones para procesar las entradas
        self.btn_procesar_l1.clicked.connect(self.procesar_l1)
        self.btn_procesar_l2.clicked.connect(self.procesar_l2)
        self.btn_procesar_l3.clicked.connect(self.procesar_l3)
        self.btn_procesar_l4.clicked.connect(self.procesar_l4)
        self.btn_procesar_l5.clicked.connect(self.procesar_l5)
        self.btn_procesar_l6.clicked.connect(self.procesar_l6)
        self.btn_procesar_l7.clicked.connect(self.procesar_l7)
        self.btn_procesar_l8.clicked.connect(self.procesar_l8)

        #Subir archivos
        self.btn_se_archivo_l8.clicked.connect(self.abrir_archivos)
        self.archivo_seleccionado = ""

        #APIs
        self.gapi = GroqAPI()

    
    def procesar_l1(self):
        contexto = self.ui.le_l1_contexto.text()
        tema = self.ui.le_l1_tema.text()
        print(f"El contexto es: {contexto} y el tema es: {tema}")
        self.gapi.langchain_simple(contexto=contexto, tema=tema)
        respuesta = self.gapi.imprimir_respuesta()
        #self.ui.text_edit_l1.setPlainText(respuesta)
        self.imprimir(self.ui.text_edit_l1, contexto=contexto, tema=tema, respuesta=respuesta)
        self.ui.le_l1_contexto.setText("")
        self.ui.le_l1_tema.setText("")

    def procesar_l2(self):
        prompt = self.ui.te_texto_l2.toPlainText()
        solicitud = self.le_idioma_l2.text()
        self.gapi.langchain_2(prompt=prompt, solicitud=solicitud)
        respuesta = self.gapi.imprimir_respuesta()
        self.ui.te_resultado_l2.setText(respuesta)
    
    def procesar_l3(self):
        prompt = self.ui.te_texto_l3.toPlainText()
        solicitud = self.le_idioma_l3. text()
        self.gapi.langchain_3(input=prompt, solicitud=solicitud)
        respuesta = self.gapi.imprimir_respuesta()
        self.ui.te_resultado_l3.setText(respuesta)
    
    def procesar_l4(self):
        texto = self.ui.te_texto_l4.toPlainText()
        instrucciones = self.le_instrucciones_l4.text()
        self.gapi.langchain_4(input=texto, instrucciones=instrucciones)
        respuesta = self.gapi.imprimir_respuesta()
        self.ui.te_resultado_l4.setText(respuesta)
    
    def procesar_l5(self):
        contexto = self.ui.te_texto_l5.toPlainText()
        instruccion1 = self.ui.le_instruccion1_l5.text()
        instruccion2 = self.ui.le_instruccion2_l5.text()

        instrucciones = {
            "contexto": contexto,
            "instruccion1": instruccion1,
            "instruccion2": instruccion2
        }

        self.gapi.langchain_5(instrucciones= instrucciones)

        respuesta = self.gapi.imprimir_respuesta()
        self.ui.te_resultado_l5.setText(respuesta)
    
    def procesar_l6(self):
        prompt = self.ui.te_texto_l6.toPlainText()
        self.gapi.langchain_6(input=prompt)
        respuesta = self.gapi.imprimir_respuesta()
        self.imprimir(self.ui.te_resultado_l6, prompt, respuesta)
        self.ui.te_texto_l6.setText("")
    
    def procesar_l7(self):
        prompt = self.ui.te_texto_l7.toPlainText()
        self.gapi.langchain_7(input=prompt)
        respuesta = self.gapi.imprimir_respuesta()
        self.ui.te_resultado_l7.setText(respuesta)
    
    def procesar_l8(self):
        pregunta = self.ui.te_texto_l8.toPlainText()
        self.gapi.langchain_8(pdf=self.archivo_seleccionado, pregunta=pregunta)
        respuesta = self.gapi.imprimir_respuesta()
        self.imprimir(self.ui.te_resultado_l8, pregunta, respuesta)
        self.ui.te_texto_l8.setText("")

    def abrir_archivos(self):
        # dialog = QFileDialog(None)
        
        # dialog.setOption(QFileDialog.DontUseNativeDialog, True)
        # dialog.setStyleSheet("color: black; background: white;")

        # opciones = dialog.Options()
        #---------------------------------------
        # nombre_archivo , _ = QFileDialog.getOpenFileName(
        #     self, 
        #     "Selecciona un archivo", 
        #     "PDF File (*.pdf);;", 
        #     options=QFileDialog.DontUseNativeDialog
        # )

        # if nombre_archivo:
        #     self.le_archivo_l8.setText(nombre_archivo)
        #-----------------------------------------

        dialog = QFileDialog(self)
        dialog.setFileMode(QFileDialog.ExistingFile)
        dialog.setNameFilter("PDF Files (*.pdf);;Todos los archivos (*.*)")
        dialog.setOption(QFileDialog.DontUseNativeDialog, True)

        dialog.setStyleSheet("""
            QFileDialog {
            background-color: #f8f9fa;
            color: #212529;
            font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
            font-size: 10pt;
        }
        
        /* Barra lateral (Lugares, dispositivos, etc.) */
        QFileDialog QTreeView, QFileDialog QListView {
            background-color: #ffffff;
            color: #0d0d0c !important;
            alternate-background-color: #f1f3f5;
            selection-background-color: #007bff;
            selection-color: white;
            border: 1px solid #ced4da;
            border-radius: 6px;
            padding: 4px;
        }
        
        /* Cabecera de columnas (Nombre, Tamaño, Tipo, Modificado) */
        QFileDialog QHeaderView::section {
            background-color: #e9ecef;
            color: #495057;
            padding: 8px;
            border: none;
            border-bottom: 2px solid #007bff;
            font-weight: bold;
        }
        
        /* Botones del diálogo (Abrir, Cancelar, etc.) */
        QFileDialog QPushButton {
            background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                stop:0 #ff9ede, stop:1 #de9eff);
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 6px;
            min-width: 80px;
            font-weight: bold;
        }
        QFileDialog QPushButton:hover {
            background-color: #0056b3;
        }
        QFileDialog QPushButton:pressed {
            background-color: #004085;
        }
        QFileDialog QPushButton#qt_dialog_cancel_button,
        QFileDialog QPushButton[accessibleName="Cancel"] {
            background-color: #6c757d;
        }
        QFileDialog QPushButton#qt_dialog_cancel_button:hover {
            background-color: #545b62;
        }
        
        /* Barra de ruta y campo de nombre de archivo */
        QFileDialog QLineEdit {
            padding: 8px;
            border: 2px solid #ced4da;
            border-radius: 6px;
            background-color: white;
        }
        QFileDialog QLineEdit:focus {
            border-color: #007bff;
        }
        
        /* Combo de tipo de archivo */
        QFileDialog QComboBox {
            padding: 6px;
            border: 2px solid #ced4da;
            border-radius: 6px;
            background-color: white;
        }
        QFileDialog QComboBox::drop-down {
            border: none;
        }
        
        /* Scrollbars (opcional, para que se vean bien) */
        QScrollBar:vertical {
            background: #f1f3f5;
            width: 12px;
            margin: 0;
            border-radius: 6px;
        }
        QScrollBar::handle:vertical {
            background: #adb5bd;
            min-height: 20px;
            border-radius: 6px;
        }
        QScrollBar::handle:vertical:hover {
            background: #868e96;
        }
        """)

        if dialog.exec_() == QFileDialog.Accepted:
            nombre_archivo = dialog.selectedFiles()[0]
            self.archivo_seleccionado = nombre_archivo
            self.le_archivo_l8.setText(nombre_archivo)

    def imprimir(self, text_edit, contexto, respuesta, tema = ""):
        text_edit.append(f"""
                                        <p style='color: green;'><b>Tú:</b> {contexto}<br><b>{tema}</b></p>
                                        <p style='color: blue;'><b>Groq:</b> {respuesta}</p>""")

    




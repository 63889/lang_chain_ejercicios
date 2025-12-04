from PyQt5 import QtWidgets
import sys
from load.load_ventana_menu import Load_ventana_menu
from dotenv import load_dotenv

def main():
    app = QtWidgets.QApplication(sys.argv)
    ventana = Load_ventana_menu()
    ventana.show()
    sys.exit(app.exec_())

    #crear la memoria
    

if __name__ == '__main__':
    main()
    #load_dotenv()
    
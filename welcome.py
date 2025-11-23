from PyQt5 import QtCore, QtGui, QtWidgets 
from login import Ui_MainWindow2 
class Ui_MainWindow(object): 
def setupUi(self, MainWindow): 
        MainWindow.setObjectName("MainWindow") 
        MainWindow.resize(800, 600) 
        self.centralwidget = QtWidgets.QWidget(MainWindow) 
        self.centralwidget.setObjectName("centralwidget") 
        self.label = QtWidgets.QLabel(self.centralwidget) 
        self.label.setGeometry(QtCore.QRect(0, 0, 801, 551)) 
        self.label.setText("") 
        self.label.setPixmap(QtGui.QPixmap("11.png")) 
        self.label.setScaledContents(True) 
        self.label.setObjectName("label") 
        self.label_2 = QtWidgets.QLabel(self.centralwidget) 
        self.label_2.setGeometry(QtCore.QRect(100, 20, 631, 70)) 
        self.label_2.setStyleSheet("background-color: rgb(255, 255, 255);\n" 
        "color: rgb(0, 0, 0);\n" 
        "font: 75 20pt \"Times New Roman\";") 
        self.label_2.setObjectName("label_2") 
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
         self.pushButton.setGeometry(QtCore.QRect(310, 400, 141, 41)) 
        self.pushButton.setStyleSheet("background-color: rgb(0, 255, 255"); 
        self.pushButton.setObjectName("pushButton") 
        self.pushButton.clicked.connect(self.next_page) 
        MainWindow.setCentralWidget(self.centralwidget) 
        self.menubar = QtWidgets.QMenuBar(MainWindow) 
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21)) 
        self.menubar.setObjectName("menubar") 
        MainWindow.setMenuBar(self.menubar) 
        self.statusbar = QtWidgets.QStatusBar(MainWindow) 
        self.statusbar.setObjectName("statusbar") 
        MainWindow.setStatusBar(self.statusbar) 
        self.retranslateUi(MainWindow) 
        QtCore.QMetaObject.connectSlotsByName(MainWindow) 
    def retranslateUi(self, MainWindow): 
        _translate = QtCore.QCoreApplication.translate 
        MainWindow.setWindowTitle(_translate("MainWindow") 
        self.label_2.setText ("MainWindow", "OBJECT DETECTION”)                     
        self.pushButton.setText(_translate("MainWindow", "NEXT")) 
if __name__ == "__main__": 
    import sys 
    app = QtWidgets.QApplication(sys.argv) 
    MainWindow = QtWidgets.QMainWindow() 
    ui = Ui_MainWindow() 
    ui.setupUi(MainWindow) 
    MainWindow.show() 
    sys.exit(app.exec_())
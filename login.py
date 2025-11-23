from PyQt5 import QtCore, QtGui, QtWidgets 
from _detect import blind 
class Ui_MainWindow2(object): 
     def setupUi(self, MainWindow2): 
        MainWindow2.setObjectName("MainWindow2") 
        MainWindow2.resize(800, 600) 
        self.centralwidget = QtWidgets.QWidget(MainWindow2) 
        self.centralwidget.setObjectName("centralwidget") 
        self.label = QtWidgets.QLabel(self.centralwidget) 
        self.label.setGeometry(QtCore.QRect(-10, -30, 811, 581)) 
        font = QtGui.QFont() 
        font.setPointSize(14) 
        self.label.setFont(font) 
        self.label.setText("") 
        self.label.setPixmap(QtGui.QPixmap("01.jpg")) 
        self.label.setScaledContents(True) 
        self.label.setObjectName("label") 
        self.label_2 = QtWidgets.QLabel(self.centralwidget) 
        self.label_2.setGeometry(QtCore.QRect(220, 50, 371, 51)) 
        self.label_2.setStyleSheet("background-color: rgb(85, 85, 0);\n" 
        "color: rgb(255, 255, 255);\n" 
            "font: 75 14pt \"Times New Roman\";") 
        self.label_2.setObjectName("label_2") 
        self.label_3 = QtWidgets.QLabel(self.centralwidget) 
        self.label_3.setGeometry(QtCore.QRect(160, 160, 191, 51)
        self.label_3.setStyleSheet("background-color: rgb(0, 170, 127);\n" 
        self.label_3.setObjectName("label_3") 
        self.label_4 = QtWidgets.QLabel(self.centralwidget) 
        self.label_4.setGeometry(QtCore.QRect(160, 230, 191, 51)) 
        self.label_4.setStyleSheet("background-color: rgb(0, 170, 127);\n" 
        "color: rgb(0, 0, 0);\n" 
        "font: 75 14pt \"Times New Roman\";") 
        self.label_4.setObjectName("label_4") 
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget) 
        self.lineEdit.setGeometry(QtCore.QRect(400, 160, 201, 41)) 
        self.lineEdit.setObjectName("lineEdit") 
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget) 
        self.lineEdit_2.setGeometry(QtCore.QRect(400, 230, 201, 41)) 
        self.lineEdit_2.setObjectName("lineEdit_2") 
        self.pushButton = QtWidgets.QPushButton(self.centralwidget) 
        self.pushButton.setGeometry(QtCore.QRect(410, 370, 131, 41)) 
        self.pushButton.setObjectName("pushButton") 
        self.pushButton.clicked.connect(self.next_page) 
        MainWindow2.setCentralWidget(self.centralwidget) 
        self.menubar = QtWidgets.QMenuBar(MainWindow2) 
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21)) 
        self.menubar.setObjectName("menubar") 
        MainWindow2.setMenuBar(self.menubar) 
        self.statusbar = QtWidgets.QStatusBar(MainWindow2) 
        self.statusbar.setObjectName("statusbar") 
        MainWindow2.setStatusBar(self.statusbar) 
        
 
 
                                                                      36 
 
        self.retranslateUi(MainWindow2) 
        QtCore.QMetaObject.connectSlotsByName(MainWindow2) 
  def retranslateUi(self, MainWindow2): 
         self.label_2.setText(_translate("MainWindow2", "LOGIN PAGE”))                  
         self.label_3.setText(_translate("MainWindow2", "  USERNAME")) 
         self.label_4.setText(_translate("MainWindow2", "  PASSWORD")) 
         self.pushButton.setText(_translate("MainWindow2", "NEXT")) 
  def next_page(self): 
         n1 = self.lineEdit.text() 
         n2 = self.lineEdit_2.text() 
         if  n1 == 'admin': 
         print("correct username") 
         blind() 
         if n2 == '123': 
         print("correct password") 
         else: 
         print("wrong password") 
         else:  
         print("wrong username") 
  if __name__ == "__main__": 
    import sys 
    app = QtWidgets.QApplication(sys.argv) 
    MainWindow2 = QtWidgets.QMainWindow() 
    ui = Ui_MainWindow2() 
    ui.setupUi(MainWindow2) 
    MainWindow2.show() 
    sys.exit(app.exec_()) 
 
                                                                      37 
 

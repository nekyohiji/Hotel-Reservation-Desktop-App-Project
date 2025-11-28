from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_Login_Window(object):
    def setupUi(self, Login_Window):
        Login_Window.setObjectName("Login_Window")
        Login_Window.resize(670, 614)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/logo,icon/logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Login_Window.setWindowIcon(icon)
        Login_Window.setStyleSheet("QMainWindow { border-image:url(:/bgs/bgnew1.png); }\n"
"")
        Login_Window.setIconSize(QtCore.QSize(47, 47))
        Login_Window.setTabShape(QtWidgets.QTabWidget.Triangular)
        self.centralwidget = QtWidgets.QWidget(Login_Window)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_4 = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout_4.setObjectName("gridLayout_4")
        spacerItem = QtWidgets.QSpacerItem(172, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_4.addItem(spacerItem, 1, 3, 1, 1)
        spacerItem1 = QtWidgets.QSpacerItem(20, 7, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_4.addItem(spacerItem1, 2, 1, 1, 1)
        spacerItem2 = QtWidgets.QSpacerItem(123, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_4.addItem(spacerItem2, 1, 0, 1, 1)
        self.gridLayout_2 = QtWidgets.QGridLayout()
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.ca_btn_login = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(11)
        font.setBold(False)
        font.setItalic(False)
        font.setUnderline(True)
        font.setWeight(9)
        self.ca_btn_login.setFont(font)
        self.ca_btn_login.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.ca_btn_login.setToolTipDuration(-2)
        self.ca_btn_login.setStyleSheet("QPushButton{\n"
"     \n"
"              color: rgb(193, 188, 154);\n"
"            padding: 1px 1px;    \n"
"            border-top-left-radius:10px;\n"
"            border-bottom-left-radius:10px;\n"
"            border-top-right-radius:10px;\n"
"            border-bottom-right-radius:10px;\n"
"            font: 75 11pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"        \n"
"            color:rgb(65, 63, 52);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font-weight:bold;\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.ca_btn_login.setObjectName("ca_btn_login")
        self.gridLayout_2.addWidget(self.ca_btn_login, 3, 0, 1, 1)
        spacerItem3 = QtWidgets.QSpacerItem(46, 27, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_2.addItem(spacerItem3, 2, 0, 1, 1)
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(17)
        sizePolicy.setVerticalStretch(16)
        sizePolicy.setHeightForWidth(self.label_3.sizePolicy().hasHeightForWidth())
        self.label_3.setSizePolicy(sizePolicy)
        self.label_3.setMinimumSize(QtCore.QSize(63, 284))
        self.label_3.setBaseSize(QtCore.QSize(0, 0))
        font = QtGui.QFont()
        font.setPointSize(3)
        self.label_3.setFont(font)
        self.label_3.setStyleSheet("image:url(:/logo,icon/logo.png);\n"
"background-color: rgba(0,0,0,150);\n"
"border-radius:142px; \n"
"\n"
"")
        self.label_3.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.label_3.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.label_3.setLineWidth(11)
        self.label_3.setText("")
        self.label_3.setPixmap(QtGui.QPixmap(":/Logo,icons\'/logo,Icons/logo.png"))
        self.label_3.setScaledContents(True)
        self.label_3.setAlignment(QtCore.Qt.AlignCenter)
        self.label_3.setWordWrap(False)
        self.label_3.setIndent(-1)
        self.label_3.setObjectName("label_3")
        self.gridLayout_2.addWidget(self.label_3, 0, 0, 1, 1)
        self.widget = QtWidgets.QWidget(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widget.sizePolicy().hasHeightForWidth())
        self.widget.setSizePolicy(sizePolicy)
        self.widget.setStyleSheet("background-color: rgba(0,0,0,150);\n"
"border-radius:25px; \n"
"\n"
"")
        self.widget.setObjectName("widget")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.widget)
        self.gridLayout_3.setContentsMargins(18, 11, 18, 11)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.show_pass_login = QtWidgets.QPushButton(self.widget)
        self.show_pass_login.setMinimumSize(QtCore.QSize(15, 15))
        self.show_pass_login.setMaximumSize(QtCore.QSize(15, 15))
        self.show_pass_login.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.show_pass_login.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgb(136, 104, 53);\n"
"            padding: 1px 1px;    \n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"")
        self.show_pass_login.setText("")
        self.show_pass_login.setObjectName("show_pass_login")
        self.horizontalLayout.addWidget(self.show_pass_login)
        self.label_4 = QtWidgets.QLabel(self.widget)
        self.label_4.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(255, 255, 255, 0);\n"
"font: 75 9pt \"Palatino Linotype\";")
        self.label_4.setObjectName("label_4")
        self.horizontalLayout.addWidget(self.label_4)
        self.gridLayout.addLayout(self.horizontalLayout, 4, 0, 1, 1)
        spacerItem4 = QtWidgets.QSpacerItem(35, 13, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem4, 5, 2, 1, 1)
        self.password_le_login = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.password_le_login.sizePolicy().hasHeightForWidth())
        self.password_le_login.setSizePolicy(sizePolicy)
        self.password_le_login.setMinimumSize(QtCore.QSize(250, 33))
        self.password_le_login.setMaximumSize(QtCore.QSize(250, 25))
        self.password_le_login.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
"                       border: 1px solid; \n"
"                                border-color: rgba(201, 157, 82,150); \n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                    background-color:rgba(0,0,0,10)\n"
"                            \n"
"                                } \n"
"QLineEdit:focus {\n"
"    \n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,150)\n"
"            }")
        self.password_le_login.setEchoMode(QtWidgets.QLineEdit.Password)
        self.password_le_login.setClearButtonEnabled(True)
        self.password_le_login.setObjectName("password_le_login")
        self.gridLayout.addWidget(self.password_le_login, 3, 0, 1, 3)
        self.label = QtWidgets.QLabel(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(255, 255, 255, 0);\n"
"font: 75 13pt \"Palatino Linotype\";")
        self.label.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.label.setObjectName("label")
        self.gridLayout.addWidget(self.label, 0, 0, 1, 1, QtCore.Qt.AlignLeft|QtCore.Qt.AlignBottom)
        self.label_2 = QtWidgets.QLabel(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy)
        self.label_2.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(255, 255, 255, 0);\n"
"font: 75 13pt \"Palatino Linotype\";")
        self.label_2.setObjectName("label_2")
        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1, QtCore.Qt.AlignLeft|QtCore.Qt.AlignBottom)
        self.enter_btn_login = QtWidgets.QPushButton(self.widget)
        self.enter_btn_login.setEnabled(False)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.enter_btn_login.sizePolicy().hasHeightForWidth())
        self.enter_btn_login.setSizePolicy(sizePolicy)
        self.enter_btn_login.setMinimumSize(QtCore.QSize(75, 25))
        self.enter_btn_login.setMaximumSize(QtCore.QSize(75, 25))
        self.enter_btn_login.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.enter_btn_login.setToolTip("")
        self.enter_btn_login.setToolTipDuration(0)
        self.enter_btn_login.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgb(136, 104, 53);\n"
"              color: rgb(231, 199, 112);\n"
"            padding: 1px 1px;    \n"
"            border-top-left-radius:10px;\n"
"            border-bottom-left-radius:10px;\n"
"            border-top-right-radius:10px;\n"
"            border-bottom-right-radius:10px;\n"
"            font: 75 11pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"            color:rgb(65, 63, 52);\n"
"            font-weight:bold;\n"
"            text-decoration: underline;\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font-weight:bold;\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.enter_btn_login.setObjectName("enter_btn_login")
        self.gridLayout.addWidget(self.enter_btn_login, 4, 2, 1, 1, QtCore.Qt.AlignRight)
        self.username_le_login = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.username_le_login.sizePolicy().hasHeightForWidth())
        self.username_le_login.setSizePolicy(sizePolicy)
        self.username_le_login.setMinimumSize(QtCore.QSize(250, 33))
        self.username_le_login.setMaximumSize(QtCore.QSize(250, 25))
        font = QtGui.QFont()
        font.setFamily("Nirmala UI Semilight")
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)
        self.username_le_login.setFont(font)
        self.username_le_login.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
"                       border: 1px solid; \n"
"                                border-color: rgba(201, 157, 82,150); \n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                    background-color:rgba(0,0,0,10)\n"
"                            \n"
"                                } \n"
"QLineEdit:focus {\n"
"    \n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,150)\n"
"            }")
        self.username_le_login.setText("")
        self.username_le_login.setFrame(False)
        self.username_le_login.setClearButtonEnabled(True)
        self.username_le_login.setObjectName("username_le_login")
        self.gridLayout.addWidget(self.username_le_login, 1, 0, 1, 3)
        self.gridLayout_3.addLayout(self.gridLayout, 0, 0, 1, 1)
        self.gridLayout_2.addWidget(self.widget, 1, 0, 1, 1)
        self.gridLayout_4.addLayout(self.gridLayout_2, 1, 1, 1, 2)
        spacerItem5 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_4.addItem(spacerItem5, 0, 2, 1, 1)
        Login_Window.setCentralWidget(self.centralwidget)

        self.retranslateUi(Login_Window)
        QtCore.QMetaObject.connectSlotsByName(Login_Window)

        
        
##############################################################################
        
        self.show_pass_login.clicked.connect(lambda: toggleEchoMode(self.password_le_login))
        self.username_le_login.textChanged.connect(self.checkInputs)
        self.password_le_login.textChanged.connect(self.checkInputs)
        
#############################################################################
                        
    def retranslateUi(self, Login_Window):
        _translate = QtCore.QCoreApplication.translate
        Login_Window.setWindowTitle(_translate("Login_Window", "Login-JX Hotel"))
        self.ca_btn_login.setToolTip(_translate("Login_Window", "<html><head/><body><p>Click if you do not have an account yet</p></body></html>"))
        self.ca_btn_login.setText(_translate("Login_Window", "Create an Account"))
        self.label_4.setText(_translate("Login_Window", "Show Password"))
        self.password_le_login.setPlaceholderText(_translate("Login_Window", "Enter your Password"))
        self.label.setText(_translate("Login_Window", "Username"))
        self.label_2.setText(_translate("Login_Window", "Password"))
        self.enter_btn_login.setText(_translate("Login_Window", "Enter"))
        self.enter_btn_login.setShortcut(_translate("Login_Window", "Return"))
        self.username_le_login.setPlaceholderText(_translate("Login_Window", "Enter your Username"))

    def checkInputs(self):
        # Check if either username or password has text inputted
        if self.username_le_login.text() and self.password_le_login.text():
            # Enable the enter button if both username and password have text inputted
            self.enter_btn_login.setEnabled(True)
        else:
            # Disable the enter button if either username or password is empty
            self.enter_btn_login.setEnabled(False)
            
def toggleEchoMode(password_le_login):
                if password_le_login.echoMode() == QtWidgets.QLineEdit.Normal:
                        password_le_login.setEchoMode(QtWidgets.QLineEdit.Password)
                else:
                        password_le_login.setEchoMode(QtWidgets.QLineEdit.Normal)


import Hotel_rc

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Login_Window = QtWidgets.QMainWindow()
    ui = Ui_Login_Window()
    ui.setupUi(Login_Window)
    Login_Window.show()
    sys.exit(app.exec_())
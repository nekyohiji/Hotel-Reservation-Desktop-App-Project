from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox


class Ui_Create_Acc_Window(object):
    def setupUi(self, Create_Acc_Window):
        Create_Acc_Window.setObjectName("Create_Acc_Window")
        Create_Acc_Window.resize(772, 634)
        Create_Acc_Window.setMinimumSize(QtCore.QSize(0, 0))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/logo,icon/logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Create_Acc_Window.setWindowIcon(icon)
        Create_Acc_Window.setStyleSheet("QMainWindow { border-image:url(:/bgs/cr_acc_bg.png);}\n"
        "\n"
        "")
        self.centralwidget = QtWidgets.QWidget(Create_Acc_Window)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_5 = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout_5.setObjectName("gridLayout_5")
        spacerItem = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_5.addItem(spacerItem, 3, 0, 1, 1)
        self.label = QtWidgets.QLabel(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setMinimumSize(QtCore.QSize(60, 60))
        self.label.setMaximumSize(QtCore.QSize(60, 60))
        self.label.setStyleSheet("\n"
        "background-color: rgba(56, 45, 24,75);\n"
        "border-radius:30px; \n"
        "\n"
        "")
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap(":/logo,icon/logo.png"))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")
        self.gridLayout_5.addWidget(self.label, 0, 0, 1, 1)
        self.widget_2 = QtWidgets.QWidget(self.centralwidget)
        self.widget_2.setStyleSheet("")
        self.widget_2.setObjectName("widget_2")
        self.gridLayout_6 = QtWidgets.QGridLayout(self.widget_2)
        self.gridLayout_6.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName("gridLayout_6")
        self.widget = QtWidgets.QWidget(self.widget_2)
        self.widget.setMinimumSize(QtCore.QSize(265, 0))
        self.widget.setMaximumSize(QtCore.QSize(0, 16777215))
        self.widget.setObjectName("widget")
        self.gridLayout = QtWidgets.QGridLayout(self.widget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName("gridLayout")
        self.label_3 = QtWidgets.QLabel(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_3.sizePolicy().hasHeightForWidth())
        self.label_3.setSizePolicy(sizePolicy)
        self.label_3.setMinimumSize(QtCore.QSize(247, 43))
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(15)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(9)
        self.label_3.setFont(font)
        self.label_3.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 50);\n"
        "font: 75 15pt \"Palatino Linotype\";\n"
        "border-radius:10px")
        self.label_3.setObjectName("label_3")
        self.gridLayout.addWidget(self.label_3, 21, 0, 1, 1)
        spacerItem1 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem1, 20, 0, 1, 1)
        self.fn_le_ca = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.fn_le_ca.sizePolicy().hasHeightForWidth())
        self.fn_le_ca.setSizePolicy(sizePolicy)
        self.fn_le_ca.setMinimumSize(QtCore.QSize(0, 30))
        self.fn_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.fn_le_ca.setToolTipDuration(-2)
        self.fn_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.fn_le_ca.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.fn_le_ca.setClearButtonEnabled(True)
        self.fn_le_ca.setObjectName("fn_le_ca")
        self.gridLayout.addWidget(self.fn_le_ca, 4, 0, 1, 1)
        self.mn_le_ca = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.mn_le_ca.sizePolicy().hasHeightForWidth())
        self.mn_le_ca.setSizePolicy(sizePolicy)
        self.mn_le_ca.setMinimumSize(QtCore.QSize(0, 30))
        self.mn_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.mn_le_ca.setToolTipDuration(-2)
        self.mn_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.mn_le_ca.setPlaceholderText("")
        self.mn_le_ca.setClearButtonEnabled(True)
        self.mn_le_ca.setObjectName("mn_le_ca")
        self.gridLayout.addWidget(self.mn_le_ca, 16, 0, 1, 1)
        self.password_le_ca = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.password_le_ca.sizePolicy().hasHeightForWidth())
        self.password_le_ca.setSizePolicy(sizePolicy)
        self.password_le_ca.setMinimumSize(QtCore.QSize(0, 30))
        self.password_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.password_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.password_le_ca.setEchoMode(QtWidgets.QLineEdit.PasswordEchoOnEdit)
        self.password_le_ca.setPlaceholderText("")
        self.password_le_ca.setClearButtonEnabled(True)
        self.password_le_ca.setObjectName("password_le_ca")
        self.gridLayout.addWidget(self.password_le_ca, 30, 0, 1, 1)
        spacerItem2 = QtWidgets.QSpacerItem(40, 8, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem2, 17, 0, 1, 1)
        self.label_7 = QtWidgets.QLabel(self.widget)
        self.label_7.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_7.setObjectName("label_7")
        self.gridLayout.addWidget(self.label_7, 23, 0, 1, 1, QtCore.Qt.AlignBottom)
        self.username_le_ca = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.username_le_ca.sizePolicy().hasHeightForWidth())
        self.username_le_ca.setSizePolicy(sizePolicy)
        self.username_le_ca.setMinimumSize(QtCore.QSize(0, 30))
        self.username_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.username_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.username_le_ca.setClearButtonEnabled(True)
        self.username_le_ca.setObjectName("username_le_ca")
        self.gridLayout.addWidget(self.username_le_ca, 27, 0, 1, 1)
        self.ln_le_ca = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.ln_le_ca.sizePolicy().hasHeightForWidth())
        self.ln_le_ca.setSizePolicy(sizePolicy)
        self.ln_le_ca.setMinimumSize(QtCore.QSize(0, 30))
        self.ln_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.ln_le_ca.setToolTipDuration(-2)
        self.ln_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.ln_le_ca.setPlaceholderText("")
        self.ln_le_ca.setClearButtonEnabled(True)
        self.ln_le_ca.setObjectName("ln_le_ca")
        self.gridLayout.addWidget(self.ln_le_ca, 11, 0, 1, 1)
        self.address_le_ca = QtWidgets.QLineEdit(self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.address_le_ca.sizePolicy().hasHeightForWidth())
        self.address_le_ca.setSizePolicy(sizePolicy)
        self.address_le_ca.setMinimumSize(QtCore.QSize(0, 30))
        self.address_le_ca.setMaximumSize(QtCore.QSize(261, 30))
        self.address_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.address_le_ca.setPlaceholderText("")
        self.address_le_ca.setClearButtonEnabled(True)
        self.address_le_ca.setObjectName("address_le_ca")
        self.gridLayout.addWidget(self.address_le_ca, 19, 0, 1, 1)
        self.label_8 = QtWidgets.QLabel(self.widget)
        self.label_8.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_8.setObjectName("label_8")
        self.gridLayout.addWidget(self.label_8, 29, 0, 1, 1, QtCore.Qt.AlignBottom)
        self.label_11 = QtWidgets.QLabel(self.widget)
        self.label_11.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_11.setObjectName("label_11")
        self.gridLayout.addWidget(self.label_11, 10, 0, 1, 1, QtCore.Qt.AlignBottom)
        spacerItem3 = QtWidgets.QSpacerItem(40, 8, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem3, 28, 0, 1, 1)
        self.label_12 = QtWidgets.QLabel(self.widget)
        self.label_12.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_12.setObjectName("label_12")
        self.gridLayout.addWidget(self.label_12, 13, 0, 1, 1, QtCore.Qt.AlignBottom)
        self.label_9 = QtWidgets.QLabel(self.widget)
        self.label_9.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_9.setObjectName("label_9")
        self.gridLayout.addWidget(self.label_9, 18, 0, 1, 1, QtCore.Qt.AlignBottom)
        spacerItem4 = QtWidgets.QSpacerItem(40, 8, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem4, 9, 0, 1, 1)
        spacerItem5 = QtWidgets.QSpacerItem(40, 8, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem5, 12, 0, 1, 1)
        self.label_10 = QtWidgets.QLabel(self.widget)
        self.label_10.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_10.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.label_10.setWordWrap(True)
        self.label_10.setObjectName("label_10")
        self.gridLayout.addWidget(self.label_10, 2, 0, 1, 1)
        self.gridLayout_6.addWidget(self.widget, 0, 0, 2, 1)
        self.gridLayout_4 = QtWidgets.QGridLayout()
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        self.gridLayout_4.addLayout(self.verticalLayout, 1, 0, 1, 1)
        self.gridLayout_3 = QtWidgets.QGridLayout()
        self.gridLayout_3.setSpacing(0)
        self.gridLayout_3.setObjectName("gridLayout_3")
        spacerItem6 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_3.addItem(spacerItem6, 15, 0, 1, 1)
        spacerItem7 = QtWidgets.QSpacerItem(40, 8, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_3.addItem(spacerItem7, 4, 0, 1, 1)
        self.label_4 = QtWidgets.QLabel(self.widget_2)
        self.label_4.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_4.setObjectName("label_4")
        self.gridLayout_3.addWidget(self.label_4, 13, 0, 1, 1)
        self.confirmpass_le_ca = QtWidgets.QLineEdit(self.widget_2)
        self.confirmpass_le_ca.setMinimumSize(QtCore.QSize(213, 30))
        self.confirmpass_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.confirmpass_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.confirmpass_le_ca.setEchoMode(QtWidgets.QLineEdit.PasswordEchoOnEdit)
        self.confirmpass_le_ca.setClearButtonEnabled(True)
        self.confirmpass_le_ca.setObjectName("confirmpass_le_ca")
        self.gridLayout_3.addWidget(self.confirmpass_le_ca, 14, 0, 1, 1)
        spacerItem8 = QtWidgets.QSpacerItem(40, 148, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_3.addItem(spacerItem8, 11, 0, 1, 1)
        self.bday_de_ca = QtWidgets.QDateEdit(self.widget_2)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bday_de_ca.sizePolicy().hasHeightForWidth())
        self.bday_de_ca.setSizePolicy(sizePolicy)
        self.bday_de_ca.setMinimumSize(QtCore.QSize(203, 25))
        self.bday_de_ca.setMaximumSize(QtCore.QSize(203, 25))
        self.bday_de_ca.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.bday_de_ca.setStyleSheet("QDateEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 75 10pt \"Palatino Linotype\";\n"
        "                                background-color:rgba(0,0,0,0)\n"
        "                                \n"
        "                                } \n"
        "")
        self.bday_de_ca.setReadOnly(False)
        self.bday_de_ca.setButtonSymbols(QtWidgets.QAbstractSpinBox.NoButtons)
        self.bday_de_ca.setCalendarPopup(True)
        self.bday_de_ca.setObjectName("bday_de_ca")
        self.gridLayout_3.addWidget(self.bday_de_ca, 7, 0, 1, 1, QtCore.Qt.AlignHCenter|QtCore.Qt.AlignVCenter)
        spacerItem9 = QtWidgets.QSpacerItem(40, 60, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_3.addItem(spacerItem9, 8, 0, 1, 1)
        self.email_le_ca = QtWidgets.QLineEdit(self.widget_2)
        self.email_le_ca.setMinimumSize(QtCore.QSize(213, 30))
        self.email_le_ca.setMaximumSize(QtCore.QSize(213, 30))
        self.email_le_ca.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
        "                       border: 1px solid; \n"
        "                                border-color: rgba(201, 157, 82,100); \n"
        "                                border-radius: 10px; \n"
        "                                font: 10pt \"Nirmala UI Semilight\";\n"
        "                                background-color:rgba(0,0,0,0);\n"
        "                                border-radius:10px\n"
        "                                } \n"
        "QLineEdit:focus {\n"
        "    color: rgb(255, 225, 225);\n"
        "    border-color: rgb(255, 225, 225);\n"
        "    background-color:rgba(0,0,0,100)\n"
        "            }")
        self.email_le_ca.setClearButtonEnabled(True)
        self.email_le_ca.setObjectName("email_le_ca")
        self.gridLayout_3.addWidget(self.email_le_ca, 3, 0, 1, 1)
        self.label_15 = QtWidgets.QLabel(self.widget_2)
        self.label_15.setMinimumSize(QtCore.QSize(0, 0))
        self.label_15.setMaximumSize(QtCore.QSize(185, 16777215))
        self.label_15.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_15.setObjectName("label_15")
        self.gridLayout_3.addWidget(self.label_15, 5, 0, 1, 1, QtCore.Qt.AlignBottom)
        spacerItem10 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_3.addItem(spacerItem10, 12, 0, 1, 1)
        self.label_5 = QtWidgets.QLabel(self.widget_2)
        self.label_5.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 75);\n"
        "font: 75 8pt ;\n"
        "font: 9pt \"Nirmala UI Semilight\";\n"
        "border-radius:10px")
        self.label_5.setObjectName("label_5")
        self.gridLayout_3.addWidget(self.label_5, 2, 0, 1, 1)
        self.gridLayout_4.addLayout(self.gridLayout_3, 0, 0, 1, 1)
        self.gridLayout_6.addLayout(self.gridLayout_4, 0, 2, 1, 1)
        spacerItem11 = QtWidgets.QSpacerItem(33, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_6.addItem(spacerItem11, 0, 1, 1, 1)
        self.gridLayout_5.addWidget(self.widget_2, 3, 1, 1, 1)
        spacerItem12 = QtWidgets.QSpacerItem(40, 15, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_5.addItem(spacerItem12, 0, 1, 1, 2)
        spacerItem13 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_5.addItem(spacerItem13, 1, 1, 1, 1)
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy)
        self.label_2.setMinimumSize(QtCore.QSize(255, 43))
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(15)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(9)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("color: rgb(231, 199, 112);\n"
        "background-color: rgba(0,0,0, 50);\n"
        "font: 75 15pt \"Palatino Linotype\";\n"
        "border-radius:10px")
        self.label_2.setObjectName("label_2")
        self.gridLayout_5.addWidget(self.label_2, 2, 1, 1, 1, QtCore.Qt.AlignHCenter)
        self.back_btn_ca = QtWidgets.QPushButton(self.centralwidget)
        self.back_btn_ca.setMinimumSize(QtCore.QSize(0, 27))
        self.back_btn_ca.setMaximumSize(QtCore.QSize(70, 16777215))
        self.back_btn_ca.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.back_btn_ca.setStyleSheet("QPushButton{\n"
        "            \n"
        "            background-color: rgba(136, 104, 53,200);\n"
        "color:rgb(255, 218, 124);\n"
        "            padding: 1px 1px;    \n"
        "            font: 75 13pt \"Palatino Linotype\";\n"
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
        self.back_btn_ca.setObjectName("back_btn_ca")
        self.gridLayout_5.addWidget(self.back_btn_ca, 7, 0, 1, 1)
        self.submit_btn_ca = QtWidgets.QPushButton(self.centralwidget)
        self.submit_btn_ca.setEnabled(False)
        self.submit_btn_ca.setMinimumSize(QtCore.QSize(100, 35))
        self.submit_btn_ca.setMaximumSize(QtCore.QSize(100, 35))
        self.submit_btn_ca.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.submit_btn_ca.setToolTipDuration(-2)
        self.submit_btn_ca.setStyleSheet("QPushButton{\n"
        "            \n"
        "            background-color: rgba(136, 104, 53,200);\n"
        "color:rgb(255, 218, 124);\n"
        "            padding: 1px 1px;    \n"
        "            border-top-left-radius:10px;\n"
        "            border-bottom-left-radius:10px;\n"
        "            border-top-right-radius:10px;\n"
        "            border-bottom-right-radius:10px;\n"
        "            font: 75 13pt \"Palatino Linotype\";\n"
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
        self.submit_btn_ca.setObjectName("submit_btn_ca")
        self.gridLayout_5.addWidget(self.submit_btn_ca, 4, 1, 1, 1, QtCore.Qt.AlignRight)
        spacerItem14 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_5.addItem(spacerItem14, 5, 0, 1, 1)
        spacerItem15 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_5.addItem(spacerItem15, 3, 2, 1, 1)
        self.widget_2.raise_()
        self.label.raise_()
        self.submit_btn_ca.raise_()
        self.label_2.raise_()
        self.back_btn_ca.raise_()
        Create_Acc_Window.setCentralWidget(self.centralwidget)

        self.retranslateUi(Create_Acc_Window)
        QtCore.QMetaObject.connectSlotsByName(Create_Acc_Window)
 
        
################NECESSARY FUNCTIONS
        
        self.fn_le_ca.textChanged.connect(self.checkInputs)
        self.mn_le_ca.textChanged.connect(self.checkInputs)
        self.ln_le_ca.textChanged.connect(self.checkInputs)
        self.username_le_ca.textChanged.connect(self.checkInputs)
        self.address_le_ca.textChanged.connect(self.checkInputs)
        self.password_le_ca.textChanged.connect(self.checkInputs)
        self.confirmpass_le_ca.textChanged.connect(self.checkInputs)
        self.email_le_ca.textChanged.connect(self.checkInputs)

################################

    def retranslateUi(self, Create_Acc_Window):
        _translate = QtCore.QCoreApplication.translate
        Create_Acc_Window.setWindowTitle(_translate("Create_Acc_Window", "JX Hotel"))
        self.label_3.setText(_translate("Create_Acc_Window", "Create an Account"))
        self.fn_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Enter your name.</p></body></html>"))
        self.mn_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Enter your middle name if you have one.</p></body></html>"))
        self.password_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>at least 8 characters.</p></body></html>"))
        self.label_7.setText(_translate("Create_Acc_Window", "Create Username"))
        self.username_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Create your username.</p></body></html>"))
        self.ln_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Enter your last name.</p></body></html>"))
        self.address_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Enter your full address.</p></body></html>"))
        self.label_8.setText(_translate("Create_Acc_Window", "Create Password"))
        self.label_11.setText(_translate("Create_Acc_Window", "Last Name"))
        self.label_12.setText(_translate("Create_Acc_Window", "Middle Name"))
        self.label_9.setText(_translate("Create_Acc_Window", "Address"))
        self.label_10.setText(_translate("Create_Acc_Window", "First Name"))
        self.label_4.setText(_translate("Create_Acc_Window", "Confirm Password"))
        self.confirmpass_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Should match to your created password.</p></body></html>"))
        self.bday_de_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Select your birthday.</p></body></html>"))
        self.email_le_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p>Enter your email address.</p></body></html>"))
        self.email_le_ca.setPlaceholderText(_translate("Create_Acc_Window", "*********@gmail.com"))
        self.label_15.setText(_translate("Create_Acc_Window", "Date of Birth"))
        self.label_5.setText(_translate("Create_Acc_Window", "Email Address"))
        self.label_2.setText(_translate("Create_Acc_Window", "Your Personal Information"))
        self.back_btn_ca.setText(_translate("Create_Acc_Window", "Back"))
        self.submit_btn_ca.setToolTip(_translate("Create_Acc_Window", "<html><head/><body><p><span style=\" font-size:9pt;\">Click &quot;submit&quot; if you are done</span></p></body></html>"))
        self.submit_btn_ca.setText(_translate("Create_Acc_Window", "Submit"))
        
        
    def checkInputs(self):
    # Check if any of the QLineEdit widgets have text inputted
        if (
                self.fn_le_ca.text()
                and self.ln_le_ca.text()
                and self.username_le_ca.text()
                and self.address_le_ca.text()
                and self.password_le_ca.text()
                and self.confirmpass_le_ca.text()
                and self.email_le_ca.text()
        ):
                # Enable the submit button if there is any text inputted
                self.submit_btn_ca.setEnabled(True)
        else:
                # Disable the submit button if none of the QLineEdit widgets have text inputted
                self.submit_btn_ca.setEnabled(False)

import Hotel_rc


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Create_Acc_Window = QtWidgets.QMainWindow()
    ui = Ui_Create_Acc_Window()
    ui.setupUi(Create_Acc_Window)
    Create_Acc_Window.show()
    sys.exit(app.exec_())
import sys
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QMainWindow, QTableWidgetItem
from PyQt5.QtWidgets import QApplication, QMainWindow, QLCDNumber
from PyQt5.QtCore import QTimer
from PyQt5.QtCore import Qt
import datetime
from datetime import datetime
            
class Ui_HR_window(object):
    def setupUi(self, HR_window):
        HR_window.setObjectName("HR_window")
        HR_window.resize(1114, 686)
        HR_window.setMinimumSize(QtCore.QSize(0, 0))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/logo,icon/logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        HR_window.setWindowIcon(icon)
        HR_window.setStyleSheet("QMainWindow { border-image:url(:/bgs/hrbg2.png);}\n"
"\n"
"")
        
        HR_window.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowMinimizeButtonHint | QtCore.Qt.WindowMaximizeButtonHint)     
        
        self.centralwidget = QtWidgets.QWidget(HR_window)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.horizontalLayout_24 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_24.setObjectName("horizontalLayout_24")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setMinimumSize(QtCore.QSize(50, 50))
        self.label.setMaximumSize(QtCore.QSize(50, 50))
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap(":/logo,icon/logo.png"))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")
        self.horizontalLayout_24.addWidget(self.label)
        self.horizontalLayout_23 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_23.setObjectName("horizontalLayout_23")
        spacerItem = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_23.addItem(spacerItem)
        self.lcdNumber = QtWidgets.QLCDNumber(self.centralwidget)
        self.lcdNumber.setMinimumSize(QtCore.QSize(161, 31))
        self.lcdNumber.setMaximumSize(QtCore.QSize(161, 31))
        self.lcdNumber.setStyleSheet("QLCDNumber {\n"
"         color:  rgb(231, 199, 112);\n"
"        background-color: rgba(0, 0, 0, 15);\n"
"        border-radius: 10px \n"
"        }")
        self.lcdNumber.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.lcdNumber.setFrameShadow(QtWidgets.QFrame.Raised)
        self.lcdNumber.setSmallDecimalPoint(False)
        self.lcdNumber.setProperty("intValue", 0)
        self.lcdNumber.setObjectName("lcdNumber")
        self.horizontalLayout_23.addWidget(self.lcdNumber)
        self.horizontalLayout_24.addLayout(self.horizontalLayout_23)
        self.gridLayout.addLayout(self.horizontalLayout_24, 0, 0, 1, 1)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        spacerItem1 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_2.addItem(spacerItem1)
        self.log_out_hr = QtWidgets.QPushButton(self.centralwidget)
        self.log_out_hr.setMinimumSize(QtCore.QSize(65, 29))
        self.log_out_hr.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(12)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(9)
        font.setKerning(False)
        self.log_out_hr.setFont(font)
        self.log_out_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.log_out_hr.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgba(170, 0, 0,250 );\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 12pt \"Palatino Linotype\";\n"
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
        self.log_out_hr.setObjectName("log_out_hr")
        self.horizontalLayout_2.addWidget(self.log_out_hr)
        self.gridLayout.addLayout(self.horizontalLayout_2, 2, 0, 1, 1)
        self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
        self.tabWidget.setMinimumSize(QtCore.QSize(0, 400))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.tabWidget.setFont(font)
        self.tabWidget.setStyleSheet("\n"
"\n"
"QTabWidget {\n"
"          color: rgb(231, 199, 112);\n"
"\n"
"        }\n"
"        \n"
"        /* Tab Bar Styles */\n"
"        QTabBar::tab {/* Background color of tabs */\n"
"            background-color:rgba(0,0,0,0);\n"
"            padding: 7px;\n"
"            margin-bottom: 0px;\n"
"               color: rgb(193, 188, 154);\n"
"            font: 75 11pt \"Palatino Linotype\";\n"
"         \n"
"        }\n"
"        \n"
"        QTabBar::tab:hover {\n"
"            background-color:rgba(231, 199, 112,25); /* Background color on hover */\n"
"        }\n"
"        \n"
"        QTabBar::tab:selected {\n"
"            background-color: rgba(231, 199, 112,0); \n"
"            font: 75 14pt \"Palatino Linotype\";\n"
"            color: rgb(231, 199, 112);\n"
"            text-decoration: underline;\n"
"        \n"
"        }\n"
"        \n"
"       ")
        self.tabWidget.setIconSize(QtCore.QSize(1916, 16))
        self.tabWidget.setDocumentMode(True)
        self.tabWidget.setObjectName("tabWidget")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.gridLayout_4 = QtWidgets.QGridLayout(self.tab)
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.label_3 = QtWidgets.QLabel(self.tab)
        self.label_3.setStyleSheet("color: rgb(193, 188, 154);")
        self.label_3.setObjectName("label_3")
        self.horizontalLayout_3.addWidget(self.label_3)
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.rsv_srch_hr = QtWidgets.QLineEdit(self.tab)
        self.rsv_srch_hr.setStyleSheet("QLineEdit {    color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"                                border-color: rgba(193, 188, 154,100);\n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                background-color:rgba(0,0,0,100);\n"
"                \n"
"                                } \n"
"QLineEdit:focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,100)}")
        self.rsv_srch_hr.setObjectName("rsv_srch_hr")
        self.horizontalLayout_4.addWidget(self.rsv_srch_hr)
        spacerItem2 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_4.addItem(spacerItem2)
        self.refresh_btn = QtWidgets.QPushButton(self.tab)
        self.refresh_btn.setMinimumSize(QtCore.QSize(60, 0))
        self.refresh_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.refresh_btn.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: green;\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 10pt \"Palatino Linotype\";\n"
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
        self.refresh_btn.setObjectName("refresh_btn")
        self.horizontalLayout_4.addWidget(self.refresh_btn)
        self.horizontalLayout_3.addLayout(self.horizontalLayout_4)
        self.gridLayout_4.addLayout(self.horizontalLayout_3, 0, 0, 1, 1)
        self.rsv_tbl_hr = QtWidgets.QTableWidget(self.tab)
        self.rsv_tbl_hr.setMinimumSize(QtCore.QSize(490, 0))
        self.rsv_tbl_hr.viewport().setProperty("cursor", QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.rsv_tbl_hr.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.rsv_tbl_hr.setStyleSheet("\n"
"QTableWidget {\n"
"    background-color: rgba(0,0,0,50);\n"
"    alternate-background-color: rgba(224, 224, 224,50 );\n"
"    gridline-color: rgba(192, 192, 192, 200);\n"
"\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgba(193, 188, 154,50);\n"
"    padding: 4px;\n"
"    font-weight: bold;\n"
"    border: 1px solid  rgba(0,0,0, 50);\n"
"font: 11pt \"Palatino Linotype\";\n"
"\n"
"\n"
"}\n"
"\n"
"QTableWidget::item {\n"
"    padding: 0px;\n"
"    border-bottom: 1px solid rgba(192, 192, 192, 50);\n"
"    color: rgb(193, 188, 154);\n"
"    font: 10pt \"MS Serif\";\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgba(192, 192, 192, 50);\n"
"    color: rgb(193, 188, 154);\n"
"}\n"
"\n"
"")
        self.rsv_tbl_hr.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.rsv_tbl_hr.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.rsv_tbl_hr.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.rsv_tbl_hr.setShowGrid(True)
        self.rsv_tbl_hr.setGridStyle(QtCore.Qt.NoPen)
        self.rsv_tbl_hr.setObjectName("rsv_tbl_hr")
        self.rsv_tbl_hr.setColumnCount(9)
        self.rsv_tbl_hr.setRowCount(9)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setVerticalHeaderItem(8, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setHorizontalHeaderItem(8, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(0, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(1, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(2, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(3, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(4, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(5, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(6, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(7, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        self.rsv_tbl_hr.setItem(8, 7, item)
        self.rsv_tbl_hr.horizontalHeader().setCascadingSectionResizes(True)
        self.rsv_tbl_hr.horizontalHeader().setDefaultSectionSize(123)
        self.rsv_tbl_hr.horizontalHeader().setHighlightSections(True)
        self.rsv_tbl_hr.horizontalHeader().setMinimumSectionSize(42)
        self.rsv_tbl_hr.horizontalHeader().setSortIndicatorShown(True)
        self.rsv_tbl_hr.horizontalHeader().setStretchLastSection(True)
        self.rsv_tbl_hr.verticalHeader().setVisible(False)
        self.rsv_tbl_hr.verticalHeader().setDefaultSectionSize(40)
        self.rsv_tbl_hr.verticalHeader().setStretchLastSection(True)
        self.gridLayout_4.addWidget(self.rsv_tbl_hr, 1, 0, 2, 1)
        spacerItem3 = QtWidgets.QSpacerItem(7, 30, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_4.addItem(spacerItem3, 1, 1, 1, 1)
        self.rsv_clndr_hr = QtWidgets.QCalendarWidget(self.tab)
        self.rsv_clndr_hr.setMinimumSize(QtCore.QSize(200, 200))
        self.rsv_clndr_hr.setMaximumSize(QtCore.QSize(300, 16777215))
        self.rsv_clndr_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.rsv_clndr_hr.setStyleSheet("/* Header*/\n"
"\n"
"#rsv_clndr_hr QWidget {\n"
"    alternate-background-color:rgb(225,225,225);\n"
"color: rgb(50,40, 50);\n"
"    font: 75 8pt \"Palatino Linotype\";\n"
"    selection-background-color: rgba(202, 162, 85,225);\n"
"\n"
"}\n"
"\n"
"/*style navigation area*/\n"
"\n"
"Qrsv_clndr_hr QTableView\n"
"{\n"
"    border-width:0px;\n"
"    background-color:rgb(225,225,225);\n"
"    border-bottom: 1px solid;\n"
"\n"
"\n"
"}\n"
"\n"
"\n"
"#qt_calendar_navigationbar{\n"
"    background-color:rgb(225,225,225);\n"
"}\n"
"\n"
"\n"
"#qt_calendar_prevmonth,\n"
"#qt_calendar_nextmonth {\n"
"\n"
"    border:none;\n"
"    qproperty-icon:none;\n"
"\n"
"    min-width: 20px;\n"
"    max-width:20px;\n"
"    min-height:20px;\n"
"    max-height:20px;\n"
"    border-radius: 6px;\n"
"    background-color: transparent;\n"
"    padding: -5px;\n"
"}\n"
"\n"
"#qt_calendar_prevmonth {\n"
"    image:url(:/logo,icon/previcon.png);\n"
"\n"
"     width: 50px; \n"
"    height: 20px;\n"
"\n"
"}\n"
"\n"
"#qt_calendar_nextmonth {\n"
"    margin-right:5px;\n"
"    image:url(:/logo,icon/nexticon.png);\n"
"     width: 50px; \n"
"    height: 20px;\n"
"\n"
"}\n"
"\n"
"#qt_calendar_prevmonth:hover,\n"
"#qt_calendar_nextmonth:hover {\n"
"    background-color:rgba(205, 167, 89,100);\n"
"}\n"
"\n"
"#qt_calendar_prevmonth:pressed,\n"
"#qt_calendar_nextmonth:pressed {\n"
"    background-color:rgba(225,225,225,100)\n"
"}\n"
"\n"
"#qt_calendar_yearedit {\n"
"    min-width: 53 px;\n"
"color:rgb(0,0,0);\n"
"    background-color:rgb(0,0,0);\n"
"    font-size:13px;\n"
"}\n"
"\n"
"\n"
"#qt_calendar_yearedit::down-button {\n"
"    image:url(:/logo,icon/down.png);\n"
"    subcontrol-position:right;\n"
"     width: 50px; \n"
"    height: 20px;\n"
"\n"
"}\n"
"\n"
"#qt_calendar_yearedit::up-button {\n"
"    image:url(:/logo,icon/up.png);\n"
"    subcontrol-position:left;\n"
"     width: 50px; \n"
"    height: 20px;\n"
"\n"
"}\n"
"\n"
"\n"
"#qt_calendar_yearedit::down-button,\n"
"#qt_calendar_yearedit::up-button {\n"
"    width:10 px;\n"
"    height: 10 px;\n"
"    padding: 0px 5px;\n"
"    border-radius:3px;\n"
"}\n"
"\n"
"\n"
"\n"
"#qt_calendar_yearedit::down-button:hover,\n"
"#qt_calendar_yearedit::up-button:hover {\n"
"background-color:rgba(205, 167, 89,100);\n"
"}\n"
"\n"
"#qt_calendar_yearedit::down-button:pressed,\n"
"#qt_calendar_yearedit::up-button:pressed{\n"
"    background-color:rgba(225,225,225,100);}\n"
"\n"
"\n"
"#rsv_clndr_hr QWidget::focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"            }\n"
"\n"
"\n"
"")
        self.rsv_clndr_hr.setFirstDayOfWeek(QtCore.Qt.Monday)
        self.rsv_clndr_hr.setGridVisible(True)
        self.rsv_clndr_hr.setVerticalHeaderFormat(QtWidgets.QCalendarWidget.NoVerticalHeader)
        self.rsv_clndr_hr.setObjectName("rsv_clndr_hr")
        self.gridLayout_4.addWidget(self.rsv_clndr_hr, 1, 2, 1, 1)
        spacerItem4 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_4.addItem(spacerItem4, 1, 3, 1, 1)
        spacerItem5 = QtWidgets.QSpacerItem(20, 193, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_4.addItem(spacerItem5, 2, 2, 1, 1)
        self.tabWidget.addTab(self.tab, "")
        self.widget = QtWidgets.QWidget()
        self.widget.setObjectName("widget")
        self.gridLayout_8 = QtWidgets.QGridLayout(self.widget)
        self.gridLayout_8.setObjectName("gridLayout_8")
        spacerItem6 = QtWidgets.QSpacerItem(20, 505, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_8.addItem(spacerItem6, 0, 0, 2, 1)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        spacerItem7 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem7)
        self.gridLayout_8.addLayout(self.horizontalLayout, 0, 1, 1, 1)
        spacerItem8 = QtWidgets.QSpacerItem(20, 534, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_8.addItem(spacerItem8, 0, 3, 4, 1)
        self.cncl_tbl_hr = QtWidgets.QTableWidget(self.widget)
        self.cncl_tbl_hr.viewport().setProperty("cursor", QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.cncl_tbl_hr.setStyleSheet("\n"
"QTableWidget {\n"
"    background-color: rgba(0,0,0,50);\n"
"    alternate-background-color: rgba(224, 224, 224,50 );\n"
"    gridline-color: rgba(192, 192, 192, 200);\n"
"\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgba(193, 188, 154,50);\n"
"    padding: 5px;\n"
"    font-weight: bold;\n"
"    border: 1px solid  rgba(0,0,0, 50);\n"
"font: 10pt \"Palatino Linotype\";\n"
"\n"
"\n"
"}\n"
"\n"
"QTableWidget::item {\n"
"    padding: 0px;\n"
"    border-bottom: 1px solid rgba(192, 192, 192, 50);\n"
"    color: rgb(193, 188, 154);\n"
"    font: 10pt \"MS Serif\";\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgba(192, 192, 192, 50);\n"
"    color: rgb(193, 188, 154);\n"
"}\n"
"\n"
"")
        self.cncl_tbl_hr.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.cncl_tbl_hr.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.cncl_tbl_hr.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.cncl_tbl_hr.setShowGrid(True)
        self.cncl_tbl_hr.setGridStyle(QtCore.Qt.NoPen)
        self.cncl_tbl_hr.setObjectName("cncl_tbl_hr")
        self.cncl_tbl_hr.setColumnCount(8)
        self.cncl_tbl_hr.setRowCount(9)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(7, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setVerticalHeaderItem(8, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        self.cncl_tbl_hr.setHorizontalHeaderItem(7, item)
        self.cncl_tbl_hr.horizontalHeader().setCascadingSectionResizes(True)
        self.cncl_tbl_hr.horizontalHeader().setDefaultSectionSize(135)
        self.cncl_tbl_hr.horizontalHeader().setHighlightSections(True)
        self.cncl_tbl_hr.horizontalHeader().setMinimumSectionSize(42)
        self.cncl_tbl_hr.horizontalHeader().setSortIndicatorShown(True)
        self.cncl_tbl_hr.horizontalHeader().setStretchLastSection(True)
        self.cncl_tbl_hr.verticalHeader().setVisible(False)
        self.cncl_tbl_hr.verticalHeader().setDefaultSectionSize(40)
        self.cncl_tbl_hr.verticalHeader().setStretchLastSection(True)
        self.gridLayout_8.addWidget(self.cncl_tbl_hr, 1, 1, 1, 2)
        spacerItem9 = QtWidgets.QSpacerItem(501, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_8.addItem(spacerItem9, 2, 1, 1, 2)
        self.cncl_btn_hr = QtWidgets.QPushButton(self.widget)
        self.cncl_btn_hr.setEnabled(False)
        self.cncl_btn_hr.setMinimumSize(QtCore.QSize(211, 38))
        self.cncl_btn_hr.setMaximumSize(QtCore.QSize(211, 38))
        self.cncl_btn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.cncl_btn_hr.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgb(136, 104, 53);\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 15pt \"Palatino Linotype\";\n"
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
        self.cncl_btn_hr.setObjectName("cncl_btn_hr")
        self.gridLayout_8.addWidget(self.cncl_btn_hr, 3, 1, 1, 1)
        self.decline_cncl_hr = QtWidgets.QPushButton(self.widget)
        self.decline_cncl_hr.setEnabled(False)
        self.decline_cncl_hr.setMinimumSize(QtCore.QSize(211, 38))
        self.decline_cncl_hr.setMaximumSize(QtCore.QSize(211, 38))
        self.decline_cncl_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.decline_cncl_hr.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgba(170, 0, 0,250 );\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 15pt \"Palatino Linotype\";\n"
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
        self.decline_cncl_hr.setObjectName("decline_cncl_hr")
        self.gridLayout_8.addWidget(self.decline_cncl_hr, 3, 2, 1, 1)
        self.tabWidget.addTab(self.widget, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.tab_2)
        self.gridLayout_3.setObjectName("gridLayout_3")
        spacerItem10 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_3.addItem(spacerItem10, 0, 0, 1, 1)
        self.gridLayout_2 = QtWidgets.QGridLayout()
        self.gridLayout_2.setVerticalSpacing(12)
        self.gridLayout_2.setObjectName("gridLayout_2")
        spacerItem11 = QtWidgets.QSpacerItem(13, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_2.addItem(spacerItem11, 1, 1, 1, 1)
        spacerItem12 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_2.addItem(spacerItem12, 0, 2, 1, 1)
        self.widget1 = QtWidgets.QWidget(self.tab_2)
        self.widget1.setMinimumSize(QtCore.QSize(210, 0))
        self.widget1.setMaximumSize(QtCore.QSize(210, 16777215))
        self.widget1.setObjectName("widget1")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.widget1)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.label_4 = QtWidgets.QLabel(self.widget1)
        self.label_4.setMaximumSize(QtCore.QSize(200, 16777215))
        self.label_4.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_4.setObjectName("label_4")
        self.verticalLayout.addWidget(self.label_4)
        self.fn_le_hr = QtWidgets.QLineEdit(self.widget1)
        self.fn_le_hr.setMinimumSize(QtCore.QSize(200, 25))
        self.fn_le_hr.setMaximumSize(QtCore.QSize(200, 25))
        self.fn_le_hr.setStyleSheet("QLineEdit {    color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"\n"
"                                border-color: rgba(193, 188, 154,100);\n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                background-color:rgba(0,0,0,50);\n"
"                                border-radius:10px\n"
"                                } \n"
"QLineEdit:focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,100)\n"
"            }")
        self.fn_le_hr.setClearButtonEnabled(True)
        self.fn_le_hr.setObjectName("fn_le_hr")
        self.verticalLayout.addWidget(self.fn_le_hr)
        self.label_5 = QtWidgets.QLabel(self.widget1)
        self.label_5.setMaximumSize(QtCore.QSize(200, 16777215))
        self.label_5.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";")
        self.label_5.setObjectName("label_5")
        self.verticalLayout.addWidget(self.label_5)
        self.ln_le_hr = QtWidgets.QLineEdit(self.widget1)
        self.ln_le_hr.setMinimumSize(QtCore.QSize(200, 25))
        self.ln_le_hr.setMaximumSize(QtCore.QSize(200, 25))
        self.ln_le_hr.setStyleSheet("QLineEdit {    color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"\n"
"                                border-color: rgba(193, 188, 154,100);\n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                background-color:rgba(0,0,0,50);\n"
"                                border-radius:10px\n"
"                                } \n"
"QLineEdit:focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,100)\n"
"            }")
        self.ln_le_hr.setClearButtonEnabled(True)
        self.ln_le_hr.setObjectName("ln_le_hr")
        self.verticalLayout.addWidget(self.ln_le_hr)
        self.label_6 = QtWidgets.QLabel(self.widget1)
        self.label_6.setMaximumSize(QtCore.QSize(200, 16777215))
        self.label_6.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";")
        self.label_6.setObjectName("label_6")
        self.verticalLayout.addWidget(self.label_6)
        self.email_le_hr = QtWidgets.QLineEdit(self.widget1)
        self.email_le_hr.setMinimumSize(QtCore.QSize(200, 25))
        self.email_le_hr.setMaximumSize(QtCore.QSize(200, 25))
        self.email_le_hr.setStyleSheet("QLineEdit {    color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"\n"
"                                border-color: rgba(193, 188, 154,100);\n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                background-color:rgba(0,0,0,50);\n"
"                                border-radius:10px\n"
"                                } \n"
"QLineEdit:focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,100)\n"
"            }")
        self.email_le_hr.setClearButtonEnabled(True)
        self.email_le_hr.setObjectName("email_le_hr")
        self.verticalLayout.addWidget(self.email_le_hr)
        spacerItem13 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout.addItem(spacerItem13)
        self.label_7 = QtWidgets.QLabel(self.widget1)
        self.label_7.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";")
        self.label_7.setObjectName("label_7")
        self.verticalLayout.addWidget(self.label_7)
        self.check_in_hr = QtWidgets.QDateEdit(self.widget1)
        self.check_in_hr.setStyleSheet("QDateEdit {    color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"\n"
"                                border-color: rgba(193, 188, 154,100);\n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                background-color:rgba(0,0,0,50);\n"
"                                border-radius:10px\n"
"                                } \n"
"QDateEdit:focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,100)\n"
"            }")
        self.check_in_hr.setCalendarPopup(True)
        self.check_in_hr.setObjectName("check_in_hr")
        self.verticalLayout.addWidget(self.check_in_hr)
        spacerItem14 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout.addItem(spacerItem14)
        self.label_8 = QtWidgets.QLabel(self.widget1)
        self.label_8.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";")
        self.label_8.setObjectName("label_8")
        self.verticalLayout.addWidget(self.label_8)
        self.check_out_hr = QtWidgets.QDateEdit(self.widget1)
        self.check_out_hr.setStyleSheet("QDateEdit {    color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"\n"
"                                border-color: rgba(193, 188, 154,100);\n"
"                                border-radius: 10px; \n"
"                                font: 10pt \"Nirmala UI Semilight\";\n"
"                                background-color:rgba(0,0,0,50);\n"
"                                border-radius:10px\n"
"                                } \n"
"QDateEdit:focus {\n"
"    color: rgb(255, 225, 225);\n"
"    border-color: rgb(255, 225, 225);\n"
"    background-color:rgba(0,0,0,100)\n"
"            }")
        self.check_out_hr.setCalendarPopup(True)
        self.check_out_hr.setObjectName("check_out_hr")
        self.verticalLayout.addWidget(self.check_out_hr)
        spacerItem15 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout.addItem(spacerItem15)
        self.avail_hr = QtWidgets.QPushButton(self.widget1)
        self.avail_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.avail_hr.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgba(170, 0, 0,250 );\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 12pt \"Palatino Linotype\";\n"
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
        self.avail_hr.setObjectName("avail_hr")
        self.verticalLayout.addWidget(self.avail_hr)
        spacerItem16 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout.addItem(spacerItem16)
        self.reserve_btn_hr = QtWidgets.QPushButton(self.widget1)
        self.reserve_btn_hr.setEnabled(True)
        self.reserve_btn_hr.setMinimumSize(QtCore.QSize(106, 47))
        self.reserve_btn_hr.setMaximumSize(QtCore.QSize(106, 47))
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(14)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(9)
        self.reserve_btn_hr.setFont(font)
        self.reserve_btn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.reserve_btn_hr.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgb(136, 104, 53);\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 14pt \"Palatino Linotype\";\n"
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
        self.reserve_btn_hr.setObjectName("reserve_btn_hr")
        self.verticalLayout.addWidget(self.reserve_btn_hr, 0, QtCore.Qt.AlignHCenter)
        self.gridLayout_2.addWidget(self.widget1, 1, 0, 1, 1)
        self.scrollArea_ = QtWidgets.QScrollArea(self.tab_2)
        self.scrollArea_.setMinimumSize(QtCore.QSize(525, 0))
        self.scrollArea_.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.scrollArea_.setStyleSheet("\n"
"\n"
"QScrollBar:vertical {\n"
"                background-color: rgba(89, 99, 84,0);\n"
"                width: 5px;\n"
"                margin: 0px 0px 0px 0px;\n"
"            }\n"
"            QScrollBar::handle:vertical {\n"
"            background-color: rgba(89, 99, 84,0);\n"
"            min-height: 5px;\n"
"            }\n"
" \n"
"          \n"
"            QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {\n"
"            background-color: rgba(89, 99, 84,0);\n"
"             width: 0px;\n"
"             height: 0px;\n"
"            }\n"
"            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"            background-color: rgba(89, 99, 84,0);\n"
"            background: none;\n"
"            }\n"
"")
        self.scrollArea_.setLineWidth(1)
        self.scrollArea_.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.scrollArea_.setSizeAdjustPolicy(QtWidgets.QAbstractScrollArea.AdjustToContents)
        self.scrollArea_.setWidgetResizable(True)
        self.scrollArea_.setAlignment(QtCore.Qt.AlignCenter)
        self.scrollArea_.setObjectName("scrollArea_")
        self.scrollAreaWidgetContents_2 = QtWidgets.QWidget()
        self.scrollAreaWidgetContents_2.setGeometry(QtCore.QRect(0, 0, 808, 2405))
        self.scrollAreaWidgetContents_2.setObjectName("scrollAreaWidgetContents_2")
        self.gridLayout_5 = QtWidgets.QGridLayout(self.scrollAreaWidgetContents_2)
        self.gridLayout_5.setObjectName("gridLayout_5")
        self.widget_4 = QtWidgets.QWidget(self.scrollAreaWidgetContents_2)
        self.widget_4.setMinimumSize(QtCore.QSize(0, 2300))
        self.widget_4.setMaximumSize(QtCore.QSize(16777215, 2300))
        self.widget_4.setObjectName("widget_4")
        self.widget_2 = QtWidgets.QWidget(self.widget_4)
        self.widget_2.setGeometry(QtCore.QRect(0, 0, 591, 2300))
        self.widget_2.setObjectName("widget_2")
        self.gridLayout_6 = QtWidgets.QGridLayout(self.widget_2)
        self.gridLayout_6.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName("gridLayout_6")
        self.widget_3 = QtWidgets.QWidget(self.widget_2)
        self.widget_3.setObjectName("widget_3")
        self.gridLayout_7 = QtWidgets.QGridLayout(self.widget_3)
        self.gridLayout_7.setObjectName("gridLayout_7")
        self.horizontalLayout_17 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_17.setObjectName("horizontalLayout_17")
        self.horizontalLayout_10 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_10.setObjectName("horizontalLayout_10")
        self.deluxe1_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.deluxe1_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.deluxe1_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.deluxe1_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.deluxe1_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.deluxe1_rbtn_hr.setText("")
        self.deluxe1_rbtn_hr.setObjectName("deluxe1_rbtn_hr")
        self.horizontalLayout_10.addWidget(self.deluxe1_rbtn_hr)
        spacerItem17 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_10.addItem(spacerItem17)
        self.verticalLayout_5 = QtWidgets.QVBoxLayout()
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.label_88 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_88.sizePolicy().hasHeightForWidth())
        self.label_88.setSizePolicy(sizePolicy)
        self.label_88.setMinimumSize(QtCore.QSize(150, 43))
        self.label_88.setMaximumSize(QtCore.QSize(150, 18))
        self.label_88.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_88.setAlignment(QtCore.Qt.AlignCenter)
        self.label_88.setObjectName("label_88")
        self.verticalLayout_5.addWidget(self.label_88)
        self.label_89 = QtWidgets.QLabel(self.widget_3)
        self.label_89.setMinimumSize(QtCore.QSize(150, 150))
        self.label_89.setMaximumSize(QtCore.QSize(150, 150))
        self.label_89.setStyleSheet("")
        self.label_89.setText("")
        self.label_89.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe 1_1.png"))
        self.label_89.setScaledContents(True)
        self.label_89.setObjectName("label_89")
        self.verticalLayout_5.addWidget(self.label_89)
        self.horizontalLayout_10.addLayout(self.verticalLayout_5)
        self.horizontalLayout_17.addLayout(self.horizontalLayout_10)
        self.verticalLayout_23 = QtWidgets.QVBoxLayout()
        self.verticalLayout_23.setSpacing(0)
        self.verticalLayout_23.setObjectName("verticalLayout_23")
        spacerItem18 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_23.addItem(spacerItem18)
        self.label_90 = QtWidgets.QLabel(self.widget_3)
        self.label_90.setMinimumSize(QtCore.QSize(315, 19))
        self.label_90.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.label_90.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_90.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_90.setObjectName("label_90")
        self.verticalLayout_23.addWidget(self.label_90, 0, QtCore.Qt.AlignBottom)
        self.label_91 = QtWidgets.QLabel(self.widget_3)
        self.label_91.setMinimumSize(QtCore.QSize(308, 19))
        self.label_91.setMaximumSize(QtCore.QSize(289, 19))
        self.label_91.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_91.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_91.setObjectName("label_91")
        self.verticalLayout_23.addWidget(self.label_91)
        self.label_92 = QtWidgets.QLabel(self.widget_3)
        self.label_92.setMinimumSize(QtCore.QSize(289, 19))
        self.label_92.setMaximumSize(QtCore.QSize(289, 19))
        self.label_92.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_92.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_92.setObjectName("label_92")
        self.verticalLayout_23.addWidget(self.label_92)
        self.label_93 = QtWidgets.QLabel(self.widget_3)
        self.label_93.setMinimumSize(QtCore.QSize(289, 19))
        self.label_93.setMaximumSize(QtCore.QSize(289, 19))
        self.label_93.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_93.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_93.setObjectName("label_93")
        self.verticalLayout_23.addWidget(self.label_93)
        self.label_94 = QtWidgets.QLabel(self.widget_3)
        self.label_94.setMinimumSize(QtCore.QSize(289, 19))
        self.label_94.setMaximumSize(QtCore.QSize(289, 19))
        self.label_94.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_94.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_94.setObjectName("label_94")
        self.verticalLayout_23.addWidget(self.label_94)
        self.label_95 = QtWidgets.QLabel(self.widget_3)
        self.label_95.setMinimumSize(QtCore.QSize(289, 60))
        self.label_95.setMaximumSize(QtCore.QSize(289, 60))
        self.label_95.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_95.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_95.setObjectName("label_95")
        self.verticalLayout_23.addWidget(self.label_95)
        self.label_17 = QtWidgets.QLabel(self.widget_3)
        self.label_17.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_17.setObjectName("label_17")
        self.verticalLayout_23.addWidget(self.label_17, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_17.addLayout(self.verticalLayout_23)
        self.gridLayout_7.addLayout(self.horizontalLayout_17, 8, 0, 1, 1)
        spacerItem19 = QtWidgets.QSpacerItem(456, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem19, 2, 2, 1, 1)
        self.label_10 = QtWidgets.QLabel(self.widget_3)
        self.label_10.setMinimumSize(QtCore.QSize(0, 50))
        self.label_10.setMaximumSize(QtCore.QSize(10000, 50))
        self.label_10.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 18pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_10.setAlignment(QtCore.Qt.AlignCenter)
        self.label_10.setObjectName("label_10")
        self.gridLayout_7.addWidget(self.label_10, 6, 0, 1, 1)
        spacerItem20 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem20, 13, 0, 1, 1)
        spacerItem21 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem21, 15, 0, 1, 1)
        spacerItem22 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem22, 3, 0, 1, 1)
        self.horizontalLayout_9 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_9.setObjectName("horizontalLayout_9")
        self.horizontalLayout_7 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.economy2_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.economy2_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.economy2_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.economy2_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.economy2_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.economy2_rbtn_hr.setText("")
        self.economy2_rbtn_hr.setObjectName("economy2_rbtn_hr")
        self.horizontalLayout_7.addWidget(self.economy2_rbtn_hr)
        spacerItem23 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_7.addItem(spacerItem23)
        self.verticalLayout_3 = QtWidgets.QVBoxLayout()
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.label_48 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_48.sizePolicy().hasHeightForWidth())
        self.label_48.setSizePolicy(sizePolicy)
        self.label_48.setMinimumSize(QtCore.QSize(150, 42))
        self.label_48.setMaximumSize(QtCore.QSize(150, 18))
        self.label_48.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_48.setAlignment(QtCore.Qt.AlignCenter)
        self.label_48.setObjectName("label_48")
        self.verticalLayout_3.addWidget(self.label_48)
        self.label_49 = QtWidgets.QLabel(self.widget_3)
        self.label_49.setMinimumSize(QtCore.QSize(150, 150))
        self.label_49.setMaximumSize(QtCore.QSize(150, 150))
        self.label_49.setStyleSheet("")
        self.label_49.setText("")
        self.label_49.setPixmap(QtGui.QPixmap(":/Economy Room/economy2_2.jpg"))
        self.label_49.setScaledContents(True)
        self.label_49.setObjectName("label_49")
        self.verticalLayout_3.addWidget(self.label_49)
        self.horizontalLayout_7.addLayout(self.verticalLayout_3)
        self.horizontalLayout_9.addLayout(self.horizontalLayout_7)
        self.verticalLayout_13 = QtWidgets.QVBoxLayout()
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName("verticalLayout_13")
        spacerItem24 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_13.addItem(spacerItem24)
        self.label_50 = QtWidgets.QLabel(self.widget_3)
        self.label_50.setMinimumSize(QtCore.QSize(315, 19))
        self.label_50.setMaximumSize(QtCore.QSize(289, 19))
        self.label_50.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_50.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_50.setObjectName("label_50")
        self.verticalLayout_13.addWidget(self.label_50, 0, QtCore.Qt.AlignBottom)
        self.label_51 = QtWidgets.QLabel(self.widget_3)
        self.label_51.setMinimumSize(QtCore.QSize(311, 19))
        self.label_51.setMaximumSize(QtCore.QSize(289, 19))
        self.label_51.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_51.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_51.setObjectName("label_51")
        self.verticalLayout_13.addWidget(self.label_51)
        self.label_52 = QtWidgets.QLabel(self.widget_3)
        self.label_52.setMinimumSize(QtCore.QSize(289, 19))
        self.label_52.setMaximumSize(QtCore.QSize(289, 19))
        self.label_52.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_52.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_52.setObjectName("label_52")
        self.verticalLayout_13.addWidget(self.label_52)
        self.label_53 = QtWidgets.QLabel(self.widget_3)
        self.label_53.setMinimumSize(QtCore.QSize(289, 19))
        self.label_53.setMaximumSize(QtCore.QSize(289, 19))
        self.label_53.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_53.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_53.setObjectName("label_53")
        self.verticalLayout_13.addWidget(self.label_53)
        self.label_54 = QtWidgets.QLabel(self.widget_3)
        self.label_54.setMinimumSize(QtCore.QSize(289, 19))
        self.label_54.setMaximumSize(QtCore.QSize(289, 19))
        self.label_54.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_54.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_54.setObjectName("label_54")
        self.verticalLayout_13.addWidget(self.label_54)
        self.label_55 = QtWidgets.QLabel(self.widget_3)
        self.label_55.setMinimumSize(QtCore.QSize(289, 60))
        self.label_55.setMaximumSize(QtCore.QSize(289, 71))
        self.label_55.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_55.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_55.setObjectName("label_55")
        self.verticalLayout_13.addWidget(self.label_55)
        self.label_15 = QtWidgets.QLabel(self.widget_3)
        self.label_15.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_15.setObjectName("label_15")
        self.verticalLayout_13.addWidget(self.label_15, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_9.addLayout(self.verticalLayout_13)
        self.gridLayout_7.addLayout(self.horizontalLayout_9, 2, 0, 1, 1)
        spacerItem25 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem25, 20, 0, 1, 1)
        self.horizontalLayout_22 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_22.setObjectName("horizontalLayout_22")
        self.horizontalLayout_15 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_15.setObjectName("horizontalLayout_15")
        self.suite3_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.suite3_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.suite3_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.suite3_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.suite3_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.suite3_rbtn_hr.setText("")
        self.suite3_rbtn_hr.setObjectName("suite3_rbtn_hr")
        self.horizontalLayout_15.addWidget(self.suite3_rbtn_hr)
        spacerItem26 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_15.addItem(spacerItem26)
        self.verticalLayout_10 = QtWidgets.QVBoxLayout()
        self.verticalLayout_10.setObjectName("verticalLayout_10")
        self.label_128 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_128.sizePolicy().hasHeightForWidth())
        self.label_128.setSizePolicy(sizePolicy)
        self.label_128.setMinimumSize(QtCore.QSize(150, 47))
        self.label_128.setMaximumSize(QtCore.QSize(150, 18))
        self.label_128.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_128.setAlignment(QtCore.Qt.AlignCenter)
        self.label_128.setObjectName("label_128")
        self.verticalLayout_10.addWidget(self.label_128)
        self.label_129 = QtWidgets.QLabel(self.widget_3)
        self.label_129.setMinimumSize(QtCore.QSize(150, 150))
        self.label_129.setMaximumSize(QtCore.QSize(150, 150))
        self.label_129.setStyleSheet("")
        self.label_129.setText("")
        self.label_129.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite3_3.jpg"))
        self.label_129.setScaledContents(True)
        self.label_129.setObjectName("label_129")
        self.verticalLayout_10.addWidget(self.label_129)
        self.horizontalLayout_15.addLayout(self.verticalLayout_10)
        self.horizontalLayout_22.addLayout(self.horizontalLayout_15)
        self.verticalLayout_33 = QtWidgets.QVBoxLayout()
        self.verticalLayout_33.setSpacing(0)
        self.verticalLayout_33.setObjectName("verticalLayout_33")
        spacerItem27 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_33.addItem(spacerItem27)
        self.label_130 = QtWidgets.QLabel(self.widget_3)
        self.label_130.setMinimumSize(QtCore.QSize(315, 19))
        self.label_130.setMaximumSize(QtCore.QSize(289, 19))
        self.label_130.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_130.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_130.setObjectName("label_130")
        self.verticalLayout_33.addWidget(self.label_130, 0, QtCore.Qt.AlignBottom)
        self.label_131 = QtWidgets.QLabel(self.widget_3)
        self.label_131.setMinimumSize(QtCore.QSize(308, 19))
        self.label_131.setMaximumSize(QtCore.QSize(289, 19))
        self.label_131.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_131.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_131.setObjectName("label_131")
        self.verticalLayout_33.addWidget(self.label_131)
        self.label_132 = QtWidgets.QLabel(self.widget_3)
        self.label_132.setMinimumSize(QtCore.QSize(289, 19))
        self.label_132.setMaximumSize(QtCore.QSize(289, 19))
        self.label_132.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_132.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_132.setObjectName("label_132")
        self.verticalLayout_33.addWidget(self.label_132)
        self.label_133 = QtWidgets.QLabel(self.widget_3)
        self.label_133.setMinimumSize(QtCore.QSize(289, 19))
        self.label_133.setMaximumSize(QtCore.QSize(289, 19))
        self.label_133.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_133.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_133.setObjectName("label_133")
        self.verticalLayout_33.addWidget(self.label_133)
        self.label_134 = QtWidgets.QLabel(self.widget_3)
        self.label_134.setMinimumSize(QtCore.QSize(289, 19))
        self.label_134.setMaximumSize(QtCore.QSize(289, 19))
        self.label_134.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_134.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_134.setObjectName("label_134")
        self.verticalLayout_33.addWidget(self.label_134)
        self.label_135 = QtWidgets.QLabel(self.widget_3)
        self.label_135.setMinimumSize(QtCore.QSize(289, 60))
        self.label_135.setMaximumSize(QtCore.QSize(289, 73))
        self.label_135.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_135.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_135.setObjectName("label_135")
        self.verticalLayout_33.addWidget(self.label_135)
        self.label_22 = QtWidgets.QLabel(self.widget_3)
        self.label_22.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_22.setObjectName("label_22")
        self.verticalLayout_33.addWidget(self.label_22, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_22.addLayout(self.verticalLayout_33)
        self.gridLayout_7.addLayout(self.horizontalLayout_22, 22, 0, 1, 1)
        spacerItem28 = QtWidgets.QSpacerItem(20, 2279, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_7.addItem(spacerItem28, 0, 1, 23, 1)
        self.horizontalLayout_16 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_16.setObjectName("horizontalLayout_16")
        self.horizontalLayout_6 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_6.setObjectName("horizontalLayout_6")
        self.economy3_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.economy3_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.economy3_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.economy3_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.economy3_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.economy3_rbtn_hr.setText("")
        self.economy3_rbtn_hr.setObjectName("economy3_rbtn_hr")
        self.horizontalLayout_6.addWidget(self.economy3_rbtn_hr)
        spacerItem29 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_6.addItem(spacerItem29)
        self.verticalLayout_4 = QtWidgets.QVBoxLayout()
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.label_56 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_56.sizePolicy().hasHeightForWidth())
        self.label_56.setSizePolicy(sizePolicy)
        self.label_56.setMinimumSize(QtCore.QSize(150, 45))
        self.label_56.setMaximumSize(QtCore.QSize(150, 18))
        self.label_56.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_56.setAlignment(QtCore.Qt.AlignCenter)
        self.label_56.setObjectName("label_56")
        self.verticalLayout_4.addWidget(self.label_56)
        self.label_57 = QtWidgets.QLabel(self.widget_3)
        self.label_57.setMinimumSize(QtCore.QSize(150, 150))
        self.label_57.setMaximumSize(QtCore.QSize(150, 150))
        self.label_57.setStyleSheet("")
        self.label_57.setText("")
        self.label_57.setPixmap(QtGui.QPixmap(":/Economy Room/economy3_3.jpg"))
        self.label_57.setScaledContents(True)
        self.label_57.setObjectName("label_57")
        self.verticalLayout_4.addWidget(self.label_57)
        self.horizontalLayout_6.addLayout(self.verticalLayout_4)
        self.horizontalLayout_16.addLayout(self.horizontalLayout_6)
        self.verticalLayout_15 = QtWidgets.QVBoxLayout()
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName("verticalLayout_15")
        spacerItem30 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_15.addItem(spacerItem30)
        self.label_58 = QtWidgets.QLabel(self.widget_3)
        self.label_58.setMinimumSize(QtCore.QSize(315, 19))
        self.label_58.setMaximumSize(QtCore.QSize(292, 19))
        self.label_58.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_58.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_58.setObjectName("label_58")
        self.verticalLayout_15.addWidget(self.label_58, 0, QtCore.Qt.AlignBottom)
        self.label_59 = QtWidgets.QLabel(self.widget_3)
        self.label_59.setMinimumSize(QtCore.QSize(311, 19))
        self.label_59.setMaximumSize(QtCore.QSize(289, 19))
        self.label_59.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_59.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_59.setObjectName("label_59")
        self.verticalLayout_15.addWidget(self.label_59)
        self.label_60 = QtWidgets.QLabel(self.widget_3)
        self.label_60.setMinimumSize(QtCore.QSize(289, 19))
        self.label_60.setMaximumSize(QtCore.QSize(289, 19))
        self.label_60.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_60.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_60.setObjectName("label_60")
        self.verticalLayout_15.addWidget(self.label_60)
        self.label_61 = QtWidgets.QLabel(self.widget_3)
        self.label_61.setMinimumSize(QtCore.QSize(289, 19))
        self.label_61.setMaximumSize(QtCore.QSize(289, 19))
        self.label_61.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_61.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_61.setObjectName("label_61")
        self.verticalLayout_15.addWidget(self.label_61)
        self.label_62 = QtWidgets.QLabel(self.widget_3)
        self.label_62.setMinimumSize(QtCore.QSize(289, 19))
        self.label_62.setMaximumSize(QtCore.QSize(289, 19))
        self.label_62.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_62.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_62.setObjectName("label_62")
        self.verticalLayout_15.addWidget(self.label_62)
        self.label_63 = QtWidgets.QLabel(self.widget_3)
        self.label_63.setMinimumSize(QtCore.QSize(289, 71))
        self.label_63.setMaximumSize(QtCore.QSize(289, 60))
        self.label_63.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_63.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_63.setObjectName("label_63")
        self.verticalLayout_15.addWidget(self.label_63)
        self.label_16 = QtWidgets.QLabel(self.widget_3)
        self.label_16.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_16.setObjectName("label_16")
        self.verticalLayout_15.addWidget(self.label_16, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_16.addLayout(self.verticalLayout_15)
        self.gridLayout_7.addLayout(self.horizontalLayout_16, 4, 0, 1, 1)
        self.horizontalLayout_21 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_21.setObjectName("horizontalLayout_21")
        self.horizontalLayout_14 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_14.setObjectName("horizontalLayout_14")
        self.suite2_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.suite2_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.suite2_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.suite2_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.suite2_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.suite2_rbtn_hr.setText("")
        self.suite2_rbtn_hr.setObjectName("suite2_rbtn_hr")
        self.horizontalLayout_14.addWidget(self.suite2_rbtn_hr)
        spacerItem31 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_14.addItem(spacerItem31)
        self.verticalLayout_9 = QtWidgets.QVBoxLayout()
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.label_120 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_120.sizePolicy().hasHeightForWidth())
        self.label_120.setSizePolicy(sizePolicy)
        self.label_120.setMinimumSize(QtCore.QSize(150, 49))
        self.label_120.setMaximumSize(QtCore.QSize(150, 18))
        self.label_120.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_120.setAlignment(QtCore.Qt.AlignCenter)
        self.label_120.setObjectName("label_120")
        self.verticalLayout_9.addWidget(self.label_120)
        self.label_121 = QtWidgets.QLabel(self.widget_3)
        self.label_121.setMinimumSize(QtCore.QSize(150, 150))
        self.label_121.setMaximumSize(QtCore.QSize(150, 150))
        self.label_121.setStyleSheet("")
        self.label_121.setText("")
        self.label_121.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite2_2.jpg"))
        self.label_121.setScaledContents(True)
        self.label_121.setObjectName("label_121")
        self.verticalLayout_9.addWidget(self.label_121)
        self.horizontalLayout_14.addLayout(self.verticalLayout_9)
        self.horizontalLayout_21.addLayout(self.horizontalLayout_14)
        self.verticalLayout_31 = QtWidgets.QVBoxLayout()
        self.verticalLayout_31.setSpacing(0)
        self.verticalLayout_31.setObjectName("verticalLayout_31")
        spacerItem32 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_31.addItem(spacerItem32)
        self.label_122 = QtWidgets.QLabel(self.widget_3)
        self.label_122.setMinimumSize(QtCore.QSize(315, 19))
        self.label_122.setMaximumSize(QtCore.QSize(289, 19))
        self.label_122.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_122.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_122.setObjectName("label_122")
        self.verticalLayout_31.addWidget(self.label_122, 0, QtCore.Qt.AlignBottom)
        self.label_123 = QtWidgets.QLabel(self.widget_3)
        self.label_123.setMinimumSize(QtCore.QSize(308, 19))
        self.label_123.setMaximumSize(QtCore.QSize(289, 19))
        self.label_123.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_123.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_123.setObjectName("label_123")
        self.verticalLayout_31.addWidget(self.label_123)
        self.label_124 = QtWidgets.QLabel(self.widget_3)
        self.label_124.setMinimumSize(QtCore.QSize(289, 19))
        self.label_124.setMaximumSize(QtCore.QSize(289, 19))
        self.label_124.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_124.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_124.setObjectName("label_124")
        self.verticalLayout_31.addWidget(self.label_124)
        self.label_125 = QtWidgets.QLabel(self.widget_3)
        self.label_125.setMinimumSize(QtCore.QSize(289, 19))
        self.label_125.setMaximumSize(QtCore.QSize(289, 19))
        self.label_125.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_125.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_125.setObjectName("label_125")
        self.verticalLayout_31.addWidget(self.label_125)
        self.label_126 = QtWidgets.QLabel(self.widget_3)
        self.label_126.setMinimumSize(QtCore.QSize(289, 19))
        self.label_126.setMaximumSize(QtCore.QSize(289, 19))
        self.label_126.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_126.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_126.setObjectName("label_126")
        self.verticalLayout_31.addWidget(self.label_126)
        self.label_127 = QtWidgets.QLabel(self.widget_3)
        self.label_127.setMinimumSize(QtCore.QSize(289, 74))
        self.label_127.setMaximumSize(QtCore.QSize(289, 60))
        self.label_127.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_127.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_127.setObjectName("label_127")
        self.verticalLayout_31.addWidget(self.label_127, 0, QtCore.Qt.AlignTop)
        self.label_21 = QtWidgets.QLabel(self.widget_3)
        self.label_21.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_21.setObjectName("label_21")
        self.verticalLayout_31.addWidget(self.label_21, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_21.addLayout(self.verticalLayout_31)
        self.gridLayout_7.addLayout(self.horizontalLayout_21, 18, 0, 1, 1)
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.economy1_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.economy1_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.economy1_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.economy1_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.economy1_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.economy1_rbtn_hr.setText("")
        self.economy1_rbtn_hr.setObjectName("economy1_rbtn_hr")
        self.horizontalLayout_5.addWidget(self.economy1_rbtn_hr)
        spacerItem33 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_5.addItem(spacerItem33)
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.label_40 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_40.sizePolicy().hasHeightForWidth())
        self.label_40.setSizePolicy(sizePolicy)
        self.label_40.setMinimumSize(QtCore.QSize(150, 37))
        self.label_40.setMaximumSize(QtCore.QSize(150, 18))
        self.label_40.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_40.setAlignment(QtCore.Qt.AlignCenter)
        self.label_40.setObjectName("label_40")
        self.verticalLayout_2.addWidget(self.label_40)
        self.label_41 = QtWidgets.QLabel(self.widget_3)
        self.label_41.setMinimumSize(QtCore.QSize(150, 150))
        self.label_41.setMaximumSize(QtCore.QSize(150, 150))
        self.label_41.setStyleSheet("")
        self.label_41.setText("")
        self.label_41.setPixmap(QtGui.QPixmap(":/Economy Room/economy1_1.jpg"))
        self.label_41.setScaledContents(True)
        self.label_41.setObjectName("label_41")
        self.verticalLayout_2.addWidget(self.label_41)
        self.horizontalLayout_5.addLayout(self.verticalLayout_2)
        self.horizontalLayout_8.addLayout(self.horizontalLayout_5)
        self.verticalLayout_11 = QtWidgets.QVBoxLayout()
        self.verticalLayout_11.setContentsMargins(12, -1, -1, -1)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName("verticalLayout_11")
        spacerItem34 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_11.addItem(spacerItem34)
        self.label_42 = QtWidgets.QLabel(self.widget_3)
        self.label_42.setMinimumSize(QtCore.QSize(289, 19))
        self.label_42.setMaximumSize(QtCore.QSize(289, 19))
        self.label_42.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_42.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_42.setObjectName("label_42")
        self.verticalLayout_11.addWidget(self.label_42, 0, QtCore.Qt.AlignBottom)
        self.label_43 = QtWidgets.QLabel(self.widget_3)
        self.label_43.setMinimumSize(QtCore.QSize(315, 19))
        self.label_43.setMaximumSize(QtCore.QSize(289, 19))
        self.label_43.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_43.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_43.setObjectName("label_43")
        self.verticalLayout_11.addWidget(self.label_43)
        self.label_44 = QtWidgets.QLabel(self.widget_3)
        self.label_44.setMinimumSize(QtCore.QSize(289, 19))
        self.label_44.setMaximumSize(QtCore.QSize(289, 19))
        self.label_44.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_44.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_44.setObjectName("label_44")
        self.verticalLayout_11.addWidget(self.label_44)
        self.label_45 = QtWidgets.QLabel(self.widget_3)
        self.label_45.setMinimumSize(QtCore.QSize(289, 19))
        self.label_45.setMaximumSize(QtCore.QSize(289, 19))
        self.label_45.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_45.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_45.setObjectName("label_45")
        self.verticalLayout_11.addWidget(self.label_45)
        self.label_46 = QtWidgets.QLabel(self.widget_3)
        self.label_46.setMinimumSize(QtCore.QSize(289, 19))
        self.label_46.setMaximumSize(QtCore.QSize(289, 19))
        self.label_46.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_46.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_46.setObjectName("label_46")
        self.verticalLayout_11.addWidget(self.label_46)
        self.label_47 = QtWidgets.QLabel(self.widget_3)
        self.label_47.setMinimumSize(QtCore.QSize(289, 75))
        self.label_47.setMaximumSize(QtCore.QSize(289, 60))
        self.label_47.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_47.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_47.setObjectName("label_47")
        self.verticalLayout_11.addWidget(self.label_47)
        self.label_14 = QtWidgets.QLabel(self.widget_3)
        self.label_14.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_14.setObjectName("label_14")
        self.verticalLayout_11.addWidget(self.label_14, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_8.addLayout(self.verticalLayout_11)
        self.gridLayout_7.addLayout(self.horizontalLayout_8, 0, 0, 1, 1)
        spacerItem35 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem35, 5, 0, 1, 1)
        self.horizontalLayout_19 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_19.setObjectName("horizontalLayout_19")
        self.horizontalLayout_12 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_12.setObjectName("horizontalLayout_12")
        self.deluxe3_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.deluxe3_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.deluxe3_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.deluxe3_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.deluxe3_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.deluxe3_rbtn_hr.setText("")
        self.deluxe3_rbtn_hr.setObjectName("deluxe3_rbtn_hr")
        self.horizontalLayout_12.addWidget(self.deluxe3_rbtn_hr)
        spacerItem36 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_12.addItem(spacerItem36)
        self.verticalLayout_7 = QtWidgets.QVBoxLayout()
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.label_104 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_104.sizePolicy().hasHeightForWidth())
        self.label_104.setSizePolicy(sizePolicy)
        self.label_104.setMinimumSize(QtCore.QSize(150, 46))
        self.label_104.setMaximumSize(QtCore.QSize(150, 18))
        self.label_104.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_104.setAlignment(QtCore.Qt.AlignCenter)
        self.label_104.setObjectName("label_104")
        self.verticalLayout_7.addWidget(self.label_104)
        self.label_105 = QtWidgets.QLabel(self.widget_3)
        self.label_105.setMinimumSize(QtCore.QSize(150, 150))
        self.label_105.setMaximumSize(QtCore.QSize(150, 150))
        self.label_105.setStyleSheet("")
        self.label_105.setText("")
        self.label_105.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe3_3.jpg"))
        self.label_105.setScaledContents(True)
        self.label_105.setObjectName("label_105")
        self.verticalLayout_7.addWidget(self.label_105)
        self.horizontalLayout_12.addLayout(self.verticalLayout_7)
        self.horizontalLayout_19.addLayout(self.horizontalLayout_12)
        self.verticalLayout_27 = QtWidgets.QVBoxLayout()
        self.verticalLayout_27.setSpacing(0)
        self.verticalLayout_27.setObjectName("verticalLayout_27")
        spacerItem37 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_27.addItem(spacerItem37)
        self.label_106 = QtWidgets.QLabel(self.widget_3)
        self.label_106.setMinimumSize(QtCore.QSize(315, 19))
        self.label_106.setMaximumSize(QtCore.QSize(289, 19))
        self.label_106.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_106.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_106.setObjectName("label_106")
        self.verticalLayout_27.addWidget(self.label_106, 0, QtCore.Qt.AlignBottom)
        self.label_107 = QtWidgets.QLabel(self.widget_3)
        self.label_107.setMinimumSize(QtCore.QSize(308, 19))
        self.label_107.setMaximumSize(QtCore.QSize(289, 19))
        self.label_107.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_107.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_107.setObjectName("label_107")
        self.verticalLayout_27.addWidget(self.label_107)
        self.label_108 = QtWidgets.QLabel(self.widget_3)
        self.label_108.setMinimumSize(QtCore.QSize(289, 19))
        self.label_108.setMaximumSize(QtCore.QSize(289, 19))
        self.label_108.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_108.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_108.setObjectName("label_108")
        self.verticalLayout_27.addWidget(self.label_108)
        self.label_109 = QtWidgets.QLabel(self.widget_3)
        self.label_109.setMinimumSize(QtCore.QSize(289, 19))
        self.label_109.setMaximumSize(QtCore.QSize(289, 19))
        self.label_109.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_109.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_109.setObjectName("label_109")
        self.verticalLayout_27.addWidget(self.label_109)
        self.label_110 = QtWidgets.QLabel(self.widget_3)
        self.label_110.setMinimumSize(QtCore.QSize(289, 19))
        self.label_110.setMaximumSize(QtCore.QSize(289, 19))
        self.label_110.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_110.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_110.setObjectName("label_110")
        self.verticalLayout_27.addWidget(self.label_110)
        self.label_111 = QtWidgets.QLabel(self.widget_3)
        self.label_111.setMinimumSize(QtCore.QSize(289, 60))
        self.label_111.setMaximumSize(QtCore.QSize(289, 60))
        self.label_111.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_111.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_111.setObjectName("label_111")
        self.verticalLayout_27.addWidget(self.label_111)
        self.label_19 = QtWidgets.QLabel(self.widget_3)
        self.label_19.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_19.setObjectName("label_19")
        self.verticalLayout_27.addWidget(self.label_19, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_19.addLayout(self.verticalLayout_27)
        self.gridLayout_7.addLayout(self.horizontalLayout_19, 12, 0, 1, 1)
        spacerItem38 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem38, 7, 0, 1, 1)
        self.label_11 = QtWidgets.QLabel(self.widget_3)
        self.label_11.setMinimumSize(QtCore.QSize(0, 50))
        self.label_11.setMaximumSize(QtCore.QSize(1000, 50))
        self.label_11.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 18pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_11.setAlignment(QtCore.Qt.AlignCenter)
        self.label_11.setObjectName("label_11")
        self.gridLayout_7.addWidget(self.label_11, 14, 0, 1, 1)
        self.horizontalLayout_20 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_20.setObjectName("horizontalLayout_20")
        self.horizontalLayout_13 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_13.setObjectName("horizontalLayout_13")
        self.suite1_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.suite1_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.suite1_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.suite1_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.suite1_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.suite1_rbtn_hr.setText("")
        self.suite1_rbtn_hr.setObjectName("suite1_rbtn_hr")
        self.horizontalLayout_13.addWidget(self.suite1_rbtn_hr)
        spacerItem39 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_13.addItem(spacerItem39)
        self.verticalLayout_8 = QtWidgets.QVBoxLayout()
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.label_112 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_112.sizePolicy().hasHeightForWidth())
        self.label_112.setSizePolicy(sizePolicy)
        self.label_112.setMinimumSize(QtCore.QSize(150, 44))
        self.label_112.setMaximumSize(QtCore.QSize(150, 18))
        self.label_112.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_112.setAlignment(QtCore.Qt.AlignCenter)
        self.label_112.setObjectName("label_112")
        self.verticalLayout_8.addWidget(self.label_112)
        self.label_113 = QtWidgets.QLabel(self.widget_3)
        self.label_113.setMinimumSize(QtCore.QSize(150, 150))
        self.label_113.setMaximumSize(QtCore.QSize(150, 150))
        self.label_113.setStyleSheet("")
        self.label_113.setText("")
        self.label_113.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite1_1.jpg"))
        self.label_113.setScaledContents(True)
        self.label_113.setObjectName("label_113")
        self.verticalLayout_8.addWidget(self.label_113)
        self.horizontalLayout_13.addLayout(self.verticalLayout_8)
        self.horizontalLayout_20.addLayout(self.horizontalLayout_13)
        self.verticalLayout_29 = QtWidgets.QVBoxLayout()
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName("verticalLayout_29")
        spacerItem40 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_29.addItem(spacerItem40)
        self.label_114 = QtWidgets.QLabel(self.widget_3)
        self.label_114.setMinimumSize(QtCore.QSize(315, 19))
        self.label_114.setMaximumSize(QtCore.QSize(289, 19))
        self.label_114.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_114.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_114.setObjectName("label_114")
        self.verticalLayout_29.addWidget(self.label_114, 0, QtCore.Qt.AlignBottom)
        self.label_115 = QtWidgets.QLabel(self.widget_3)
        self.label_115.setMinimumSize(QtCore.QSize(308, 19))
        self.label_115.setMaximumSize(QtCore.QSize(289, 19))
        self.label_115.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_115.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_115.setObjectName("label_115")
        self.verticalLayout_29.addWidget(self.label_115)
        self.label_116 = QtWidgets.QLabel(self.widget_3)
        self.label_116.setMinimumSize(QtCore.QSize(289, 19))
        self.label_116.setMaximumSize(QtCore.QSize(289, 19))
        self.label_116.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_116.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_116.setObjectName("label_116")
        self.verticalLayout_29.addWidget(self.label_116)
        self.label_117 = QtWidgets.QLabel(self.widget_3)
        self.label_117.setMinimumSize(QtCore.QSize(289, 19))
        self.label_117.setMaximumSize(QtCore.QSize(289, 19))
        self.label_117.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_117.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_117.setObjectName("label_117")
        self.verticalLayout_29.addWidget(self.label_117)
        self.label_118 = QtWidgets.QLabel(self.widget_3)
        self.label_118.setMinimumSize(QtCore.QSize(289, 19))
        self.label_118.setMaximumSize(QtCore.QSize(289, 19))
        self.label_118.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_118.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_118.setObjectName("label_118")
        self.verticalLayout_29.addWidget(self.label_118)
        self.label_119 = QtWidgets.QLabel(self.widget_3)
        self.label_119.setMinimumSize(QtCore.QSize(289, 73))
        self.label_119.setMaximumSize(QtCore.QSize(289, 60))
        self.label_119.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_119.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_119.setObjectName("label_119")
        self.verticalLayout_29.addWidget(self.label_119)
        self.label_20 = QtWidgets.QLabel(self.widget_3)
        self.label_20.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_20.setObjectName("label_20")
        self.verticalLayout_29.addWidget(self.label_20, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_20.addLayout(self.verticalLayout_29)
        self.gridLayout_7.addLayout(self.horizontalLayout_20, 16, 0, 1, 1)
        spacerItem41 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem41, 1, 0, 1, 1)
        self.horizontalLayout_18 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_18.setObjectName("horizontalLayout_18")
        self.horizontalLayout_11 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_11.setObjectName("horizontalLayout_11")
        self.deluxe2_rbtn_hr = QtWidgets.QRadioButton(self.widget_3)
        self.deluxe2_rbtn_hr.setMinimumSize(QtCore.QSize(19, 13))
        self.deluxe2_rbtn_hr.setMaximumSize(QtCore.QSize(19, 13))
        self.deluxe2_rbtn_hr.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.deluxe2_rbtn_hr.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(50, 40, 50);\n"
"\n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.deluxe2_rbtn_hr.setText("")
        self.deluxe2_rbtn_hr.setObjectName("deluxe2_rbtn_hr")
        self.horizontalLayout_11.addWidget(self.deluxe2_rbtn_hr)
        spacerItem42 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_11.addItem(spacerItem42)
        self.verticalLayout_6 = QtWidgets.QVBoxLayout()
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.label_96 = QtWidgets.QLabel(self.widget_3)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_96.sizePolicy().hasHeightForWidth())
        self.label_96.setSizePolicy(sizePolicy)
        self.label_96.setMinimumSize(QtCore.QSize(150, 47))
        self.label_96.setMaximumSize(QtCore.QSize(150, 18))
        self.label_96.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(50,40, 50,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"\n"
"")
        self.label_96.setAlignment(QtCore.Qt.AlignCenter)
        self.label_96.setObjectName("label_96")
        self.verticalLayout_6.addWidget(self.label_96)
        self.label_97 = QtWidgets.QLabel(self.widget_3)
        self.label_97.setMinimumSize(QtCore.QSize(150, 150))
        self.label_97.setMaximumSize(QtCore.QSize(150, 150))
        self.label_97.setStyleSheet("")
        self.label_97.setText("")
        self.label_97.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe2_2.jpg"))
        self.label_97.setScaledContents(True)
        self.label_97.setObjectName("label_97")
        self.verticalLayout_6.addWidget(self.label_97)
        self.horizontalLayout_11.addLayout(self.verticalLayout_6)
        self.horizontalLayout_18.addLayout(self.horizontalLayout_11)
        self.verticalLayout_25 = QtWidgets.QVBoxLayout()
        self.verticalLayout_25.setSpacing(0)
        self.verticalLayout_25.setObjectName("verticalLayout_25")
        spacerItem43 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_25.addItem(spacerItem43)
        self.label_98 = QtWidgets.QLabel(self.widget_3)
        self.label_98.setMinimumSize(QtCore.QSize(315, 19))
        self.label_98.setMaximumSize(QtCore.QSize(289, 19))
        self.label_98.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_98.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_98.setObjectName("label_98")
        self.verticalLayout_25.addWidget(self.label_98, 0, QtCore.Qt.AlignBottom)
        self.label_99 = QtWidgets.QLabel(self.widget_3)
        self.label_99.setMinimumSize(QtCore.QSize(308, 19))
        self.label_99.setMaximumSize(QtCore.QSize(289, 19))
        self.label_99.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_99.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_99.setObjectName("label_99")
        self.verticalLayout_25.addWidget(self.label_99)
        self.label_100 = QtWidgets.QLabel(self.widget_3)
        self.label_100.setMinimumSize(QtCore.QSize(289, 19))
        self.label_100.setMaximumSize(QtCore.QSize(289, 19))
        self.label_100.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_100.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_100.setObjectName("label_100")
        self.verticalLayout_25.addWidget(self.label_100)
        self.label_101 = QtWidgets.QLabel(self.widget_3)
        self.label_101.setMinimumSize(QtCore.QSize(289, 19))
        self.label_101.setMaximumSize(QtCore.QSize(289, 19))
        self.label_101.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_101.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_101.setObjectName("label_101")
        self.verticalLayout_25.addWidget(self.label_101)
        self.label_102 = QtWidgets.QLabel(self.widget_3)
        self.label_102.setMinimumSize(QtCore.QSize(289, 19))
        self.label_102.setMaximumSize(QtCore.QSize(289, 19))
        self.label_102.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_102.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_102.setObjectName("label_102")
        self.verticalLayout_25.addWidget(self.label_102)
        self.label_103 = QtWidgets.QLabel(self.widget_3)
        self.label_103.setMinimumSize(QtCore.QSize(289, 60))
        self.label_103.setMaximumSize(QtCore.QSize(289, 60))
        self.label_103.setStyleSheet("color:rgb(102, 102, 81);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_103.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_103.setObjectName("label_103")
        self.verticalLayout_25.addWidget(self.label_103)
        self.label_18 = QtWidgets.QLabel(self.widget_3)
        self.label_18.setStyleSheet("color: rgb(50,40, 50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_18.setObjectName("label_18")
        self.verticalLayout_25.addWidget(self.label_18, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_18.addLayout(self.verticalLayout_25)
        self.gridLayout_7.addLayout(self.horizontalLayout_18, 10, 0, 1, 1)
        spacerItem44 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem44, 9, 0, 1, 1)
        spacerItem45 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem45, 11, 0, 1, 1)
        spacerItem46 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_7.addItem(spacerItem46, 17, 0, 1, 1)
        self.gridLayout_6.addWidget(self.widget_3, 0, 0, 1, 1)
        self.gridLayout_5.addWidget(self.widget_4, 1, 0, 1, 1)
        self.label_12 = QtWidgets.QLabel(self.scrollAreaWidgetContents_2)
        self.label_12.setMinimumSize(QtCore.QSize(500, 50))
        self.label_12.setMaximumSize(QtCore.QSize(1000, 50))
        self.label_12.setStyleSheet("color: rgb(50,40, 50);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 18pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_12.setAlignment(QtCore.Qt.AlignCenter)
        self.label_12.setObjectName("label_12")
        self.gridLayout_5.addWidget(self.label_12, 0, 0, 1, 1)
        spacerItem47 = QtWidgets.QSpacerItem(40, 25, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_5.addItem(spacerItem47, 2, 0, 1, 1)
        self.scrollArea_.setWidget(self.scrollAreaWidgetContents_2)
        self.gridLayout_2.addWidget(self.scrollArea_, 1, 2, 1, 1)
        self.gridLayout_3.addLayout(self.gridLayout_2, 0, 1, 1, 1)
        self.tabWidget.addTab(self.tab_2, "")
        self.gridLayout.addWidget(self.tabWidget, 1, 0, 1, 1)
        HR_window.setCentralWidget(self.centralwidget)

        self.retranslateUi(HR_window)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(HR_window)


    def retranslateUi(self, HR_window):
        _translate = QtCore.QCoreApplication.translate
        HR_window.setWindowTitle(_translate("HR_window", "JX-Hotel"))
        self.log_out_hr.setText(_translate("HR_window", "Exit"))
        self.label_3.setText(_translate("HR_window", "Search:"))
        self.refresh_btn.setText(_translate("HR_window", "CANCEL"))
        self.rsv_tbl_hr.setToolTip(_translate("HR_window", "<html><head/><body><p>The reservation details of our guest will appear here.</p></body></html>"))
        item = self.rsv_tbl_hr.verticalHeaderItem(0)
        item.setText(_translate("HR_window", "1."))
        item = self.rsv_tbl_hr.verticalHeaderItem(1)
        item.setText(_translate("HR_window", "2."))
        item = self.rsv_tbl_hr.verticalHeaderItem(2)
        item.setText(_translate("HR_window", "3."))
        item = self.rsv_tbl_hr.verticalHeaderItem(3)
        item.setText(_translate("HR_window", "4."))
        item = self.rsv_tbl_hr.verticalHeaderItem(4)
        item.setText(_translate("HR_window", "5."))
        item = self.rsv_tbl_hr.verticalHeaderItem(5)
        item.setText(_translate("HR_window", "6."))
        item = self.rsv_tbl_hr.verticalHeaderItem(6)
        item.setText(_translate("HR_window", "7."))
        item = self.rsv_tbl_hr.verticalHeaderItem(7)
        item.setText(_translate("HR_window", "8."))
        item = self.rsv_tbl_hr.verticalHeaderItem(8)
        item.setText(_translate("HR_window", "9."))
        item = self.rsv_tbl_hr.horizontalHeaderItem(0)
        item.setText(_translate("HR_window", "Guest Name"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(1)
        item.setText(_translate("HR_window", "Email"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(2)
        item.setText(_translate("HR_window", "Check -in Date"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(3)
        item.setText(_translate("HR_window", "Check-out Date"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(4)
        item.setText(_translate("HR_window", "Room Type"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(5)
        item.setText(_translate("HR_window", "Reservation ID"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(6)
        item.setText(_translate("HR_window", "Receipt"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(7)
        item.setText(_translate("HR_window", "Scheduled"))
        item = self.rsv_tbl_hr.horizontalHeaderItem(8)
        item.setText(_translate("HR_window", "Status"))
        __sortingEnabled = self.rsv_tbl_hr.isSortingEnabled()
        self.rsv_tbl_hr.setSortingEnabled(False)
        self.rsv_tbl_hr.setSortingEnabled(__sortingEnabled)
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), _translate("HR_window", "Reservations"))
        self.cncl_tbl_hr.setToolTip(_translate("HR_window", "<html><head/><body><p>Select the reservation you need to cancel. </p></body></html>"))
        item = self.cncl_tbl_hr.verticalHeaderItem(0)
        item.setText(_translate("HR_window", "1."))
        item = self.cncl_tbl_hr.verticalHeaderItem(1)
        item.setText(_translate("HR_window", "2."))
        item = self.cncl_tbl_hr.verticalHeaderItem(2)
        item.setText(_translate("HR_window", "3."))
        item = self.cncl_tbl_hr.verticalHeaderItem(3)
        item.setText(_translate("HR_window", "4."))
        item = self.cncl_tbl_hr.verticalHeaderItem(4)
        item.setText(_translate("HR_window", "5."))
        item = self.cncl_tbl_hr.verticalHeaderItem(5)
        item.setText(_translate("HR_window", "6."))
        item = self.cncl_tbl_hr.verticalHeaderItem(6)
        item.setText(_translate("HR_window", "7."))
        item = self.cncl_tbl_hr.verticalHeaderItem(7)
        item.setText(_translate("HR_window", "8."))
        item = self.cncl_tbl_hr.verticalHeaderItem(8)
        item.setText(_translate("HR_window", "9."))
        item = self.cncl_tbl_hr.horizontalHeaderItem(0)
        item.setText(_translate("HR_window", "Guest Name"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(1)
        item.setText(_translate("HR_window", "Email"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(2)
        item.setText(_translate("HR_window", "Reservation ID"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(3)
        item.setText(_translate("HR_window", "Check-in Date"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(4)
        item.setText(_translate("HR_window", "Check-out Date"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(5)
        item.setText(_translate("HR_window", "Room Type"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(6)
        item.setText(_translate("HR_window", "Cancellation Date"))
        item = self.cncl_tbl_hr.horizontalHeaderItem(7)
        item.setText(_translate("HR_window", "Cancellation Reason"))
        self.cncl_btn_hr.setToolTip(_translate("HR_window", "<html><head/><body><p><span style=\" font-size:9pt;\">Click &quot; Cancel Reservation&quot; if you are done selecting the reservation you need to cancel.</span></p></body></html>"))
        self.cncl_btn_hr.setText(_translate("HR_window", "Cancel Reservation"))
        self.decline_cncl_hr.setToolTip(_translate("HR_window", "<html><head/><body><p><span style=\" font-size:9pt;\">Click &quot; Cancel Reservation&quot; if you are done selecting the reservation you need to cancel.</span></p></body></html>"))
        self.decline_cncl_hr.setText(_translate("HR_window", "Decline Request"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.widget), _translate("HR_window", "Cancellation"))
        self.label_4.setText(_translate("HR_window", "First Name"))
        self.label_5.setText(_translate("HR_window", "Last Name"))
        self.label_6.setText(_translate("HR_window", "Email"))
        self.label_7.setText(_translate("HR_window", "Check -in Date"))
        self.label_8.setText(_translate("HR_window", "Check-out Date"))
        self.avail_hr.setText(_translate("HR_window", "Check Room Availability"))
        self.reserve_btn_hr.setText(_translate("HR_window", "Reserve"))
        self.reserve_btn_hr.setShortcut(_translate("HR_window", "Return"))
        self.scrollArea_.setToolTip(_translate("HR_window", "<html><head/><body><p>choose one room according to your preference</p></body></html>"))
        self.label_88.setText(_translate("HR_window", "Deluxe 1"))
        self.label_90.setText(_translate("HR_window", "Room Type:"))
        self.label_91.setText(_translate("HR_window", "Deluxe Room with kings size bed"))
        self.label_92.setText(_translate("HR_window", "Occupancy:"))
        self.label_93.setText(_translate("HR_window", "Maximum of 2-8 persons"))
        self.label_94.setText(_translate("HR_window", "Amenities:"))
        self.label_95.setText(_translate("HR_window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi"))
        self.label_17.setText(_translate("HR_window", "₱ 8,500.00"))
        self.label_10.setText(_translate("HR_window", "Deluxe Rooms"))
        self.label_48.setText(_translate("HR_window", "Economy 2"))
        self.label_50.setText(_translate("HR_window", "Room Type:"))
        self.label_51.setText(_translate("HR_window", "Economy Room with queen-size bed or two single beds"))
        self.label_52.setText(_translate("HR_window", "Occupancy:"))
        self.label_53.setText(_translate("HR_window", "Maximum of 2-3 persons"))
        self.label_54.setText(_translate("HR_window", "Amenities:"))
        self.label_55.setText(_translate("HR_window", "Air conditioning\n"
"Free Wi-Fi\n"
"Flat-screen TV\n"
"Garden View"))
        self.label_15.setText(_translate("HR_window", "₱ 6,500.00"))
        self.label_128.setText(_translate("HR_window", "Suite 3"))
        self.label_130.setText(_translate("HR_window", "Room Type:"))
        self.label_131.setText(_translate("HR_window", "Experience the supreme offers we have"))
        self.label_132.setText(_translate("HR_window", "Occupancy:"))
        self.label_133.setText(_translate("HR_window", "Maximum of 30 people"))
        self.label_134.setText(_translate("HR_window", "Amenities:"))
        self.label_135.setText(_translate("HR_window", "Air conditioning/Own Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi/Pool/Theater Room/Three Master bedroom"))
        self.label_22.setText(_translate("HR_window", "₱ 10,000.00"))
        self.label_56.setText(_translate("HR_window", "Economy 3"))
        self.label_58.setText(_translate("HR_window", "Room Type:"))
        self.label_59.setText(_translate("HR_window", "Economy Room with queen-size bed or two single beds"))
        self.label_60.setText(_translate("HR_window", "Occupancy:"))
        self.label_61.setText(_translate("HR_window", "Maximum of 2-3 persons"))
        self.label_62.setText(_translate("HR_window", "Amenities:"))
        self.label_63.setText(_translate("HR_window", "Air conditioning\n"
"Free Wi-Fi\n"
"Flat-screen TV\n"
"Easy Pool Access"))
        self.label_16.setText(_translate("HR_window", "₱ 6,500.00"))
        self.label_120.setText(_translate("HR_window", "Suite 2"))
        self.label_122.setText(_translate("HR_window", "Room Type:"))
        self.label_123.setText(_translate("HR_window", "Experience the supreme offers we have"))
        self.label_124.setText(_translate("HR_window", "Occupancy:"))
        self.label_125.setText(_translate("HR_window", "Maximum of 30 people"))
        self.label_126.setText(_translate("HR_window", "Amenities:"))
        self.label_127.setText(_translate("HR_window", "Air conditioning/Own Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi/Pool/Theater Room/Three Master bedroom"))
        self.label_21.setText(_translate("HR_window", "₱ 10,000.00"))
        self.label_40.setText(_translate("HR_window", "Economy 1"))
        self.label_42.setText(_translate("HR_window", "Room Type:"))
        self.label_43.setText(_translate("HR_window", "Economy Room with queen-size bed or two single beds"))
        self.label_44.setText(_translate("HR_window", "Occupancy:"))
        self.label_45.setText(_translate("HR_window", "Maximum of 2-3 persons"))
        self.label_46.setText(_translate("HR_window", "Amenities:"))
        self.label_47.setText(_translate("HR_window", "Air conditioning\n"
"Free Wi-Fi\n"
"Flat-screen TV\n"
"City View"))
        self.label_14.setText(_translate("HR_window", "₱ 6,500.00"))
        self.label_104.setText(_translate("HR_window", "Deluxe 3"))
        self.label_106.setText(_translate("HR_window", "Room Type:"))
        self.label_107.setText(_translate("HR_window", "Deluxe Room with king size beds"))
        self.label_108.setText(_translate("HR_window", "Occupancy:"))
        self.label_109.setText(_translate("HR_window", "Maximum of 2-8 persons"))
        self.label_110.setText(_translate("HR_window", "Amenities:"))
        self.label_111.setText(_translate("HR_window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"Garden View \n"
"Personal Pool"))
        self.label_19.setText(_translate("HR_window", "₱ 8,500.00"))
        self.label_11.setText(_translate("HR_window", "Suite Rooms"))
        self.label_112.setText(_translate("HR_window", "Suite 1"))
        self.label_114.setText(_translate("HR_window", "Room Type:"))
        self.label_115.setText(_translate("HR_window", "Experience the supreme offers we have"))
        self.label_116.setText(_translate("HR_window", "Occupancy:"))
        self.label_117.setText(_translate("HR_window", "Maximum of 30 people"))
        self.label_118.setText(_translate("HR_window", "Amenities:"))
        self.label_119.setText(_translate("HR_window", "Air conditioning/Own Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi/Pool/Theater Room/Three Master bedroom"))
        self.label_20.setText(_translate("HR_window", "₱ 10,000.00"))
        self.label_96.setText(_translate("HR_window", "Deluxe 2"))
        self.label_98.setText(_translate("HR_window", "Room Type:"))
        self.label_99.setText(_translate("HR_window", "Deluxe Room with king size bed"))
        self.label_100.setText(_translate("HR_window", "Occupancy:"))
        self.label_101.setText(_translate("HR_window", "Maximum of 2-8 persons"))
        self.label_102.setText(_translate("HR_window", "Amenities:"))
        self.label_103.setText(_translate("HR_window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"City View\n"
"Bathtub"))
        self.label_18.setText(_translate("HR_window", "₱ 8,500.00"))
        self.label_12.setText(_translate("HR_window", "Economy Rooms"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), _translate("HR_window", "Walk-ins"))
                
        self.timer = QTimer(HR_window)
        self.timer.timeout.connect(self.lcd_number)
        self.timer.start(1000)
 

    def lcd_number(self):
        time = datetime.now()
        formatted_time = time.strftime("%H:%M:%S")
        self.lcdNumber.setDigitCount(12)
        self.lcdNumber.display(formatted_time)
                
    


    
    #############################################################################

import Hotel_rc


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    HR_window = QtWidgets.QMainWindow()
    ui = Ui_HR_window()
    ui.setupUi(HR_window)
    HR_window.show()
    sys.exit(app.exec_())
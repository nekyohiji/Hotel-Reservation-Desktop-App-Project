from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QMainWindow, QFileDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Guest_Window()
        self.ui.setupUi(self)

        self.ui.log_out_btn_gst.clicked.connect(self.log_out_guest)
        self.ui.receipt_btn_gst.clicked.connect(self.receipt)
        
    def log_out_guest(self):
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Message")
        msg_box.setText("Closing this window will logout your account. Do you want to proceed?")
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg_box.setDefaultButton(QMessageBox.No)

        response = msg_box.exec_()

        if response == QMessageBox.Yes:
            self.close()
            
    def receipt(self):
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getOpenFileName(self, "Select Image", "",
                                                   "Images (*.png *.xpm *.jpg *.jpeg *.bmp *.gif)", options=options)
        if file_name:
            # Assuming you have a method or way to add the item to the list widget
            print("File selected:", file_name)
            



class Ui_Guest_Window(object):
    def setupUi(self, Guest_Window):
        Guest_Window.setObjectName("Guest_Window")
        Guest_Window.resize(1076, 701)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Guest_Window.sizePolicy().hasHeightForWidth())
        Guest_Window.setSizePolicy(sizePolicy)
        Guest_Window.setMinimumSize(QtCore.QSize(0, 0))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/logo,icon/logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        Guest_Window.setWindowIcon(icon)
        Guest_Window.setStyleSheet("QMainWindow { border-image:url(:/bgs/bgnew2.png); }\n"
"")
        Guest_Window.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowMinimizeButtonHint | QtCore.Qt.WindowMaximizeButtonHint)     
        self.centralwidget = QtWidgets.QWidget(Guest_Window)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_2.setSpacing(0)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.menu_gst = QtWidgets.QPushButton(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.menu_gst.sizePolicy().hasHeightForWidth())
        self.menu_gst.setSizePolicy(sizePolicy)
        self.menu_gst.setMinimumSize(QtCore.QSize(50, 50))
        self.menu_gst.setMaximumSize(QtCore.QSize(50, 50))
        self.menu_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.menu_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(255, 255, 255,0);\n"
"            color: rgb(230, 224, 183);\n"
"            padding: 1px 1px;    \n"
"            margin: 5px 4px;\n"
"           border-radius: 10px;\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 ); \n"
"        }")
        self.menu_gst.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap(":/logo,icon/menuu.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.menu_gst.setIcon(icon1)
        self.menu_gst.setIconSize(QtCore.QSize(37, 40))
        self.menu_gst.setCheckable(True)
        self.menu_gst.setAutoRepeat(False)
        self.menu_gst.setAutoExclusive(False)
        self.menu_gst.setFlat(True)
        self.menu_gst.setObjectName("menu_gst")
        self.gridLayout_2.addWidget(self.menu_gst, 0, 1, 1, 1)
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setMinimumSize(QtCore.QSize(154, 551))
        self.widget.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.widget.setStyleSheet("background-color: rgba(207, 171, 93,50);")
        self.widget.setObjectName("widget")
        self.gridLayout = QtWidgets.QGridLayout(self.widget)
        self.gridLayout.setContentsMargins(0, 11, 0, 14)
        self.gridLayout.setHorizontalSpacing(14)
        self.gridLayout.setVerticalSpacing(0)
        self.gridLayout.setObjectName("gridLayout")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setContentsMargins(0, 19, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setMinimumSize(QtCore.QSize(100, 100))
        self.label.setMaximumSize(QtCore.QSize(100, 100))
        self.label.setStyleSheet("\n"
"background-color: rgba(0,0,0,50);\n"
"border-radius:50px; \n"
"\n"
"")
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap(":/logo,icon/logo.png"))
        self.label.setScaledContents(True)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label, 0, QtCore.Qt.AlignHCenter|QtCore.Qt.AlignVCenter)
        spacerItem = QtWidgets.QSpacerItem(40, 21, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout.addItem(spacerItem)
        self.home_btn_gst = QtWidgets.QPushButton(self.widget)
        self.home_btn_gst.setMinimumSize(QtCore.QSize(152, 39))
        self.home_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.home_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(255, 255, 255,0);\n"
"              color: rgb(193, 188, 154);\n"
"            padding: 1px 1px;    \n"
"            border-radius:10px;\n"
"            font: 75 13pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"            color:rgb(65, 63, 52);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font: 75 17pt \"Palatino Linotype\";\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.home_btn_gst.setCheckable(True)
        self.home_btn_gst.setAutoExclusive(True)
        self.home_btn_gst.setObjectName("home_btn_gst")
        self.verticalLayout.addWidget(self.home_btn_gst)
        self.rooms_btn_gst = QtWidgets.QPushButton(self.widget)
        self.rooms_btn_gst.setMinimumSize(QtCore.QSize(152, 39))
        self.rooms_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.rooms_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(255, 255, 255,0);\n"
"              color: rgb(193, 188, 154);\n"
"            padding: 1px 1px;    \n"
"            border-radius:10px;\n"
"            font: 75 13pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"            color:rgb(65, 63, 52);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font: 75 17pt \"Palatino Linotype\";\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.rooms_btn_gst.setCheckable(True)
        self.rooms_btn_gst.setAutoExclusive(True)
        self.rooms_btn_gst.setObjectName("rooms_btn_gst")
        self.verticalLayout.addWidget(self.rooms_btn_gst)
        self.reservation_btn_gst = QtWidgets.QPushButton(self.widget)
        self.reservation_btn_gst.setMinimumSize(QtCore.QSize(152, 39))
        self.reservation_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.reservation_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(255, 255, 255,0);\n"
"              color: rgb(193, 188, 154);\n"
"            padding: 1px 1px;    \n"
"            border-radius:10px;\n"
"            font: 75 13pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"            color:rgb(65, 63, 52);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font: 75 17pt \"Palatino Linotype\";\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.reservation_btn_gst.setCheckable(True)
        self.reservation_btn_gst.setAutoExclusive(True)
        self.reservation_btn_gst.setObjectName("reservation_btn_gst")
        self.verticalLayout.addWidget(self.reservation_btn_gst)
        self.booking_btn_gst = QtWidgets.QPushButton(self.widget)
        self.booking_btn_gst.setMinimumSize(QtCore.QSize(12, 39))
        self.booking_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.booking_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(255, 255, 255,0);\n"
"              color: rgb(193, 188, 154);\n"
"            padding: 1px 1px;    \n"
"            border-radius:10px;\n"
"            font: 75 13pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"\n"
"            background-color: rgba(255, 249, 192, 100);\n"
"            color:rgb(65, 63, 52);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font: 75 17pt \"Palatino Linotype\";\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.booking_btn_gst.setCheckable(True)
        self.booking_btn_gst.setAutoExclusive(True)
        self.booking_btn_gst.setObjectName("booking_btn_gst")
        self.verticalLayout.addWidget(self.booking_btn_gst)
        spacerItem1 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout.addItem(spacerItem1)
        self.log_out_btn_gst = QtWidgets.QPushButton(self.widget)
        self.log_out_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.log_out_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(255, 255, 255,0);\n"
"              color: rgb(193, 188, 154);\n"
"            padding: 1px 1px;    \n"
"            border-radius:10px;\n"
"            font: 75 13pt \"Palatino Linotype\";\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"    background-color: rgba(170, 0, 0, 50);\n"
"            color:rgb(255,255,255);\n"
"            \n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 );\n"
"        }\n"
"\n"
"        QPushButton:checked{\n"
"            font: 75 17pt \"Palatino Linotype\";\n"
"             color: rgb(230, 224, 183);\n"
"            text-decoration: underline;\n"
"\n"
"    \n"
"        }")
        self.log_out_btn_gst.setObjectName("log_out_btn_gst")
        self.verticalLayout.addWidget(self.log_out_btn_gst)
        self.gridLayout.addLayout(self.verticalLayout, 1, 0, 1, 2)
        self.gridLayout_2.addWidget(self.widget, 0, 0, 3, 1)
        self.stackedWidget = QtWidgets.QStackedWidget(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy)
        self.stackedWidget.setCursor(QtGui.QCursor(QtCore.Qt.ArrowCursor))
        self.stackedWidget.setStyleSheet("background-color:rgba(0, 0, 0,55)")
        self.stackedWidget.setObjectName("stackedWidget")
        self.home_page_gst = QtWidgets.QWidget()
        self.home_page_gst.setObjectName("home_page_gst")
        self.gridLayout_27 = QtWidgets.QGridLayout(self.home_page_gst)
        self.gridLayout_27.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_27.setHorizontalSpacing(0)
        self.gridLayout_27.setObjectName("gridLayout_27")
        self.scrollArea_3 = QtWidgets.QScrollArea(self.home_page_gst)
        self.scrollArea_3.setMinimumSize(QtCore.QSize(741, 473))
        self.scrollArea_3.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.scrollArea_3.setMouseTracking(True)
        self.scrollArea_3.setStyleSheet("QScrollArea {\n"
"    \n"
"border-image:url(:/bgs/bgnew2.png);\n"
"    color: rgb(231, 199, 112);\n"
"}\n"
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
        self.scrollArea_3.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.scrollArea_3.setLineWidth(1)
        self.scrollArea_3.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.scrollArea_3.setWidgetResizable(True)
        self.scrollArea_3.setAlignment(QtCore.Qt.AlignCenter)
        self.scrollArea_3.setObjectName("scrollArea_3")
        self.scrollAreaWidgetContents_3 = QtWidgets.QWidget()
        self.scrollAreaWidgetContents_3.setGeometry(QtCore.QRect(0, 0, 922, 651))
        self.scrollAreaWidgetContents_3.setObjectName("scrollAreaWidgetContents_3")
        self.gridLayout_25 = QtWidgets.QGridLayout(self.scrollAreaWidgetContents_3)
        self.gridLayout_25.setObjectName("gridLayout_25")
        self.frame_3 = QtWidgets.QFrame(self.scrollAreaWidgetContents_3)
        self.frame_3.setMinimumSize(QtCore.QSize(743, 500))
        self.frame_3.setMaximumSize(QtCore.QSize(743, 500))
        self.frame_3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_3.setObjectName("frame_3")
        self.gridLayout_26 = QtWidgets.QGridLayout(self.frame_3)
        self.gridLayout_26.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_26.setSpacing(0)
        self.gridLayout_26.setObjectName("gridLayout_26")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout()
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        spacerItem2 = QtWidgets.QSpacerItem(40, 36, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_3.addItem(spacerItem2)
        self.horizontalLayout_29 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_29.setObjectName("horizontalLayout_29")
        spacerItem3 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_29.addItem(spacerItem3)
        self.label_4 = QtWidgets.QLabel(self.frame_3)
        self.label_4.setMinimumSize(QtCore.QSize(150, 150))
        self.label_4.setMaximumSize(QtCore.QSize(150, 150))
        self.label_4.setStyleSheet("background-color: rgba(231, 199, 112,50);\n"
"border-radius:75px; \n"
"\n"
"")
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap(":/logo,icon/logo.png"))
        self.label_4.setScaledContents(True)
        self.label_4.setAlignment(QtCore.Qt.AlignCenter)
        self.label_4.setObjectName("label_4")
        self.horizontalLayout_29.addWidget(self.label_4)
        spacerItem4 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_29.addItem(spacerItem4)
        self.verticalLayout_3.addLayout(self.horizontalLayout_29)
        spacerItem5 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_3.addItem(spacerItem5)
        self.label_79 = QtWidgets.QLabel(self.frame_3)
        self.label_79.setMinimumSize(QtCore.QSize(721, 27))
        self.label_79.setMaximumSize(QtCore.QSize(721, 27))
        self.label_79.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,0);\n"
"font: 75 20pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_79.setAlignment(QtCore.Qt.AlignCenter)
        self.label_79.setObjectName("label_79")
        self.verticalLayout_3.addWidget(self.label_79)
        self.label_80 = QtWidgets.QLabel(self.frame_3)
        self.label_80.setMinimumSize(QtCore.QSize(741, 128))
        self.label_80.setMaximumSize(QtCore.QSize(741, 104))
        self.label_80.setStyleSheet("color: rgb(193, 188, 154);\n"
"background-color: rgba(0, 0, 0,150);\n"
"font: 14pt \"Palatino Linotype\";\n"
"")
        self.label_80.setAlignment(QtCore.Qt.AlignCenter)
        self.label_80.setObjectName("label_80")
        self.verticalLayout_3.addWidget(self.label_80)
        spacerItem6 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_3.addItem(spacerItem6)
        self.gridLayout_26.addLayout(self.verticalLayout_3, 0, 0, 1, 1)
        self.gridLayout_25.addWidget(self.frame_3, 0, 0, 1, 1)
        self.scrollArea_3.setWidget(self.scrollAreaWidgetContents_3)
        self.gridLayout_27.addWidget(self.scrollArea_3, 0, 0, 1, 1)
        self.stackedWidget.addWidget(self.home_page_gst)
        self.rooms_page_gst = QtWidgets.QWidget()
        self.rooms_page_gst.setObjectName("rooms_page_gst")
        self.gridLayout_31 = QtWidgets.QGridLayout(self.rooms_page_gst)
        self.gridLayout_31.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_31.setSpacing(0)
        self.gridLayout_31.setObjectName("gridLayout_31")
        self.scrollArea_2 = QtWidgets.QScrollArea(self.rooms_page_gst)
        self.scrollArea_2.setStyleSheet("QScrollArea {\n"
" border-image:url(:/bgs/bgnew2.png);\n"
"\n"
"    color: rgb(231, 199, 112);\n"
"}\n"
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
        self.scrollArea_2.setLineWidth(1)
        self.scrollArea_2.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollArea_2.setAlignment(QtCore.Qt.AlignCenter)
        self.scrollArea_2.setObjectName("scrollArea_2")
        self.scrollAreaWidgetContents_2 = QtWidgets.QWidget()
        self.scrollAreaWidgetContents_2.setGeometry(QtCore.QRect(0, 0, 917, 3818))
        self.scrollAreaWidgetContents_2.setObjectName("scrollAreaWidgetContents_2")
        self.gridLayout_17 = QtWidgets.QGridLayout(self.scrollAreaWidgetContents_2)
        self.gridLayout_17.setObjectName("gridLayout_17")
        self.frame_2 = QtWidgets.QFrame(self.scrollAreaWidgetContents_2)
        self.frame_2.setMinimumSize(QtCore.QSize(743, 3800))
        self.frame_2.setMaximumSize(QtCore.QSize(743, 16777215))
        self.frame_2.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_2.setObjectName("frame_2")
        self.gridLayout_24 = QtWidgets.QGridLayout(self.frame_2)
        self.gridLayout_24.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_24.setSpacing(0)
        self.gridLayout_24.setObjectName("gridLayout_24")
        self.label_39 = QtWidgets.QLabel(self.frame_2)
        self.label_39.setMinimumSize(QtCore.QSize(741, 61))
        self.label_39.setMaximumSize(QtCore.QSize(741, 45))
        self.label_39.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 12pt \"Nirmala UI Semilight\";\n"
"")
        self.label_39.setAlignment(QtCore.Qt.AlignCenter)
        self.label_39.setObjectName("label_39")
        self.gridLayout_24.addWidget(self.label_39, 24, 0, 1, 1)
        spacerItem7 = QtWidgets.QSpacerItem(40, 48, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_24.addItem(spacerItem7, 0, 0, 1, 1)
        self.label_27 = QtWidgets.QLabel(self.frame_2)
        self.label_27.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_27.setObjectName("label_27")
        self.gridLayout_24.addWidget(self.label_27, 5, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_65 = QtWidgets.QLabel(self.frame_2)
        self.label_65.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_65.setObjectName("label_65")
        self.gridLayout_24.addWidget(self.label_65, 13, 0, 1, 1, QtCore.Qt.AlignHCenter)
        spacerItem8 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_24.addItem(spacerItem8, 16, 0, 1, 1)
        self.label_22 = QtWidgets.QLabel(self.frame_2)
        self.label_22.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_22.setObjectName("label_22")
        self.gridLayout_24.addWidget(self.label_22, 3, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.horizontalLayout_19 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_19.setObjectName("horizontalLayout_19")
        spacerItem9 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_19.addItem(spacerItem9)
        self.label_37 = QtWidgets.QLabel(self.frame_2)
        self.label_37.setMinimumSize(QtCore.QSize(541, 291))
        self.label_37.setMaximumSize(QtCore.QSize(541, 291))
        self.label_37.setText("")
        self.label_37.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite2.jpg"))
        self.label_37.setScaledContents(True)
        self.label_37.setObjectName("label_37")
        self.horizontalLayout_19.addWidget(self.label_37)
        spacerItem10 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_19.addItem(spacerItem10)
        self.gridLayout_24.addLayout(self.horizontalLayout_19, 20, 0, 1, 1)
        self.label_35 = QtWidgets.QLabel(self.frame_2)
        self.label_35.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_35.setObjectName("label_35")
        self.gridLayout_24.addWidget(self.label_35, 11, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_29 = QtWidgets.QLabel(self.frame_2)
        self.label_29.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_29.setObjectName("label_29")
        self.gridLayout_24.addWidget(self.label_29, 7, 0, 1, 1, QtCore.Qt.AlignHCenter)
        spacerItem11 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_24.addItem(spacerItem11, 25, 0, 1, 1)
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        spacerItem12 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_8.addItem(spacerItem12)
        self.label_28 = QtWidgets.QLabel(self.frame_2)
        self.label_28.setMinimumSize(QtCore.QSize(541, 291))
        self.label_28.setMaximumSize(QtCore.QSize(541, 291))
        self.label_28.setText("")
        self.label_28.setPixmap(QtGui.QPixmap(":/Economy Room/economy3.jpg"))
        self.label_28.setScaledContents(True)
        self.label_28.setObjectName("label_28")
        self.horizontalLayout_8.addWidget(self.label_28)
        spacerItem13 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_8.addItem(spacerItem13)
        self.gridLayout_24.addLayout(self.horizontalLayout_8, 6, 0, 1, 1)
        self.label_64 = QtWidgets.QLabel(self.frame_2)
        self.label_64.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,50);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_64.setText("")
        self.label_64.setAlignment(QtCore.Qt.AlignCenter)
        self.label_64.setObjectName("label_64")
        self.gridLayout_24.addWidget(self.label_64, 26, 0, 1, 1)
        self.label_68 = QtWidgets.QLabel(self.frame_2)
        self.label_68.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_68.setObjectName("label_68")
        self.gridLayout_24.addWidget(self.label_68, 21, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_67 = QtWidgets.QLabel(self.frame_2)
        self.label_67.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_67.setObjectName("label_67")
        self.gridLayout_24.addWidget(self.label_67, 19, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_66 = QtWidgets.QLabel(self.frame_2)
        self.label_66.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_66.setObjectName("label_66")
        self.gridLayout_24.addWidget(self.label_66, 15, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.horizontalLayout_17 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_17.setObjectName("horizontalLayout_17")
        spacerItem14 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_17.addItem(spacerItem14)
        self.label_33 = QtWidgets.QLabel(self.frame_2)
        self.label_33.setMinimumSize(QtCore.QSize(541, 291))
        self.label_33.setMaximumSize(QtCore.QSize(541, 291))
        self.label_33.setText("")
        self.label_33.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe3.jpg"))
        self.label_33.setScaledContents(True)
        self.label_33.setObjectName("label_33")
        self.horizontalLayout_17.addWidget(self.label_33)
        spacerItem15 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_17.addItem(spacerItem15)
        self.gridLayout_24.addLayout(self.horizontalLayout_17, 14, 0, 1, 1)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        spacerItem16 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_3.addItem(spacerItem16)
        self.label_26 = QtWidgets.QLabel(self.frame_2)
        self.label_26.setMinimumSize(QtCore.QSize(541, 291))
        self.label_26.setMaximumSize(QtCore.QSize(541, 291))
        self.label_26.setText("")
        self.label_26.setPixmap(QtGui.QPixmap(":/Economy Room/economy2.jpg"))
        self.label_26.setScaledContents(True)
        self.label_26.setObjectName("label_26")
        self.horizontalLayout_3.addWidget(self.label_26)
        spacerItem17 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_3.addItem(spacerItem17)
        self.gridLayout_24.addLayout(self.horizontalLayout_3, 4, 0, 1, 1)
        spacerItem18 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_24.addItem(spacerItem18, 8, 0, 1, 1)
        self.horizontalLayout_18 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_18.setObjectName("horizontalLayout_18")
        spacerItem19 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_18.addItem(spacerItem19)
        self.label_36 = QtWidgets.QLabel(self.frame_2)
        self.label_36.setMinimumSize(QtCore.QSize(541, 291))
        self.label_36.setMaximumSize(QtCore.QSize(541, 291))
        self.label_36.setText("")
        self.label_36.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite1.jpg"))
        self.label_36.setScaledContents(True)
        self.label_36.setObjectName("label_36")
        self.horizontalLayout_18.addWidget(self.label_36)
        spacerItem20 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_18.addItem(spacerItem20)
        self.gridLayout_24.addLayout(self.horizontalLayout_18, 18, 0, 1, 1)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        spacerItem21 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_2.addItem(spacerItem21)
        self.label_16 = QtWidgets.QLabel(self.frame_2)
        self.label_16.setMinimumSize(QtCore.QSize(541, 291))
        self.label_16.setMaximumSize(QtCore.QSize(541, 291))
        self.label_16.setText("")
        self.label_16.setPixmap(QtGui.QPixmap(":/Economy Room/economy1.jpg"))
        self.label_16.setScaledContents(True)
        self.label_16.setObjectName("label_16")
        self.horizontalLayout_2.addWidget(self.label_16)
        spacerItem22 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_2.addItem(spacerItem22)
        self.gridLayout_24.addLayout(self.horizontalLayout_2, 2, 0, 1, 1)
        self.label_30 = QtWidgets.QLabel(self.frame_2)
        self.label_30.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 20pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_30.setAlignment(QtCore.Qt.AlignCenter)
        self.label_30.setObjectName("label_30")
        self.gridLayout_24.addWidget(self.label_30, 9, 0, 1, 1)
        self.horizontalLayout_9 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_9.setObjectName("horizontalLayout_9")
        spacerItem23 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_9.addItem(spacerItem23)
        self.label_31 = QtWidgets.QLabel(self.frame_2)
        self.label_31.setMinimumSize(QtCore.QSize(541, 291))
        self.label_31.setMaximumSize(QtCore.QSize(541, 291))
        self.label_31.setText("")
        self.label_31.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe 1.png"))
        self.label_31.setScaledContents(True)
        self.label_31.setObjectName("label_31")
        self.horizontalLayout_9.addWidget(self.label_31)
        spacerItem24 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_9.addItem(spacerItem24)
        self.gridLayout_24.addLayout(self.horizontalLayout_9, 10, 0, 1, 1)
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        spacerItem25 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem25)
        self.label_3 = QtWidgets.QLabel(self.frame_2)
        self.label_3.setMinimumSize(QtCore.QSize(200, 200))
        self.label_3.setMaximumSize(QtCore.QSize(200, 200))
        self.label_3.setStyleSheet("background-color: rgba(231, 199, 112,50);\n"
"border-radius:100px; \n"
"\n"
"")
        self.label_3.setText("")
        self.label_3.setPixmap(QtGui.QPixmap(":/logo,icon/logo.png"))
        self.label_3.setScaledContents(True)
        self.label_3.setAlignment(QtCore.Qt.AlignCenter)
        self.label_3.setObjectName("label_3")
        self.horizontalLayout.addWidget(self.label_3)
        spacerItem26 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem26)
        self.verticalLayout_2.addLayout(self.horizontalLayout)
        spacerItem27 = QtWidgets.QSpacerItem(40, 55, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_2.addItem(spacerItem27)
        self.label_21 = QtWidgets.QLabel(self.frame_2)
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(17)
        font.setBold(False)
        font.setItalic(False)
        font.setUnderline(False)
        font.setWeight(9)
        self.label_21.setFont(font)
        self.label_21.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_21.setAlignment(QtCore.Qt.AlignCenter)
        self.label_21.setObjectName("label_21")
        self.verticalLayout_2.addWidget(self.label_21)
        self.label_23 = QtWidgets.QLabel(self.frame_2)
        self.label_23.setMinimumSize(QtCore.QSize(741, 43))
        self.label_23.setMaximumSize(QtCore.QSize(741, 41))
        self.label_23.setStyleSheet("         color: rgb(193, 188, 154);\n"
"background-color: rgba(0, 0, 0,100);\n"
"font: 12pt \"Nirmala UI Semilight\";\n"
"")
        self.label_23.setAlignment(QtCore.Qt.AlignCenter)
        self.label_23.setObjectName("label_23")
        self.verticalLayout_2.addWidget(self.label_23)
        self.label_2 = QtWidgets.QLabel(self.frame_2)
        self.label_2.setMinimumSize(QtCore.QSize(0, 0))
        self.label_2.setMaximumSize(QtCore.QSize(16777215, 38))
        self.label_2.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0, 0, 0,100);\n"
"font: 75 12pt  \"Nirmala UI Semilight\";\n"
"border-radius:10px;\n"
"")
        self.label_2.setAlignment(QtCore.Qt.AlignHCenter|QtCore.Qt.AlignTop)
        self.label_2.setObjectName("label_2")
        self.verticalLayout_2.addWidget(self.label_2, 0, QtCore.Qt.AlignHCenter|QtCore.Qt.AlignBottom)
        self.label_24 = QtWidgets.QLabel(self.frame_2)
        self.label_24.setMinimumSize(QtCore.QSize(741, 61))
        self.label_24.setMaximumSize(QtCore.QSize(741, 45))
        self.label_24.setStyleSheet("background-color: rgba(0, 0, 0,100);\n"
"color: rgb(193, 188, 154);\n"
"font: 12pt \"Nirmala UI Semilight\";\n"
"")
        self.label_24.setAlignment(QtCore.Qt.AlignCenter)
        self.label_24.setObjectName("label_24")
        self.verticalLayout_2.addWidget(self.label_24, 0, QtCore.Qt.AlignTop)
        spacerItem28 = QtWidgets.QSpacerItem(40, 34, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_2.addItem(spacerItem28)
        self.label_25 = QtWidgets.QLabel(self.frame_2)
        self.label_25.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 20pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_25.setAlignment(QtCore.Qt.AlignCenter)
        self.label_25.setObjectName("label_25")
        self.verticalLayout_2.addWidget(self.label_25)
        spacerItem29 = QtWidgets.QSpacerItem(602, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_2.addItem(spacerItem29)
        self.gridLayout_24.addLayout(self.verticalLayout_2, 1, 0, 1, 1)
        self.horizontalLayout_16 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_16.setObjectName("horizontalLayout_16")
        spacerItem30 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_16.addItem(spacerItem30)
        self.label_32 = QtWidgets.QLabel(self.frame_2)
        self.label_32.setMinimumSize(QtCore.QSize(541, 291))
        self.label_32.setMaximumSize(QtCore.QSize(541, 291))
        self.label_32.setText("")
        self.label_32.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe2.jpg"))
        self.label_32.setScaledContents(True)
        self.label_32.setObjectName("label_32")
        self.horizontalLayout_16.addWidget(self.label_32)
        spacerItem31 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_16.addItem(spacerItem31)
        self.gridLayout_24.addLayout(self.horizontalLayout_16, 12, 0, 1, 1)
        self.label_69 = QtWidgets.QLabel(self.frame_2)
        self.label_69.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 17pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_69.setObjectName("label_69")
        self.gridLayout_24.addWidget(self.label_69, 23, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_34 = QtWidgets.QLabel(self.frame_2)
        self.label_34.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 20pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_34.setAlignment(QtCore.Qt.AlignCenter)
        self.label_34.setObjectName("label_34")
        self.gridLayout_24.addWidget(self.label_34, 17, 0, 1, 1)
        self.horizontalLayout_20 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_20.setObjectName("horizontalLayout_20")
        spacerItem32 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_20.addItem(spacerItem32)
        self.label_38 = QtWidgets.QLabel(self.frame_2)
        self.label_38.setMinimumSize(QtCore.QSize(541, 291))
        self.label_38.setMaximumSize(QtCore.QSize(541, 291))
        self.label_38.setText("")
        self.label_38.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite3.jpg"))
        self.label_38.setScaledContents(True)
        self.label_38.setObjectName("label_38")
        self.horizontalLayout_20.addWidget(self.label_38)
        spacerItem33 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_20.addItem(spacerItem33)
        self.gridLayout_24.addLayout(self.horizontalLayout_20, 22, 0, 1, 1)
        self.gridLayout_17.addWidget(self.frame_2, 0, 0, 1, 1)
        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)
        self.gridLayout_31.addWidget(self.scrollArea_2, 0, 0, 1, 1)
        self.stackedWidget.addWidget(self.rooms_page_gst)
        self.booking_page_gst = QtWidgets.QWidget()
        self.booking_page_gst.setObjectName("booking_page_gst")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.booking_page_gst)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.widget_6 = QtWidgets.QWidget(self.booking_page_gst)
        self.widget_6.setObjectName("widget_6")
        self.verticalLayout_18 = QtWidgets.QVBoxLayout(self.widget_6)
        self.verticalLayout_18.setObjectName("verticalLayout_18")
        self.label_70 = QtWidgets.QLabel(self.widget_6)
        self.label_70.setMinimumSize(QtCore.QSize(300, 29))
        self.label_70.setMaximumSize(QtCore.QSize(300, 0))
        self.label_70.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 50);\n"
"font: 75 20pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_70.setAlignment(QtCore.Qt.AlignCenter)
        self.label_70.setObjectName("label_70")
        self.verticalLayout_18.addWidget(self.label_70, 0, QtCore.Qt.AlignHCenter)
        spacerItem34 = QtWidgets.QSpacerItem(328, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_18.addItem(spacerItem34)
        self.scrollArea_4 = QtWidgets.QScrollArea(self.widget_6)
        self.scrollArea_4.setMinimumSize(QtCore.QSize(0, 448))
        self.scrollArea_4.setStyleSheet("QScrollArea {\n"
"    border-image: url(:/bgs/bg2.png);\n"
"    color: rgb(231, 199, 112);\n"
"}\n"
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
        self.scrollArea_4.setLineWidth(1)
        self.scrollArea_4.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.scrollArea_4.setWidgetResizable(True)
        self.scrollArea_4.setAlignment(QtCore.Qt.AlignCenter)
        self.scrollArea_4.setObjectName("scrollArea_4")
        self.scrollAreaWidgetContents_4 = QtWidgets.QWidget()
        self.scrollAreaWidgetContents_4.setGeometry(QtCore.QRect(0, -1800, 668, 2263))
        self.scrollAreaWidgetContents_4.setObjectName("scrollAreaWidgetContents_4")
        self.gridLayout_9 = QtWidgets.QGridLayout(self.scrollAreaWidgetContents_4)
        self.gridLayout_9.setObjectName("gridLayout_9")
        spacerItem35 = QtWidgets.QSpacerItem(40, 25, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_9.addItem(spacerItem35, 3, 1, 1, 1)
        self.widget_7 = QtWidgets.QWidget(self.scrollAreaWidgetContents_4)
        self.widget_7.setMinimumSize(QtCore.QSize(0, 2214))
        self.widget_7.setMaximumSize(QtCore.QSize(16777215, 2214))
        self.widget_7.setObjectName("widget_7")
        self.gridLayout_14 = QtWidgets.QGridLayout(self.widget_7)
        self.gridLayout_14.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_14.setSpacing(0)
        self.gridLayout_14.setObjectName("gridLayout_14")
        self.widget_8 = QtWidgets.QWidget(self.widget_7)
        self.widget_8.setObjectName("widget_8")
        self.gridLayout_10 = QtWidgets.QGridLayout(self.widget_8)
        self.gridLayout_10.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_10.setSpacing(0)
        self.gridLayout_10.setObjectName("gridLayout_10")
        self.widget_9 = QtWidgets.QWidget(self.widget_8)
        self.widget_9.setObjectName("widget_9")
        self.gridLayout_11 = QtWidgets.QGridLayout(self.widget_9)
        self.gridLayout_11.setObjectName("gridLayout_11")
        spacerItem36 = QtWidgets.QSpacerItem(532, 37, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem36, 4, 0, 1, 1)
        spacerItem37 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem37, 12, 0, 1, 2)
        self.horizontalLayout_24 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_24.setObjectName("horizontalLayout_24")
        self.horizontalLayout_21 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_21.setObjectName("horizontalLayout_21")
        self.deluxe2_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.deluxe2_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.deluxe2_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.deluxe2_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.deluxe2_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.deluxe2_rbtn_gst.setText("")
        self.deluxe2_rbtn_gst.setObjectName("deluxe2_rbtn_gst")
        self.horizontalLayout_21.addWidget(self.deluxe2_rbtn_gst)
        spacerItem38 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_21.addItem(spacerItem38)
        self.verticalLayout_8 = QtWidgets.QVBoxLayout()
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.label_136 = QtWidgets.QLabel(self.widget_9)
        self.label_136.setMinimumSize(QtCore.QSize(150, 150))
        self.label_136.setMaximumSize(QtCore.QSize(150, 150))
        self.label_136.setStyleSheet("")
        self.label_136.setText("")
        self.label_136.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe2_2.jpg"))
        self.label_136.setScaledContents(True)
        self.label_136.setObjectName("label_136")
        self.verticalLayout_8.addWidget(self.label_136)
        self.label_137 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_137.sizePolicy().hasHeightForWidth())
        self.label_137.setSizePolicy(sizePolicy)
        self.label_137.setMinimumSize(QtCore.QSize(150, 47))
        self.label_137.setMaximumSize(QtCore.QSize(150, 18))
        self.label_137.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_137.setAlignment(QtCore.Qt.AlignCenter)
        self.label_137.setObjectName("label_137")
        self.verticalLayout_8.addWidget(self.label_137)
        self.horizontalLayout_21.addLayout(self.verticalLayout_8)
        self.horizontalLayout_24.addLayout(self.horizontalLayout_21)
        self.verticalLayout_34 = QtWidgets.QVBoxLayout()
        self.verticalLayout_34.setSpacing(0)
        self.verticalLayout_34.setObjectName("verticalLayout_34")
        self.label_138 = QtWidgets.QLabel(self.widget_9)
        self.label_138.setMinimumSize(QtCore.QSize(315, 19))
        self.label_138.setMaximumSize(QtCore.QSize(289, 19))
        self.label_138.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_138.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_138.setObjectName("label_138")
        self.verticalLayout_34.addWidget(self.label_138)
        self.label_139 = QtWidgets.QLabel(self.widget_9)
        self.label_139.setMinimumSize(QtCore.QSize(308, 19))
        self.label_139.setMaximumSize(QtCore.QSize(289, 19))
        self.label_139.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_139.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_139.setObjectName("label_139")
        self.verticalLayout_34.addWidget(self.label_139)
        self.label_140 = QtWidgets.QLabel(self.widget_9)
        self.label_140.setMinimumSize(QtCore.QSize(289, 19))
        self.label_140.setMaximumSize(QtCore.QSize(289, 19))
        self.label_140.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_140.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_140.setObjectName("label_140")
        self.verticalLayout_34.addWidget(self.label_140)
        self.label_141 = QtWidgets.QLabel(self.widget_9)
        self.label_141.setMinimumSize(QtCore.QSize(289, 19))
        self.label_141.setMaximumSize(QtCore.QSize(289, 19))
        self.label_141.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_141.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_141.setObjectName("label_141")
        self.verticalLayout_34.addWidget(self.label_141)
        self.label_142 = QtWidgets.QLabel(self.widget_9)
        self.label_142.setMinimumSize(QtCore.QSize(289, 19))
        self.label_142.setMaximumSize(QtCore.QSize(289, 19))
        self.label_142.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_142.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_142.setObjectName("label_142")
        self.verticalLayout_34.addWidget(self.label_142)
        self.label_143 = QtWidgets.QLabel(self.widget_9)
        self.label_143.setMinimumSize(QtCore.QSize(289, 60))
        self.label_143.setMaximumSize(QtCore.QSize(289, 60))
        self.label_143.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_143.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_143.setObjectName("label_143")
        self.verticalLayout_34.addWidget(self.label_143)
        self.label_74 = QtWidgets.QLabel(self.widget_9)
        self.label_74.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_74.setObjectName("label_74")
        self.verticalLayout_34.addWidget(self.label_74, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_24.addLayout(self.verticalLayout_34)
        self.gridLayout_11.addLayout(self.horizontalLayout_24, 13, 0, 1, 2)
        spacerItem39 = QtWidgets.QSpacerItem(378, 37, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem39, 6, 0, 1, 2)
        self.horizontalLayout_25 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_25.setObjectName("horizontalLayout_25")
        self.horizontalLayout_22 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_22.setObjectName("horizontalLayout_22")
        self.deluxe3_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.deluxe3_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.deluxe3_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.deluxe3_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.deluxe3_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.deluxe3_rbtn_gst.setText("")
        self.deluxe3_rbtn_gst.setObjectName("deluxe3_rbtn_gst")
        self.horizontalLayout_22.addWidget(self.deluxe3_rbtn_gst)
        spacerItem40 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_22.addItem(spacerItem40)
        self.verticalLayout_9 = QtWidgets.QVBoxLayout()
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.label_144 = QtWidgets.QLabel(self.widget_9)
        self.label_144.setMinimumSize(QtCore.QSize(150, 150))
        self.label_144.setMaximumSize(QtCore.QSize(150, 150))
        self.label_144.setStyleSheet("")
        self.label_144.setText("")
        self.label_144.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe3_3.jpg"))
        self.label_144.setScaledContents(True)
        self.label_144.setObjectName("label_144")
        self.verticalLayout_9.addWidget(self.label_144)
        self.label_145 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_145.sizePolicy().hasHeightForWidth())
        self.label_145.setSizePolicy(sizePolicy)
        self.label_145.setMinimumSize(QtCore.QSize(150, 46))
        self.label_145.setMaximumSize(QtCore.QSize(150, 18))
        self.label_145.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_145.setAlignment(QtCore.Qt.AlignCenter)
        self.label_145.setObjectName("label_145")
        self.verticalLayout_9.addWidget(self.label_145)
        self.horizontalLayout_22.addLayout(self.verticalLayout_9)
        self.horizontalLayout_25.addLayout(self.horizontalLayout_22)
        self.verticalLayout_35 = QtWidgets.QVBoxLayout()
        self.verticalLayout_35.setSpacing(0)
        self.verticalLayout_35.setObjectName("verticalLayout_35")
        self.label_146 = QtWidgets.QLabel(self.widget_9)
        self.label_146.setMinimumSize(QtCore.QSize(315, 19))
        self.label_146.setMaximumSize(QtCore.QSize(289, 19))
        self.label_146.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_146.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_146.setObjectName("label_146")
        self.verticalLayout_35.addWidget(self.label_146)
        self.label_147 = QtWidgets.QLabel(self.widget_9)
        self.label_147.setMinimumSize(QtCore.QSize(308, 19))
        self.label_147.setMaximumSize(QtCore.QSize(289, 19))
        self.label_147.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_147.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_147.setObjectName("label_147")
        self.verticalLayout_35.addWidget(self.label_147)
        self.label_148 = QtWidgets.QLabel(self.widget_9)
        self.label_148.setMinimumSize(QtCore.QSize(289, 19))
        self.label_148.setMaximumSize(QtCore.QSize(289, 19))
        self.label_148.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_148.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_148.setObjectName("label_148")
        self.verticalLayout_35.addWidget(self.label_148)
        self.label_149 = QtWidgets.QLabel(self.widget_9)
        self.label_149.setMinimumSize(QtCore.QSize(289, 19))
        self.label_149.setMaximumSize(QtCore.QSize(289, 19))
        self.label_149.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_149.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_149.setObjectName("label_149")
        self.verticalLayout_35.addWidget(self.label_149)
        self.label_150 = QtWidgets.QLabel(self.widget_9)
        self.label_150.setMinimumSize(QtCore.QSize(289, 19))
        self.label_150.setMaximumSize(QtCore.QSize(289, 19))
        self.label_150.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_150.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_150.setObjectName("label_150")
        self.verticalLayout_35.addWidget(self.label_150)
        self.label_151 = QtWidgets.QLabel(self.widget_9)
        self.label_151.setMinimumSize(QtCore.QSize(289, 60))
        self.label_151.setMaximumSize(QtCore.QSize(289, 60))
        self.label_151.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_151.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_151.setObjectName("label_151")
        self.verticalLayout_35.addWidget(self.label_151)
        self.label_75 = QtWidgets.QLabel(self.widget_9)
        self.label_75.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_75.setObjectName("label_75")
        self.verticalLayout_35.addWidget(self.label_75, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_25.addLayout(self.verticalLayout_35)
        self.gridLayout_11.addLayout(self.horizontalLayout_25, 15, 0, 1, 2)
        self.label_71 = QtWidgets.QLabel(self.widget_9)
        self.label_71.setMinimumSize(QtCore.QSize(0, 50))
        self.label_71.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 18pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_71.setAlignment(QtCore.Qt.AlignCenter)
        self.label_71.setObjectName("label_71")
        self.gridLayout_11.addWidget(self.label_71, 9, 0, 1, 2)
        self.horizontalLayout_7 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.horizontalLayout_23 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_23.setObjectName("horizontalLayout_23")
        self.economy1_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.economy1_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.economy1_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.economy1_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.economy1_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.economy1_rbtn_gst.setText("")
        self.economy1_rbtn_gst.setObjectName("economy1_rbtn_gst")
        self.horizontalLayout_23.addWidget(self.economy1_rbtn_gst)
        spacerItem41 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_23.addItem(spacerItem41)
        self.verticalLayout_4 = QtWidgets.QVBoxLayout()
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.label_72 = QtWidgets.QLabel(self.widget_9)
        self.label_72.setMinimumSize(QtCore.QSize(150, 150))
        self.label_72.setMaximumSize(QtCore.QSize(150, 150))
        self.label_72.setStyleSheet("")
        self.label_72.setText("")
        self.label_72.setPixmap(QtGui.QPixmap(":/Economy Room/economy1_1.jpg"))
        self.label_72.setScaledContents(True)
        self.label_72.setObjectName("label_72")
        self.verticalLayout_4.addWidget(self.label_72)
        self.label_73 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_73.sizePolicy().hasHeightForWidth())
        self.label_73.setSizePolicy(sizePolicy)
        self.label_73.setMinimumSize(QtCore.QSize(150, 37))
        self.label_73.setMaximumSize(QtCore.QSize(150, 18))
        self.label_73.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_73.setAlignment(QtCore.Qt.AlignCenter)
        self.label_73.setObjectName("label_73")
        self.verticalLayout_4.addWidget(self.label_73)
        self.horizontalLayout_23.addLayout(self.verticalLayout_4)
        self.horizontalLayout_7.addLayout(self.horizontalLayout_23)
        self.verticalLayout_16 = QtWidgets.QVBoxLayout()
        self.verticalLayout_16.setContentsMargins(12, -1, -1, -1)
        self.verticalLayout_16.setSpacing(0)
        self.verticalLayout_16.setObjectName("verticalLayout_16")
        self.label_76 = QtWidgets.QLabel(self.widget_9)
        self.label_76.setMinimumSize(QtCore.QSize(289, 19))
        self.label_76.setMaximumSize(QtCore.QSize(289, 19))
        self.label_76.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_76.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_76.setObjectName("label_76")
        self.verticalLayout_16.addWidget(self.label_76, 0, QtCore.Qt.AlignBottom)
        self.label_77 = QtWidgets.QLabel(self.widget_9)
        self.label_77.setMinimumSize(QtCore.QSize(315, 19))
        self.label_77.setMaximumSize(QtCore.QSize(289, 19))
        self.label_77.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_77.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_77.setObjectName("label_77")
        self.verticalLayout_16.addWidget(self.label_77)
        self.label_78 = QtWidgets.QLabel(self.widget_9)
        self.label_78.setMinimumSize(QtCore.QSize(289, 19))
        self.label_78.setMaximumSize(QtCore.QSize(289, 19))
        self.label_78.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_78.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_78.setObjectName("label_78")
        self.verticalLayout_16.addWidget(self.label_78)
        self.label_81 = QtWidgets.QLabel(self.widget_9)
        self.label_81.setMinimumSize(QtCore.QSize(289, 19))
        self.label_81.setMaximumSize(QtCore.QSize(289, 19))
        self.label_81.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_81.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_81.setObjectName("label_81")
        self.verticalLayout_16.addWidget(self.label_81)
        self.label_82 = QtWidgets.QLabel(self.widget_9)
        self.label_82.setMinimumSize(QtCore.QSize(289, 19))
        self.label_82.setMaximumSize(QtCore.QSize(289, 19))
        self.label_82.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_82.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_82.setObjectName("label_82")
        self.verticalLayout_16.addWidget(self.label_82)
        self.label_83 = QtWidgets.QLabel(self.widget_9)
        self.label_83.setMinimumSize(QtCore.QSize(289, 75))
        self.label_83.setMaximumSize(QtCore.QSize(289, 60))
        self.label_83.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_83.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_83.setObjectName("label_83")
        self.verticalLayout_16.addWidget(self.label_83)
        self.label_84 = QtWidgets.QLabel(self.widget_9)
        self.label_84.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_84.setObjectName("label_84")
        self.verticalLayout_16.addWidget(self.label_84, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_7.addLayout(self.verticalLayout_16)
        self.gridLayout_11.addLayout(self.horizontalLayout_7, 2, 0, 2, 2)
        self.horizontalLayout_26 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_26.setObjectName("horizontalLayout_26")
        self.horizontalLayout_27 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_27.setObjectName("horizontalLayout_27")
        self.economy2_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.economy2_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.economy2_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.economy2_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.economy2_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.economy2_rbtn_gst.setText("")
        self.economy2_rbtn_gst.setObjectName("economy2_rbtn_gst")
        self.horizontalLayout_27.addWidget(self.economy2_rbtn_gst)
        spacerItem42 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_27.addItem(spacerItem42)
        self.verticalLayout_5 = QtWidgets.QVBoxLayout()
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.label_85 = QtWidgets.QLabel(self.widget_9)
        self.label_85.setMinimumSize(QtCore.QSize(150, 150))
        self.label_85.setMaximumSize(QtCore.QSize(150, 150))
        self.label_85.setStyleSheet("")
        self.label_85.setText("")
        self.label_85.setPixmap(QtGui.QPixmap(":/Economy Room/economy2_2.jpg"))
        self.label_85.setScaledContents(True)
        self.label_85.setObjectName("label_85")
        self.verticalLayout_5.addWidget(self.label_85)
        self.label_86 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_86.sizePolicy().hasHeightForWidth())
        self.label_86.setSizePolicy(sizePolicy)
        self.label_86.setMinimumSize(QtCore.QSize(150, 42))
        self.label_86.setMaximumSize(QtCore.QSize(150, 18))
        self.label_86.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_86.setAlignment(QtCore.Qt.AlignCenter)
        self.label_86.setObjectName("label_86")
        self.verticalLayout_5.addWidget(self.label_86)
        self.horizontalLayout_27.addLayout(self.verticalLayout_5)
        self.horizontalLayout_26.addLayout(self.horizontalLayout_27)
        self.verticalLayout_17 = QtWidgets.QVBoxLayout()
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName("verticalLayout_17")
        self.label_87 = QtWidgets.QLabel(self.widget_9)
        self.label_87.setMinimumSize(QtCore.QSize(315, 19))
        self.label_87.setMaximumSize(QtCore.QSize(289, 19))
        self.label_87.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";")
        self.label_87.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_87.setObjectName("label_87")
        self.verticalLayout_17.addWidget(self.label_87)
        self.label_152 = QtWidgets.QLabel(self.widget_9)
        self.label_152.setMinimumSize(QtCore.QSize(311, 19))
        self.label_152.setMaximumSize(QtCore.QSize(289, 19))
        self.label_152.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_152.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_152.setObjectName("label_152")
        self.verticalLayout_17.addWidget(self.label_152)
        self.label_153 = QtWidgets.QLabel(self.widget_9)
        self.label_153.setMinimumSize(QtCore.QSize(289, 19))
        self.label_153.setMaximumSize(QtCore.QSize(289, 19))
        self.label_153.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";")
        self.label_153.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_153.setObjectName("label_153")
        self.verticalLayout_17.addWidget(self.label_153)
        self.label_154 = QtWidgets.QLabel(self.widget_9)
        self.label_154.setMinimumSize(QtCore.QSize(289, 19))
        self.label_154.setMaximumSize(QtCore.QSize(289, 19))
        self.label_154.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_154.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_154.setObjectName("label_154")
        self.verticalLayout_17.addWidget(self.label_154)
        self.label_155 = QtWidgets.QLabel(self.widget_9)
        self.label_155.setMinimumSize(QtCore.QSize(289, 19))
        self.label_155.setMaximumSize(QtCore.QSize(289, 19))
        self.label_155.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";")
        self.label_155.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_155.setObjectName("label_155")
        self.verticalLayout_17.addWidget(self.label_155)
        self.label_156 = QtWidgets.QLabel(self.widget_9)
        self.label_156.setMinimumSize(QtCore.QSize(289, 60))
        self.label_156.setMaximumSize(QtCore.QSize(289, 71))
        self.label_156.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_156.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_156.setObjectName("label_156")
        self.verticalLayout_17.addWidget(self.label_156)
        self.label_157 = QtWidgets.QLabel(self.widget_9)
        self.label_157.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_157.setObjectName("label_157")
        self.verticalLayout_17.addWidget(self.label_157, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_26.addLayout(self.verticalLayout_17)
        self.gridLayout_11.addLayout(self.horizontalLayout_26, 5, 0, 1, 2)
        spacerItem43 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem43, 18, 0, 1, 2)
        spacerItem44 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem44, 8, 0, 1, 2)
        self.label_158 = QtWidgets.QLabel(self.widget_9)
        self.label_158.setMinimumSize(QtCore.QSize(0, 50))
        self.label_158.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 18pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_158.setAlignment(QtCore.Qt.AlignCenter)
        self.label_158.setObjectName("label_158")
        self.gridLayout_11.addWidget(self.label_158, 0, 0, 1, 2)
        self.horizontalLayout_28 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_28.setObjectName("horizontalLayout_28")
        self.horizontalLayout_30 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_30.setObjectName("horizontalLayout_30")
        self.suite3_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.suite3_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.suite3_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.suite3_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.suite3_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.suite3_rbtn_gst.setText("")
        self.suite3_rbtn_gst.setObjectName("suite3_rbtn_gst")
        self.horizontalLayout_30.addWidget(self.suite3_rbtn_gst)
        spacerItem45 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_30.addItem(spacerItem45)
        self.verticalLayout_19 = QtWidgets.QVBoxLayout()
        self.verticalLayout_19.setObjectName("verticalLayout_19")
        self.label_159 = QtWidgets.QLabel(self.widget_9)
        self.label_159.setMinimumSize(QtCore.QSize(150, 150))
        self.label_159.setMaximumSize(QtCore.QSize(150, 150))
        self.label_159.setStyleSheet("")
        self.label_159.setText("")
        self.label_159.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite3_3.jpg"))
        self.label_159.setScaledContents(True)
        self.label_159.setObjectName("label_159")
        self.verticalLayout_19.addWidget(self.label_159)
        self.label_160 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_160.sizePolicy().hasHeightForWidth())
        self.label_160.setSizePolicy(sizePolicy)
        self.label_160.setMinimumSize(QtCore.QSize(150, 47))
        self.label_160.setMaximumSize(QtCore.QSize(150, 18))
        self.label_160.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_160.setAlignment(QtCore.Qt.AlignCenter)
        self.label_160.setObjectName("label_160")
        self.verticalLayout_19.addWidget(self.label_160)
        self.horizontalLayout_30.addLayout(self.verticalLayout_19)
        self.horizontalLayout_28.addLayout(self.horizontalLayout_30)
        self.verticalLayout_36 = QtWidgets.QVBoxLayout()
        self.verticalLayout_36.setSpacing(0)
        self.verticalLayout_36.setObjectName("verticalLayout_36")
        self.label_161 = QtWidgets.QLabel(self.widget_9)
        self.label_161.setMinimumSize(QtCore.QSize(315, 19))
        self.label_161.setMaximumSize(QtCore.QSize(289, 19))
        self.label_161.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_161.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_161.setObjectName("label_161")
        self.verticalLayout_36.addWidget(self.label_161)
        self.label_162 = QtWidgets.QLabel(self.widget_9)
        self.label_162.setMinimumSize(QtCore.QSize(308, 19))
        self.label_162.setMaximumSize(QtCore.QSize(289, 19))
        self.label_162.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 9pt \"Nirmala UI Semilight\";\n"
"")
        self.label_162.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_162.setObjectName("label_162")
        self.verticalLayout_36.addWidget(self.label_162)
        self.label_163 = QtWidgets.QLabel(self.widget_9)
        self.label_163.setMinimumSize(QtCore.QSize(289, 19))
        self.label_163.setMaximumSize(QtCore.QSize(289, 19))
        self.label_163.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_163.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_163.setObjectName("label_163")
        self.verticalLayout_36.addWidget(self.label_163)
        self.label_164 = QtWidgets.QLabel(self.widget_9)
        self.label_164.setMinimumSize(QtCore.QSize(289, 19))
        self.label_164.setMaximumSize(QtCore.QSize(289, 19))
        self.label_164.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 9pt \"Nirmala UI Semilight\";\n"
"")
        self.label_164.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_164.setObjectName("label_164")
        self.verticalLayout_36.addWidget(self.label_164)
        self.label_165 = QtWidgets.QLabel(self.widget_9)
        self.label_165.setMinimumSize(QtCore.QSize(289, 19))
        self.label_165.setMaximumSize(QtCore.QSize(289, 19))
        self.label_165.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_165.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_165.setObjectName("label_165")
        self.verticalLayout_36.addWidget(self.label_165)
        self.label_166 = QtWidgets.QLabel(self.widget_9)
        self.label_166.setMinimumSize(QtCore.QSize(289, 60))
        self.label_166.setMaximumSize(QtCore.QSize(289, 60))
        self.label_166.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 9pt \"Nirmala UI Semilight\";\n"
"")
        self.label_166.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_166.setObjectName("label_166")
        self.verticalLayout_36.addWidget(self.label_166)
        self.label_167 = QtWidgets.QLabel(self.widget_9)
        self.label_167.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_167.setObjectName("label_167")
        self.verticalLayout_36.addWidget(self.label_167, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_28.addLayout(self.verticalLayout_36)
        self.gridLayout_11.addLayout(self.horizontalLayout_28, 23, 0, 1, 2)
        self.label_168 = QtWidgets.QLabel(self.widget_9)
        self.label_168.setMinimumSize(QtCore.QSize(0, 50))
        self.label_168.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(193, 188, 154,25);\n"
"font: 75 18pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_168.setAlignment(QtCore.Qt.AlignCenter)
        self.label_168.setObjectName("label_168")
        self.gridLayout_11.addWidget(self.label_168, 17, 0, 1, 2)
        spacerItem46 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem46, 10, 0, 1, 2)
        spacerItem47 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem47, 22, 0, 1, 2)
        spacerItem48 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem48, 16, 0, 1, 2)
        spacerItem49 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem49, 14, 0, 1, 2)
        spacerItem50 = QtWidgets.QSpacerItem(40, 40, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem50, 20, 0, 1, 2)
        self.horizontalLayout_31 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_31.setObjectName("horizontalLayout_31")
        self.horizontalLayout_32 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_32.setObjectName("horizontalLayout_32")
        self.suite2_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.suite2_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.suite2_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.suite2_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.suite2_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.suite2_rbtn_gst.setText("")
        self.suite2_rbtn_gst.setObjectName("suite2_rbtn_gst")
        self.horizontalLayout_32.addWidget(self.suite2_rbtn_gst)
        spacerItem51 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_32.addItem(spacerItem51)
        self.verticalLayout_20 = QtWidgets.QVBoxLayout()
        self.verticalLayout_20.setObjectName("verticalLayout_20")
        self.label_169 = QtWidgets.QLabel(self.widget_9)
        self.label_169.setMinimumSize(QtCore.QSize(150, 150))
        self.label_169.setMaximumSize(QtCore.QSize(150, 150))
        self.label_169.setStyleSheet("")
        self.label_169.setText("")
        self.label_169.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite2_2.jpg"))
        self.label_169.setScaledContents(True)
        self.label_169.setObjectName("label_169")
        self.verticalLayout_20.addWidget(self.label_169)
        self.label_170 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_170.sizePolicy().hasHeightForWidth())
        self.label_170.setSizePolicy(sizePolicy)
        self.label_170.setMinimumSize(QtCore.QSize(150, 49))
        self.label_170.setMaximumSize(QtCore.QSize(150, 18))
        self.label_170.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_170.setAlignment(QtCore.Qt.AlignCenter)
        self.label_170.setObjectName("label_170")
        self.verticalLayout_20.addWidget(self.label_170)
        self.horizontalLayout_32.addLayout(self.verticalLayout_20)
        self.horizontalLayout_31.addLayout(self.horizontalLayout_32)
        self.verticalLayout_37 = QtWidgets.QVBoxLayout()
        self.verticalLayout_37.setSpacing(0)
        self.verticalLayout_37.setObjectName("verticalLayout_37")
        self.label_171 = QtWidgets.QLabel(self.widget_9)
        self.label_171.setMinimumSize(QtCore.QSize(315, 19))
        self.label_171.setMaximumSize(QtCore.QSize(289, 19))
        self.label_171.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_171.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_171.setObjectName("label_171")
        self.verticalLayout_37.addWidget(self.label_171)
        self.label_172 = QtWidgets.QLabel(self.widget_9)
        self.label_172.setMinimumSize(QtCore.QSize(308, 19))
        self.label_172.setMaximumSize(QtCore.QSize(289, 19))
        self.label_172.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_172.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_172.setObjectName("label_172")
        self.verticalLayout_37.addWidget(self.label_172)
        self.label_173 = QtWidgets.QLabel(self.widget_9)
        self.label_173.setMinimumSize(QtCore.QSize(289, 19))
        self.label_173.setMaximumSize(QtCore.QSize(289, 19))
        self.label_173.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_173.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_173.setObjectName("label_173")
        self.verticalLayout_37.addWidget(self.label_173)
        self.label_174 = QtWidgets.QLabel(self.widget_9)
        self.label_174.setMinimumSize(QtCore.QSize(289, 19))
        self.label_174.setMaximumSize(QtCore.QSize(289, 19))
        self.label_174.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_174.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_174.setObjectName("label_174")
        self.verticalLayout_37.addWidget(self.label_174)
        self.label_175 = QtWidgets.QLabel(self.widget_9)
        self.label_175.setMinimumSize(QtCore.QSize(289, 19))
        self.label_175.setMaximumSize(QtCore.QSize(289, 19))
        self.label_175.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_175.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_175.setObjectName("label_175")
        self.verticalLayout_37.addWidget(self.label_175)
        self.label_176 = QtWidgets.QLabel(self.widget_9)
        self.label_176.setMinimumSize(QtCore.QSize(289, 74))
        self.label_176.setMaximumSize(QtCore.QSize(289, 60))
        self.label_176.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_176.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_176.setObjectName("label_176")
        self.verticalLayout_37.addWidget(self.label_176, 0, QtCore.Qt.AlignTop)
        self.label_177 = QtWidgets.QLabel(self.widget_9)
        self.label_177.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_177.setObjectName("label_177")
        self.verticalLayout_37.addWidget(self.label_177, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_31.addLayout(self.verticalLayout_37)
        self.gridLayout_11.addLayout(self.horizontalLayout_31, 21, 0, 1, 2)
        self.horizontalLayout_33 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_33.setObjectName("horizontalLayout_33")
        self.horizontalLayout_34 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_34.setObjectName("horizontalLayout_34")
        self.economy3_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.economy3_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.economy3_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.economy3_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.economy3_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.economy3_rbtn_gst.setText("")
        self.economy3_rbtn_gst.setObjectName("economy3_rbtn_gst")
        self.horizontalLayout_34.addWidget(self.economy3_rbtn_gst)
        spacerItem52 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_34.addItem(spacerItem52)
        self.verticalLayout_6 = QtWidgets.QVBoxLayout()
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.label_178 = QtWidgets.QLabel(self.widget_9)
        self.label_178.setMinimumSize(QtCore.QSize(150, 150))
        self.label_178.setMaximumSize(QtCore.QSize(150, 150))
        self.label_178.setStyleSheet("")
        self.label_178.setText("")
        self.label_178.setPixmap(QtGui.QPixmap(":/Economy Room/economy3_3.jpg"))
        self.label_178.setScaledContents(True)
        self.label_178.setObjectName("label_178")
        self.verticalLayout_6.addWidget(self.label_178)
        self.label_179 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_179.sizePolicy().hasHeightForWidth())
        self.label_179.setSizePolicy(sizePolicy)
        self.label_179.setMinimumSize(QtCore.QSize(150, 45))
        self.label_179.setMaximumSize(QtCore.QSize(150, 18))
        self.label_179.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_179.setAlignment(QtCore.Qt.AlignCenter)
        self.label_179.setObjectName("label_179")
        self.verticalLayout_6.addWidget(self.label_179)
        self.horizontalLayout_34.addLayout(self.verticalLayout_6)
        self.horizontalLayout_33.addLayout(self.horizontalLayout_34)
        self.verticalLayout_21 = QtWidgets.QVBoxLayout()
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName("verticalLayout_21")
        self.label_180 = QtWidgets.QLabel(self.widget_9)
        self.label_180.setMinimumSize(QtCore.QSize(315, 19))
        self.label_180.setMaximumSize(QtCore.QSize(292, 19))
        self.label_180.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_180.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_180.setObjectName("label_180")
        self.verticalLayout_21.addWidget(self.label_180)
        self.label_181 = QtWidgets.QLabel(self.widget_9)
        self.label_181.setMinimumSize(QtCore.QSize(311, 19))
        self.label_181.setMaximumSize(QtCore.QSize(289, 19))
        self.label_181.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_181.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_181.setObjectName("label_181")
        self.verticalLayout_21.addWidget(self.label_181)
        self.label_182 = QtWidgets.QLabel(self.widget_9)
        self.label_182.setMinimumSize(QtCore.QSize(289, 19))
        self.label_182.setMaximumSize(QtCore.QSize(289, 19))
        self.label_182.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_182.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_182.setObjectName("label_182")
        self.verticalLayout_21.addWidget(self.label_182)
        self.label_183 = QtWidgets.QLabel(self.widget_9)
        self.label_183.setMinimumSize(QtCore.QSize(289, 19))
        self.label_183.setMaximumSize(QtCore.QSize(289, 19))
        self.label_183.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_183.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_183.setObjectName("label_183")
        self.verticalLayout_21.addWidget(self.label_183)
        self.label_184 = QtWidgets.QLabel(self.widget_9)
        self.label_184.setMinimumSize(QtCore.QSize(289, 19))
        self.label_184.setMaximumSize(QtCore.QSize(289, 19))
        self.label_184.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_184.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_184.setObjectName("label_184")
        self.verticalLayout_21.addWidget(self.label_184)
        self.label_185 = QtWidgets.QLabel(self.widget_9)
        self.label_185.setMinimumSize(QtCore.QSize(289, 71))
        self.label_185.setMaximumSize(QtCore.QSize(289, 60))
        self.label_185.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_185.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_185.setObjectName("label_185")
        self.verticalLayout_21.addWidget(self.label_185)
        self.label_186 = QtWidgets.QLabel(self.widget_9)
        self.label_186.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_186.setObjectName("label_186")
        self.verticalLayout_21.addWidget(self.label_186, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_33.addLayout(self.verticalLayout_21)
        self.gridLayout_11.addLayout(self.horizontalLayout_33, 7, 0, 1, 2)
        self.horizontalLayout_35 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_35.setObjectName("horizontalLayout_35")
        self.horizontalLayout_36 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_36.setObjectName("horizontalLayout_36")
        self.suite1_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.suite1_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.suite1_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.suite1_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.suite1_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.suite1_rbtn_gst.setText("")
        self.suite1_rbtn_gst.setObjectName("suite1_rbtn_gst")
        self.horizontalLayout_36.addWidget(self.suite1_rbtn_gst)
        spacerItem53 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_36.addItem(spacerItem53)
        self.verticalLayout_38 = QtWidgets.QVBoxLayout()
        self.verticalLayout_38.setObjectName("verticalLayout_38")
        self.label_187 = QtWidgets.QLabel(self.widget_9)
        self.label_187.setMinimumSize(QtCore.QSize(150, 150))
        self.label_187.setMaximumSize(QtCore.QSize(150, 150))
        self.label_187.setStyleSheet("")
        self.label_187.setText("")
        self.label_187.setPixmap(QtGui.QPixmap(":/Suite Rooms/suite1_1.jpg"))
        self.label_187.setScaledContents(True)
        self.label_187.setObjectName("label_187")
        self.verticalLayout_38.addWidget(self.label_187)
        self.label_188 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_188.sizePolicy().hasHeightForWidth())
        self.label_188.setSizePolicy(sizePolicy)
        self.label_188.setMinimumSize(QtCore.QSize(150, 44))
        self.label_188.setMaximumSize(QtCore.QSize(150, 18))
        self.label_188.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_188.setAlignment(QtCore.Qt.AlignCenter)
        self.label_188.setObjectName("label_188")
        self.verticalLayout_38.addWidget(self.label_188)
        self.horizontalLayout_36.addLayout(self.verticalLayout_38)
        self.horizontalLayout_35.addLayout(self.horizontalLayout_36)
        self.verticalLayout_39 = QtWidgets.QVBoxLayout()
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName("verticalLayout_39")
        self.label_189 = QtWidgets.QLabel(self.widget_9)
        self.label_189.setMinimumSize(QtCore.QSize(315, 19))
        self.label_189.setMaximumSize(QtCore.QSize(289, 19))
        self.label_189.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_189.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_189.setObjectName("label_189")
        self.verticalLayout_39.addWidget(self.label_189)
        self.label_190 = QtWidgets.QLabel(self.widget_9)
        self.label_190.setMinimumSize(QtCore.QSize(308, 19))
        self.label_190.setMaximumSize(QtCore.QSize(289, 19))
        self.label_190.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_190.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_190.setObjectName("label_190")
        self.verticalLayout_39.addWidget(self.label_190)
        self.label_191 = QtWidgets.QLabel(self.widget_9)
        self.label_191.setMinimumSize(QtCore.QSize(289, 19))
        self.label_191.setMaximumSize(QtCore.QSize(289, 19))
        self.label_191.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_191.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_191.setObjectName("label_191")
        self.verticalLayout_39.addWidget(self.label_191)
        self.label_192 = QtWidgets.QLabel(self.widget_9)
        self.label_192.setMinimumSize(QtCore.QSize(289, 19))
        self.label_192.setMaximumSize(QtCore.QSize(289, 19))
        self.label_192.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_192.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_192.setObjectName("label_192")
        self.verticalLayout_39.addWidget(self.label_192)
        self.label_193 = QtWidgets.QLabel(self.widget_9)
        self.label_193.setMinimumSize(QtCore.QSize(289, 19))
        self.label_193.setMaximumSize(QtCore.QSize(289, 19))
        self.label_193.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_193.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_193.setObjectName("label_193")
        self.verticalLayout_39.addWidget(self.label_193)
        self.label_194 = QtWidgets.QLabel(self.widget_9)
        self.label_194.setMinimumSize(QtCore.QSize(289, 73))
        self.label_194.setMaximumSize(QtCore.QSize(289, 60))
        self.label_194.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_194.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_194.setObjectName("label_194")
        self.verticalLayout_39.addWidget(self.label_194)
        self.label_195 = QtWidgets.QLabel(self.widget_9)
        self.label_195.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_195.setObjectName("label_195")
        self.verticalLayout_39.addWidget(self.label_195, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_35.addLayout(self.verticalLayout_39)
        self.gridLayout_11.addLayout(self.horizontalLayout_35, 19, 0, 1, 2)
        spacerItem54 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_11.addItem(spacerItem54, 1, 0, 1, 2)
        self.horizontalLayout_37 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_37.setObjectName("horizontalLayout_37")
        self.horizontalLayout_38 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_38.setObjectName("horizontalLayout_38")
        self.deluxe1_rbtn_gst = QtWidgets.QRadioButton(self.widget_9)
        self.deluxe1_rbtn_gst.setMinimumSize(QtCore.QSize(19, 13))
        self.deluxe1_rbtn_gst.setMaximumSize(QtCore.QSize(19, 13))
        self.deluxe1_rbtn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.deluxe1_rbtn_gst.setStyleSheet("QRadioButton::indicator:checked {\n"
"                background-color: rgb(231, 199, 112);\n"
"           \n"
"         \n"
"                border: 1px ;\n"
"                border-radius: 1px;  \n"
"            }\n"
"  \n"
"            ")
        self.deluxe1_rbtn_gst.setText("")
        self.deluxe1_rbtn_gst.setObjectName("deluxe1_rbtn_gst")
        self.horizontalLayout_38.addWidget(self.deluxe1_rbtn_gst)
        spacerItem55 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.horizontalLayout_38.addItem(spacerItem55)
        self.verticalLayout_7 = QtWidgets.QVBoxLayout()
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.label_196 = QtWidgets.QLabel(self.widget_9)
        self.label_196.setMinimumSize(QtCore.QSize(150, 150))
        self.label_196.setMaximumSize(QtCore.QSize(150, 150))
        self.label_196.setStyleSheet("")
        self.label_196.setText("")
        self.label_196.setPixmap(QtGui.QPixmap(":/Deluxe Rooms/deluxe 1_1.png"))
        self.label_196.setScaledContents(True)
        self.label_196.setObjectName("label_196")
        self.verticalLayout_7.addWidget(self.label_196)
        self.label_197 = QtWidgets.QLabel(self.widget_9)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_197.sizePolicy().hasHeightForWidth())
        self.label_197.setSizePolicy(sizePolicy)
        self.label_197.setMinimumSize(QtCore.QSize(150, 43))
        self.label_197.setMaximumSize(QtCore.QSize(150, 18))
        self.label_197.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,10);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_197.setAlignment(QtCore.Qt.AlignCenter)
        self.label_197.setObjectName("label_197")
        self.verticalLayout_7.addWidget(self.label_197)
        self.horizontalLayout_38.addLayout(self.verticalLayout_7)
        self.horizontalLayout_37.addLayout(self.horizontalLayout_38)
        self.verticalLayout_40 = QtWidgets.QVBoxLayout()
        self.verticalLayout_40.setSpacing(0)
        self.verticalLayout_40.setObjectName("verticalLayout_40")
        self.label_198 = QtWidgets.QLabel(self.widget_9)
        self.label_198.setMinimumSize(QtCore.QSize(315, 19))
        self.label_198.setMaximumSize(QtCore.QSize(289, 19))
        self.label_198.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_198.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_198.setObjectName("label_198")
        self.verticalLayout_40.addWidget(self.label_198)
        self.label_199 = QtWidgets.QLabel(self.widget_9)
        self.label_199.setMinimumSize(QtCore.QSize(308, 19))
        self.label_199.setMaximumSize(QtCore.QSize(289, 19))
        self.label_199.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_199.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_199.setObjectName("label_199")
        self.verticalLayout_40.addWidget(self.label_199)
        self.label_200 = QtWidgets.QLabel(self.widget_9)
        self.label_200.setMinimumSize(QtCore.QSize(289, 19))
        self.label_200.setMaximumSize(QtCore.QSize(289, 19))
        self.label_200.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_200.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_200.setObjectName("label_200")
        self.verticalLayout_40.addWidget(self.label_200)
        self.label_201 = QtWidgets.QLabel(self.widget_9)
        self.label_201.setMinimumSize(QtCore.QSize(289, 19))
        self.label_201.setMaximumSize(QtCore.QSize(289, 19))
        self.label_201.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_201.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_201.setObjectName("label_201")
        self.verticalLayout_40.addWidget(self.label_201)
        self.label_202 = QtWidgets.QLabel(self.widget_9)
        self.label_202.setMinimumSize(QtCore.QSize(289, 19))
        self.label_202.setMaximumSize(QtCore.QSize(289, 19))
        self.label_202.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 12pt \"Palatino Linotype\";\n"
"")
        self.label_202.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_202.setObjectName("label_202")
        self.verticalLayout_40.addWidget(self.label_202)
        self.label_203 = QtWidgets.QLabel(self.widget_9)
        self.label_203.setMinimumSize(QtCore.QSize(289, 60))
        self.label_203.setMaximumSize(QtCore.QSize(289, 60))
        self.label_203.setStyleSheet("         color: rgb(193, 188, 154);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"")
        self.label_203.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.label_203.setObjectName("label_203")
        self.verticalLayout_40.addWidget(self.label_203)
        self.label_204 = QtWidgets.QLabel(self.widget_9)
        self.label_204.setStyleSheet("color: rgb(231, 199, 112);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"")
        self.label_204.setObjectName("label_204")
        self.verticalLayout_40.addWidget(self.label_204, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_37.addLayout(self.verticalLayout_40)
        self.gridLayout_11.addLayout(self.horizontalLayout_37, 11, 0, 1, 2)
        self.gridLayout_10.addWidget(self.widget_9, 0, 0, 1, 1)
        self.gridLayout_14.addWidget(self.widget_8, 0, 1, 1, 1)
        self.gridLayout_9.addWidget(self.widget_7, 2, 1, 1, 1)
        self.scrollArea_4.setWidget(self.scrollAreaWidgetContents_4)
        self.verticalLayout_18.addWidget(self.scrollArea_4)
        self.gridLayout_3.addWidget(self.widget_6, 1, 0, 2, 1)
        self.widget_2 = QtWidgets.QWidget(self.booking_page_gst)
        self.widget_2.setObjectName("widget_2")
        self.verticalLayout_22 = QtWidgets.QVBoxLayout(self.widget_2)
        self.verticalLayout_22.setObjectName("verticalLayout_22")
        self.avail_gst = QtWidgets.QPushButton(self.widget_2)
        self.avail_gst.setMinimumSize(QtCore.QSize(206, 38))
        self.avail_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.avail_gst.setStyleSheet("QPushButton{\n"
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
        self.avail_gst.setObjectName("avail_gst")
        self.verticalLayout_22.addWidget(self.avail_gst)
        self.label_88 = QtWidgets.QLabel(self.widget_2)
        self.label_88.setStyleSheet("color: black;\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"border-radius:10px;\n"
"")
        self.label_88.setObjectName("label_88")
        self.verticalLayout_22.addWidget(self.label_88)
        self.gridLayout_3.addWidget(self.widget_2, 3, 0, 1, 1)
        self.frame = QtWidgets.QFrame(self.booking_page_gst)
        self.frame.setStyleSheet("background-color: rgab(255, 170, 255,0);")
        self.frame.setObjectName("frame")
        self.verticalLayout_10 = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout_10.setObjectName("verticalLayout_10")
        self.label_8 = QtWidgets.QLabel(self.frame)
        self.label_8.setStyleSheet("color: orange;\n"
"font: 75 11pt \"Palatino Linotype\";\n"
"border-radius:10px;\n"
"")
        self.label_8.setObjectName("label_8")
        self.verticalLayout_10.addWidget(self.label_8)
        spacerItem56 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_10.addItem(spacerItem56)
        self.label_10 = QtWidgets.QLabel(self.frame)
        self.label_10.setMinimumSize(QtCore.QSize(175, 18))
        self.label_10.setMaximumSize(QtCore.QSize(175, 18))
        self.label_10.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,0);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_10.setAlignment(QtCore.Qt.AlignCenter)
        self.label_10.setObjectName("label_10")
        self.verticalLayout_10.addWidget(self.label_10)
        self.checkin_display_gst = QtWidgets.QDateEdit(self.frame)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.checkin_display_gst.sizePolicy().hasHeightForWidth())
        self.checkin_display_gst.setSizePolicy(sizePolicy)
        self.checkin_display_gst.setMinimumSize(QtCore.QSize(0, 25))
        self.checkin_display_gst.setMaximumSize(QtCore.QSize(183, 25))
        self.checkin_display_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.checkin_display_gst.setToolTipDuration(-2)
        self.checkin_display_gst.setStyleSheet("QDateEdit {             color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"                                border-color: rgba(201, 157, 82,50); \n"
"                                border-radius: 10px; \n"
"                                font: 75 10pt \"Palatino Linotype\";\n"
"                                background-color:rgba(0,0,0,0)\n"
"                                \n"
"                                } \n"
"")
        self.checkin_display_gst.setReadOnly(False)
        self.checkin_display_gst.setButtonSymbols(QtWidgets.QAbstractSpinBox.PlusMinus)
        self.checkin_display_gst.setCalendarPopup(True)
        self.checkin_display_gst.setObjectName("checkin_display_gst")
        self.verticalLayout_10.addWidget(self.checkin_display_gst)
        self.label_12 = QtWidgets.QLabel(self.frame)
        self.label_12.setMinimumSize(QtCore.QSize(175, 15))
        self.label_12.setMaximumSize(QtCore.QSize(175, 11))
        self.label_12.setStyleSheet("color: rgba(193, 188, 154,175);\n"
"font: 75 10pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_12.setObjectName("label_12")
        self.verticalLayout_10.addWidget(self.label_12)
        self.label_11 = QtWidgets.QLabel(self.frame)
        self.label_11.setMinimumSize(QtCore.QSize(175, 18))
        self.label_11.setMaximumSize(QtCore.QSize(175, 18))
        self.label_11.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,0);\n"
"font: 75 13pt \"Palatino Linotype\";\n"
"")
        self.label_11.setAlignment(QtCore.Qt.AlignCenter)
        self.label_11.setObjectName("label_11")
        self.verticalLayout_10.addWidget(self.label_11)
        self.checkout_display_gst = QtWidgets.QDateEdit(self.frame)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.checkout_display_gst.sizePolicy().hasHeightForWidth())
        self.checkout_display_gst.setSizePolicy(sizePolicy)
        self.checkout_display_gst.setMinimumSize(QtCore.QSize(0, 25))
        self.checkout_display_gst.setMaximumSize(QtCore.QSize(183, 25))
        self.checkout_display_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.checkout_display_gst.setToolTipDuration(-2)
        self.checkout_display_gst.setStyleSheet("QDateEdit {             color: rgb(193, 188, 154);\n"
"                       border: 1px solid; \n"
"                                border-color: rgba(201, 157, 82,50); \n"
"                                border-radius: 10px; \n"
"                                font: 75 10pt \"Palatino Linotype\";\n"
"                                background-color:rgba(0,0,0,0)\n"
"                                \n"
"                                } \n"
"")
        self.checkout_display_gst.setReadOnly(False)
        self.checkout_display_gst.setButtonSymbols(QtWidgets.QAbstractSpinBox.UpDownArrows)
        self.checkout_display_gst.setCalendarPopup(True)
        self.checkout_display_gst.setObjectName("checkout_display_gst")
        self.verticalLayout_10.addWidget(self.checkout_display_gst)
        self.label_13 = QtWidgets.QLabel(self.frame)
        self.label_13.setMinimumSize(QtCore.QSize(175, 15))
        self.label_13.setMaximumSize(QtCore.QSize(175, 11))
        self.label_13.setStyleSheet("color: rgba(193, 188, 154,175);\n"
"font: 75 10pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_13.setObjectName("label_13")
        self.verticalLayout_10.addWidget(self.label_13)
        spacerItem57 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_10.addItem(spacerItem57)
        self.label_89 = QtWidgets.QLabel(self.frame)
        self.label_89.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(231, 199, 112,0);\n"
"font: 75 10pt \"Palatino Linotype\";\n"
"")
        self.label_89.setObjectName("label_89")
        self.verticalLayout_10.addWidget(self.label_89, 0, QtCore.Qt.AlignHCenter)
        spacerItem58 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_10.addItem(spacerItem58)
        self.label_90 = QtWidgets.QLabel(self.frame)
        self.label_90.setStyleSheet("color: rgb(193, 188, 154);\n"
"font: 75 15pt \"Palatino Linotype\";\n"
"border-radius:10px;\n"
"text-decoration: underline;")
        self.label_90.setObjectName("label_90")
        self.verticalLayout_10.addWidget(self.label_90, 0, QtCore.Qt.AlignHCenter)
        spacerItem59 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.verticalLayout_10.addItem(spacerItem59)
        self.receipt_btn_gst = QtWidgets.QPushButton(self.frame)
        self.receipt_btn_gst.setMinimumSize(QtCore.QSize(183, 25))
        self.receipt_btn_gst.setMaximumSize(QtCore.QSize(183, 25))
        self.receipt_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.receipt_btn_gst.setStyleSheet("QPushButton{\n"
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
        self.receipt_btn_gst.setIconSize(QtCore.QSize(20, 22))
        self.receipt_btn_gst.setObjectName("receipt_btn_gst")
        self.verticalLayout_10.addWidget(self.receipt_btn_gst, 0, QtCore.Qt.AlignHCenter)
        self.rcpt_pic_lw_gst = QtWidgets.QListWidget(self.frame)
        self.rcpt_pic_lw_gst.setMinimumSize(QtCore.QSize(186, 30))
        self.rcpt_pic_lw_gst.setMaximumSize(QtCore.QSize(186, 30))
        self.rcpt_pic_lw_gst.setStyleSheet("background-color: rgba(0, 0, 0,15);")
        self.rcpt_pic_lw_gst.setObjectName("rcpt_pic_lw_gst")
        self.verticalLayout_10.addWidget(self.rcpt_pic_lw_gst)
        self.rmv_btn_gst = QtWidgets.QPushButton(self.frame)
        self.rmv_btn_gst.setMinimumSize(QtCore.QSize(90, 20))
        self.rmv_btn_gst.setMaximumSize(QtCore.QSize(90, 20))
        self.rmv_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.rmv_btn_gst.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgba(170, 0, 0,250 );\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
"            font: 75 8pt \"Palatino Linotype\";\n"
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
        self.rmv_btn_gst.setObjectName("rmv_btn_gst")
        self.verticalLayout_10.addWidget(self.rmv_btn_gst)
        spacerItem60 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_10.addItem(spacerItem60)
        spacerItem61 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_10.addItem(spacerItem61)
        self.submit_rsv_btn_gst = QtWidgets.QPushButton(self.frame)
        self.submit_rsv_btn_gst.setEnabled(False)
        self.submit_rsv_btn_gst.setMinimumSize(QtCore.QSize(174, 36))
        self.submit_rsv_btn_gst.setMaximumSize(QtCore.QSize(163, 36))
        self.submit_rsv_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.submit_rsv_btn_gst.setStyleSheet("QPushButton{\n"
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
        self.submit_rsv_btn_gst.setObjectName("submit_rsv_btn_gst")
        self.verticalLayout_10.addWidget(self.submit_rsv_btn_gst, 0, QtCore.Qt.AlignHCenter)
        spacerItem62 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_10.addItem(spacerItem62)
        self.gridLayout_3.addWidget(self.frame, 1, 1, 2, 2)
        self.stackedWidget.addWidget(self.booking_page_gst)
        self.reservation_page_gst = QtWidgets.QWidget()
        self.reservation_page_gst.setObjectName("reservation_page_gst")
        self.gridLayout_4 = QtWidgets.QGridLayout(self.reservation_page_gst)
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.RC_Tab = QtWidgets.QTabWidget(self.reservation_page_gst)
        self.RC_Tab.setBaseSize(QtCore.QSize(0, 0))
        font = QtGui.QFont()
        font.setFamily("Palatino Linotype")
        font.setPointSize(14)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(9)
        self.RC_Tab.setFont(font)
        self.RC_Tab.setCursor(QtGui.QCursor(QtCore.Qt.ArrowCursor))
        self.RC_Tab.setFocusPolicy(QtCore.Qt.NoFocus)
        self.RC_Tab.setStyleSheet("\n"
"\n"
"\n"
"\n"
"\n"
"QTabWidget {\n"
"          color: rgb(231, 199, 112);\n"
"            font: 75 pt \"Palatino Linotype\";\n"
"        }\n"
"        \n"
"        /* Tab Bar Styles */\n"
"        QTabBar::tab {/* Background color of tabs */\n"
"            background-color:rgba(0,0,0,0);\n"
"            padding: 15px;\n"
"            margin-bottom: 0px;\n"
"               color: rgb(193, 188, 154);\n"
"            font: 75 11pt \"Palatino Linotype\";\n"
"         \n"
"\n"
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
        self.RC_Tab.setTabShape(QtWidgets.QTabWidget.Rounded)
        self.RC_Tab.setIconSize(QtCore.QSize(16, 16))
        self.RC_Tab.setDocumentMode(True)
        self.RC_Tab.setObjectName("RC_Tab")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.gridLayout_12 = QtWidgets.QGridLayout(self.tab)
        self.gridLayout_12.setObjectName("gridLayout_12")
        spacerItem63 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_12.addItem(spacerItem63, 0, 0, 1, 1)
        self.label_18 = QtWidgets.QLabel(self.tab)
        self.label_18.setMinimumSize(QtCore.QSize(250, 250))
        self.label_18.setMaximumSize(QtCore.QSize(250, 250))
        self.label_18.setText("")
        self.label_18.setPixmap(QtGui.QPixmap(":/logo,icon/logo.png"))
        self.label_18.setScaledContents(True)
        self.label_18.setObjectName("label_18")
        self.gridLayout_12.addWidget(self.label_18, 0, 1, 1, 1)
        spacerItem64 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_12.addItem(spacerItem64, 0, 2, 1, 1)
        self.verticalLayout_23 = QtWidgets.QVBoxLayout()
        self.verticalLayout_23.setObjectName("verticalLayout_23")
        self.verticalLayout_24 = QtWidgets.QVBoxLayout()
        self.verticalLayout_24.setObjectName("verticalLayout_24")
        self.gridLayout_8 = QtWidgets.QGridLayout()
        self.gridLayout_8.setHorizontalSpacing(0)
        self.gridLayout_8.setVerticalSpacing(3)
        self.gridLayout_8.setObjectName("gridLayout_8")
        self.ypd_firstname_gst = QtWidgets.QLineEdit(self.tab)
        self.ypd_firstname_gst.setMinimumSize(QtCore.QSize(0, 30))
        self.ypd_firstname_gst.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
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
        self.ypd_firstname_gst.setReadOnly(True)
        self.ypd_firstname_gst.setObjectName("ypd_firstname_gst")
        self.gridLayout_8.addWidget(self.ypd_firstname_gst, 3, 0, 1, 1)
        self.label_19 = QtWidgets.QLabel(self.tab)
        self.label_19.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"\n"
"    font: 75 15pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_19.setObjectName("label_19")
        self.gridLayout_8.addWidget(self.label_19, 0, 0, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_6 = QtWidgets.QLabel(self.tab)
        self.label_6.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"border-radius:11px")
        self.label_6.setObjectName("label_6")
        self.gridLayout_8.addWidget(self.label_6, 2, 0, 1, 1)
        spacerItem65 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_8.addItem(spacerItem65, 1, 0, 1, 1)
        self.fn_edit_btn_gst = QtWidgets.QPushButton(self.tab)
        self.fn_edit_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.fn_edit_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(0,0,0,0);\n"
"            color: rgb(231, 199, 112);\n"
"            padding: 1px 1px;    \n"
"            margin: 5px 4px;\n"
"           border-radius: 10px;\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"            font-weight:bold;\n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 ); \n"
"        }")
        self.fn_edit_btn_gst.setObjectName("fn_edit_btn_gst")
        self.gridLayout_8.addWidget(self.fn_edit_btn_gst, 3, 1, 1, 1)
        spacerItem66 = QtWidgets.QSpacerItem(40, 10, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_8.addItem(spacerItem66, 4, 0, 1, 1)
        self.verticalLayout_24.addLayout(self.gridLayout_8)
        self.gridLayout_15 = QtWidgets.QGridLayout()
        self.gridLayout_15.setSpacing(0)
        self.gridLayout_15.setObjectName("gridLayout_15")
        self.ypd_lastname_gst = QtWidgets.QLineEdit(self.tab)
        self.ypd_lastname_gst.setMinimumSize(QtCore.QSize(0, 30))
        self.ypd_lastname_gst.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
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
        self.ypd_lastname_gst.setReadOnly(True)
        self.ypd_lastname_gst.setObjectName("ypd_lastname_gst")
        self.gridLayout_15.addWidget(self.ypd_lastname_gst, 1, 0, 1, 1)
        self.ln_edit_btn_gst = QtWidgets.QPushButton(self.tab)
        self.ln_edit_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.ln_edit_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(0,0,0,0);\n"
"            color: rgb(231, 199, 112);\n"
"            padding: 1px 1px;    \n"
"            margin: 5px 4px;\n"
"           border-radius: 10px;\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"            font-weight:bold;\n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 ); \n"
"        }")
        self.ln_edit_btn_gst.setObjectName("ln_edit_btn_gst")
        self.gridLayout_15.addWidget(self.ln_edit_btn_gst, 1, 1, 1, 1)
        self.label_14 = QtWidgets.QLabel(self.tab)
        self.label_14.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"border-radius:11px")
        self.label_14.setObjectName("label_14")
        self.gridLayout_15.addWidget(self.label_14, 0, 0, 1, 1, QtCore.Qt.AlignBottom)
        self.verticalLayout_24.addLayout(self.gridLayout_15)
        self.gridLayout_16 = QtWidgets.QGridLayout()
        self.gridLayout_16.setSpacing(0)
        self.gridLayout_16.setObjectName("gridLayout_16")
        self.mn_edit_btn_gst = QtWidgets.QPushButton(self.tab)
        self.mn_edit_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.mn_edit_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(0,0,0,0);\n"
"            color: rgb(231, 199, 112);\n"
"            padding: 1px 1px;    \n"
"            margin: 5px 4px;\n"
"           border-radius: 10px;\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"            font-weight:bold;\n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 ); \n"
"        }")
        self.mn_edit_btn_gst.setObjectName("mn_edit_btn_gst")
        self.gridLayout_16.addWidget(self.mn_edit_btn_gst, 2, 1, 1, 1)
        self.label_15 = QtWidgets.QLabel(self.tab)
        self.label_15.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"border-radius:11px")
        self.label_15.setObjectName("label_15")
        self.gridLayout_16.addWidget(self.label_15, 1, 0, 1, 1, QtCore.Qt.AlignBottom)
        spacerItem67 = QtWidgets.QSpacerItem(40, 10, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_16.addItem(spacerItem67, 0, 0, 1, 1)
        spacerItem68 = QtWidgets.QSpacerItem(40, 10, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_16.addItem(spacerItem68, 3, 0, 1, 1)
        self.ypd_middlename_gst = QtWidgets.QLineEdit(self.tab)
        self.ypd_middlename_gst.setMinimumSize(QtCore.QSize(0, 30))
        self.ypd_middlename_gst.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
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
        self.ypd_middlename_gst.setReadOnly(True)
        self.ypd_middlename_gst.setObjectName("ypd_middlename_gst")
        self.gridLayout_16.addWidget(self.ypd_middlename_gst, 2, 0, 1, 1)
        self.verticalLayout_24.addLayout(self.gridLayout_16)
        self.gridLayout_18 = QtWidgets.QGridLayout()
        self.gridLayout_18.setSpacing(0)
        self.gridLayout_18.setObjectName("gridLayout_18")
        self.label_17 = QtWidgets.QLabel(self.tab)
        self.label_17.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"border-radius:11px")
        self.label_17.setObjectName("label_17")
        self.gridLayout_18.addWidget(self.label_17, 0, 0, 1, 1, QtCore.Qt.AlignBottom)
        self.address_edit_btn_gst = QtWidgets.QPushButton(self.tab)
        self.address_edit_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.address_edit_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(0,0,0,0);\n"
"            color: rgb(231, 199, 112);\n"
"            padding: 1px 1px;    \n"
"            margin: 5px 4px;\n"
"           border-radius: 10px;\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"            font-weight:bold;\n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 ); \n"
"        }")
        self.address_edit_btn_gst.setObjectName("address_edit_btn_gst")
        self.gridLayout_18.addWidget(self.address_edit_btn_gst, 1, 1, 1, 1)
        self.ypd_address_gst = QtWidgets.QLineEdit(self.tab)
        self.ypd_address_gst.setMinimumSize(QtCore.QSize(0, 30))
        self.ypd_address_gst.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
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
        self.ypd_address_gst.setReadOnly(True)
        self.ypd_address_gst.setObjectName("ypd_address_gst")
        self.gridLayout_18.addWidget(self.ypd_address_gst, 1, 0, 1, 1)
        self.verticalLayout_24.addLayout(self.gridLayout_18)
        self.gridLayout_13 = QtWidgets.QGridLayout()
        self.gridLayout_13.setObjectName("gridLayout_13")
        self.ypd_email_gst = QtWidgets.QLineEdit(self.tab)
        self.ypd_email_gst.setMinimumSize(QtCore.QSize(0, 30))
        self.ypd_email_gst.setStyleSheet("QLineEdit {    color: rgb(231, 199, 112);\n"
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
        self.ypd_email_gst.setReadOnly(True)
        self.ypd_email_gst.setObjectName("ypd_email_gst")
        self.gridLayout_13.addWidget(self.ypd_email_gst, 1, 0, 1, 1)
        self.label_91 = QtWidgets.QLabel(self.tab)
        self.label_91.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"font: 10pt \"Nirmala UI Semilight\";\n"
"border-radius:11px")
        self.label_91.setObjectName("label_91")
        self.gridLayout_13.addWidget(self.label_91, 0, 0, 1, 1)
        self.email_edit_btn_gst = QtWidgets.QPushButton(self.tab)
        self.email_edit_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.email_edit_btn_gst.setStyleSheet("QPushButton{\n"
"            background-color: rgba(0,0,0,0);\n"
"            color: rgb(231, 199, 112);\n"
"            padding: 1px 1px;    \n"
"            margin: 5px 4px;\n"
"           border-radius: 10px;\n"
"        }\n"
"\n"
"        QPushButton:hover {\n"
"            font-weight:bold;\n"
"        }\n"
"\n"
"        QPushButton:pressed {\n"
"            background-color: rgba(0, 0, 0,0 ); \n"
"        }")
        self.email_edit_btn_gst.setObjectName("email_edit_btn_gst")
        self.gridLayout_13.addWidget(self.email_edit_btn_gst, 1, 1, 1, 1)
        self.verticalLayout_24.addLayout(self.gridLayout_13)
        self.verticalLayout_23.addLayout(self.verticalLayout_24)
        spacerItem69 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_23.addItem(spacerItem69)
        self.ypd_submit_btn_gst = QtWidgets.QPushButton(self.tab)
        self.ypd_submit_btn_gst.setEnabled(False)
        self.ypd_submit_btn_gst.setMinimumSize(QtCore.QSize(104, 33))
        self.ypd_submit_btn_gst.setMaximumSize(QtCore.QSize(104, 22))
        self.ypd_submit_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.ypd_submit_btn_gst.setStyleSheet("QPushButton{\n"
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
        self.ypd_submit_btn_gst.setObjectName("ypd_submit_btn_gst")
        self.verticalLayout_23.addWidget(self.ypd_submit_btn_gst, 0, QtCore.Qt.AlignHCenter)
        spacerItem70 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_23.addItem(spacerItem70)
        self.gridLayout_12.addLayout(self.verticalLayout_23, 0, 3, 2, 1)
        spacerItem71 = QtWidgets.QSpacerItem(59, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_12.addItem(spacerItem71, 0, 4, 1, 1)
        spacerItem72 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_12.addItem(spacerItem72, 0, 5, 1, 1)
        spacerItem73 = QtWidgets.QSpacerItem(20, 166, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_12.addItem(spacerItem73, 1, 1, 1, 1)
        spacerItem74 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_12.addItem(spacerItem74, 2, 3, 1, 1)
        self.RC_Tab.addTab(self.tab, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.gridLayout_23 = QtWidgets.QGridLayout(self.tab_2)
        self.gridLayout_23.setObjectName("gridLayout_23")
        spacerItem75 = QtWidgets.QSpacerItem(20, 442, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_23.addItem(spacerItem75, 0, 0, 3, 1)
        spacerItem76 = QtWidgets.QSpacerItem(686, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_23.addItem(spacerItem76, 0, 1, 1, 1)
        self.gridLayout_22 = QtWidgets.QGridLayout()
        self.gridLayout_22.setObjectName("gridLayout_22")
        self.rsv_details_tbl_gst = QtWidgets.QTableWidget(self.tab_2)
        self.rsv_details_tbl_gst.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.rsv_details_tbl_gst.setStyleSheet("\n"
"QTableWidget {\n"
"    background-color: rgba(0,0,0,50);\n"
"    alternate-background-color: rgba(224, 224, 224,50 );\n"
"    gridline-color: rgba(192, 192, 192, 200);\n"
"     text-align: center; \n"
"\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgba(193, 188, 154,50);\n"
"    padding: 4px;\n"
"    font-weight: bold;\n"
"    border: 1px solid  rgba(0,0,0, 50);\n"
"    font: 11pt \"Palatino Linotype\";\n"
"    color: rgb(231, 199, 112);\n"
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
"\n"
"}\n"
"\n"
"")
        self.rsv_details_tbl_gst.setFrameShape(QtWidgets.QFrame.NoFrame)
        self.rsv_details_tbl_gst.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.rsv_details_tbl_gst.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.rsv_details_tbl_gst.setTextElideMode(QtCore.Qt.ElideLeft)
        self.rsv_details_tbl_gst.setShowGrid(False)
        self.rsv_details_tbl_gst.setGridStyle(QtCore.Qt.NoPen)
        self.rsv_details_tbl_gst.setObjectName("rsv_details_tbl_gst")
        self.rsv_details_tbl_gst.setColumnCount(5)
        self.rsv_details_tbl_gst.setRowCount(9)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(7, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setVerticalHeaderItem(8, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setItem(0, 1, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setItem(0, 2, item)
        item = QtWidgets.QTableWidgetItem()
        self.rsv_details_tbl_gst.setItem(0, 3, item)
        self.rsv_details_tbl_gst.horizontalHeader().setCascadingSectionResizes(True)
        self.rsv_details_tbl_gst.horizontalHeader().setDefaultSectionSize(155)
        self.rsv_details_tbl_gst.horizontalHeader().setMinimumSectionSize(50)
        self.rsv_details_tbl_gst.horizontalHeader().setSortIndicatorShown(True)
        self.rsv_details_tbl_gst.horizontalHeader().setStretchLastSection(True)
        self.rsv_details_tbl_gst.verticalHeader().setVisible(False)
        self.rsv_details_tbl_gst.verticalHeader().setCascadingSectionResizes(False)
        self.rsv_details_tbl_gst.verticalHeader().setSortIndicatorShown(False)
        self.rsv_details_tbl_gst.verticalHeader().setStretchLastSection(True)
        self.gridLayout_22.addWidget(self.rsv_details_tbl_gst, 1, 1, 1, 1)
        self.cancel_btn_gst = QtWidgets.QPushButton(self.tab_2)
        self.cancel_btn_gst.setEnabled(False)
        self.cancel_btn_gst.setMinimumSize(QtCore.QSize(147, 39))
        self.cancel_btn_gst.setMaximumSize(QtCore.QSize(139, 25))
        self.cancel_btn_gst.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.cancel_btn_gst.setStyleSheet("QPushButton{\n"
"            \n"
"    background-color: rgb(136, 104, 53);\n"
"              color:rgb(255, 218, 124);\n"
"            padding: 1px 1px;    \n"
"        \n"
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
        self.cancel_btn_gst.setObjectName("cancel_btn_gst")
        self.gridLayout_22.addWidget(self.cancel_btn_gst, 2, 1, 1, 1, QtCore.Qt.AlignHCenter)
        self.label_20 = QtWidgets.QLabel(self.tab_2)
        self.label_20.setStyleSheet("color: rgb(231, 199, 112);\n"
"background-color: rgba(0,0,0, 75);\n"
"\n"
"    font: 75 15pt \"Palatino Linotype\";\n"
"border-radius:10px")
        self.label_20.setObjectName("label_20")
        self.gridLayout_22.addWidget(self.label_20, 0, 1, 1, 1, QtCore.Qt.AlignHCenter)
        spacerItem77 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_22.addItem(spacerItem77, 1, 2, 1, 1)
        spacerItem78 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_22.addItem(spacerItem78, 1, 0, 1, 1)
        self.gridLayout_23.addLayout(self.gridLayout_22, 1, 1, 1, 1)
        spacerItem79 = QtWidgets.QSpacerItem(20, 413, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.gridLayout_23.addItem(spacerItem79, 1, 2, 2, 1)
        spacerItem80 = QtWidgets.QSpacerItem(686, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout_23.addItem(spacerItem80, 2, 1, 1, 1)
        self.RC_Tab.addTab(self.tab_2, "")
        self.gridLayout_4.addWidget(self.RC_Tab, 0, 0, 1, 1)
        self.stackedWidget.addWidget(self.reservation_page_gst)
        self.gridLayout_2.addWidget(self.stackedWidget, 1, 1, 1, 1)
        Guest_Window.setCentralWidget(self.centralwidget)




########################################################

        self.home_btn_gst.clicked.connect(lambda: self.switch_page(0))
        self.rooms_btn_gst.clicked.connect(lambda: self.switch_page(1))
        self.booking_btn_gst.clicked.connect(lambda: self.switch_page(2))
        self.reservation_btn_gst.clicked.connect(lambda: self.switch_page(3))
        self.checkin_display_gst.dateChanged.connect(self.date_changed)
        self.checkout_display_gst.dateChanged.connect(self.date_changed)
        self.fn_edit_btn_gst.clicked.connect(self.enableEditingFN)
        self.ln_edit_btn_gst.clicked.connect(self.enableEditingLN)
        self.mn_edit_btn_gst.clicked.connect(self.enableEditingMN)
        self.address_edit_btn_gst.clicked.connect(self.enableEditingAD)
        self.email_edit_btn_gst.clicked.connect(self.enableEditingEM)
 
        
        
        

        
        

##########################################################

        self.retranslateUi(Guest_Window)
        self.stackedWidget.setCurrentIndex(0)
        self.RC_Tab.setCurrentIndex(0)
        self.menu_gst.toggled['bool'].connect(self.widget.setHidden) # type: ignore
        QtCore.QMetaObject.connectSlotsByName(Guest_Window)



    def retranslateUi(self, Guest_Window):
        _translate = QtCore.QCoreApplication.translate
        Guest_Window.setWindowTitle(_translate("Guest_Window", "JX Hotel"))
        self.home_btn_gst.setText(_translate("Guest_Window", "Home"))
        self.rooms_btn_gst.setText(_translate("Guest_Window", "Rooms"))
        self.reservation_btn_gst.setText(_translate("Guest_Window", "Reservation"))
        self.booking_btn_gst.setText(_translate("Guest_Window", "Booking"))
        self.log_out_btn_gst.setText(_translate("Guest_Window", "Exit"))
        self.label_79.setText(_translate("Guest_Window", "JX-Hotel"))
        self.label_80.setText(_translate("Guest_Window", "Welcome to JX-Hotel\n"
" Where our rooms blend comfort and elegance for a truly exceptional stay.\n"
"Explore our variety of accommodations, each thoughtfully appointed with modern\n"
" amenities to cater to your every need.Whether you\'re here for business or leisure,\n"
" we have the perfect room awaiting your arrival!!"))
        self.label_39.setText(_translate("Guest_Window", "Thank you for considering our hotel. We warmly invite you to reserve your stay and experience the\n"
"exceptional comfort and personalized service at JX-Hotel. Our team looks forward to making\n"
"your visit a truly memorable one"))
        self.label_27.setText(_translate("Guest_Window", "Economy 2"))
        self.label_65.setText(_translate("Guest_Window", "Deluxe 2"))
        self.label_22.setText(_translate("Guest_Window", "Economy 1"))
        self.label_35.setText(_translate("Guest_Window", "Deluxe 1"))
        self.label_29.setText(_translate("Guest_Window", "Economy 3"))
        self.label_68.setText(_translate("Guest_Window", "Suite 2"))
        self.label_67.setText(_translate("Guest_Window", "Suite 1"))
        self.label_66.setText(_translate("Guest_Window", "Deluxe 3"))
        self.label_30.setText(_translate("Guest_Window", "Deluxe"))
        self.label_21.setText(_translate("Guest_Window", "JX-Hotel"))
        self.label_23.setText(_translate("Guest_Window", "Now, let me introduce you to our cozy and budget-friendly economy rooms, \n"
"designed to offer comfort and convenience at an affordable price."))
        self.label_2.setText(_translate("Guest_Window", " Note: all time of check-in and check-out of reservations will be 12:00PM.*"))
        self.label_24.setText(_translate("Guest_Window", "Discover our hotel, featuring your choice of room that will \n"
" best fit your desires and experiences. Enjoy amenities such as air conditioning,\n"
" free Wi-Fi, and a flat-screen TV, all complemented by a charming city view."))
        self.label_25.setText(_translate("Guest_Window", "Economy"))
        self.label_69.setText(_translate("Guest_Window", "Suite 3"))
        self.label_34.setText(_translate("Guest_Window", "Suite"))
        self.label_70.setText(_translate("Guest_Window", "Please Select Your Room"))
        self.scrollArea_4.setToolTip(_translate("Guest_Window", "<html><head/><body><p>choose one room according to your preference</p></body></html>"))
        self.label_137.setText(_translate("Guest_Window", "Deluxe 2"))
        self.label_138.setText(_translate("Guest_Window", "Room Type:"))
        self.label_139.setText(_translate("Guest_Window", "Deluxe Room with king size bed"))
        self.label_140.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_141.setText(_translate("Guest_Window", "Maximum of 2-8 persons"))
        self.label_142.setText(_translate("Guest_Window", "Amenities:"))
        self.label_143.setText(_translate("Guest_Window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"City View\n"
"Bathtub"))
        self.label_74.setText(_translate("Guest_Window", " ₱ 8,500.00"))
        self.label_145.setText(_translate("Guest_Window", "Deluxe 3"))
        self.label_146.setText(_translate("Guest_Window", "Room Type:"))
        self.label_147.setText(_translate("Guest_Window", "Deluxe Room with king size beds"))
        self.label_148.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_149.setText(_translate("Guest_Window", "Maximum of 2-8 persons"))
        self.label_150.setText(_translate("Guest_Window", "Amenities:"))
        self.label_151.setText(_translate("Guest_Window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"Garden View \n"
"Personal Pool"))
        self.label_75.setText(_translate("Guest_Window", " ₱ 8,500.00"))
        self.label_71.setText(_translate("Guest_Window", "Deluxe Rooms"))
        self.label_73.setText(_translate("Guest_Window", "Economy 1"))
        self.label_76.setText(_translate("Guest_Window", "Room Type:"))
        self.label_77.setText(_translate("Guest_Window", "Economy Room with queen-size bed or two single beds"))
        self.label_78.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_81.setText(_translate("Guest_Window", "Maximum of 2-3 persons"))
        self.label_82.setText(_translate("Guest_Window", "Amenities:"))
        self.label_83.setText(_translate("Guest_Window", "Air conditioning\n"
"Free Wi-Fi\n"
"Flat-screen TV\n"
"City View"))
        self.label_84.setText(_translate("Guest_Window", "₱ 6,500.00"))
        self.label_86.setText(_translate("Guest_Window", "Economy 2"))
        self.label_87.setText(_translate("Guest_Window", "Room Type:"))
        self.label_152.setText(_translate("Guest_Window", "Economy Room with queen-size bed or two single beds"))
        self.label_153.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_154.setText(_translate("Guest_Window", "Maximum of 2-3 persons"))
        self.label_155.setText(_translate("Guest_Window", "Amenities:"))
        self.label_156.setText(_translate("Guest_Window", "Air conditioning\n"
"Free Wi-Fi\n"
"Flat-screen TV\n"
"Garden View"))
        self.label_157.setText(_translate("Guest_Window", " ₱ 6,500.00"))
        self.label_158.setText(_translate("Guest_Window", "Economy Rooms"))
        self.label_160.setText(_translate("Guest_Window", "Suite 3"))
        self.label_161.setText(_translate("Guest_Window", "Room Type:"))
        self.label_162.setText(_translate("Guest_Window", "Experience the supreme offers we have"))
        self.label_163.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_164.setText(_translate("Guest_Window", "Maximum of 30 people"))
        self.label_165.setText(_translate("Guest_Window", "Amenities:"))
        self.label_166.setText(_translate("Guest_Window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi/Pool/Theater Room/Three Master bedroom"))
        self.label_167.setText(_translate("Guest_Window", "₱ 10,000.00"))
        self.label_168.setText(_translate("Guest_Window", "Suite Rooms"))
        self.label_170.setText(_translate("Guest_Window", "Suite 2"))
        self.label_171.setText(_translate("Guest_Window", "Room Type:"))
        self.label_172.setText(_translate("Guest_Window", "Experience the supreme offers we have"))
        self.label_173.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_174.setText(_translate("Guest_Window", "Maximum of 30 people"))
        self.label_175.setText(_translate("Guest_Window", "Amenities:"))
        self.label_176.setText(_translate("Guest_Window", "Air conditioning/Own Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi/Pool/Theater Room/Three Master bedroom"))
        self.label_177.setText(_translate("Guest_Window", "₱ 10,000.00"))
        self.label_179.setText(_translate("Guest_Window", "Economy 3"))
        self.label_180.setText(_translate("Guest_Window", "Room Type:"))
        self.label_181.setText(_translate("Guest_Window", "Economy Room with queen-size bed or two single beds"))
        self.label_182.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_183.setText(_translate("Guest_Window", "Maximum of 2-3 persons"))
        self.label_184.setText(_translate("Guest_Window", "Amenities:"))
        self.label_185.setText(_translate("Guest_Window", "Air conditioning\n"
"Free Wi-Fi\n"
"Flat-screen TV\n"
"Easy Pool Access"))
        self.label_186.setText(_translate("Guest_Window", " ₱ 6,500.00"))
        self.label_188.setText(_translate("Guest_Window", "Suite 1"))
        self.label_189.setText(_translate("Guest_Window", "Room Type:"))
        self.label_190.setText(_translate("Guest_Window", "Experience the supreme offers we have"))
        self.label_191.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_192.setText(_translate("Guest_Window", "Maximum of 30 people"))
        self.label_193.setText(_translate("Guest_Window", "Amenities:"))
        self.label_194.setText(_translate("Guest_Window", "Air conditioning/Own Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi/Pool/Theater Room/Three Master bedroom"))
        self.label_195.setText(_translate("Guest_Window", "₱ 10,000.00"))
        self.label_197.setText(_translate("Guest_Window", "Deluxe 1"))
        self.label_198.setText(_translate("Guest_Window", "Room Type:"))
        self.label_199.setText(_translate("Guest_Window", "Deluxe Room with kings size bed"))
        self.label_200.setText(_translate("Guest_Window", "Occupancy:"))
        self.label_201.setText(_translate("Guest_Window", "Maximum of 2-8 persons"))
        self.label_202.setText(_translate("Guest_Window", "Amenities:"))
        self.label_203.setText(_translate("Guest_Window", "Air conditioning/Free Wi-Fi/Flat-screen TV\n"
"City View\n"
"Jacuzzi"))
        self.label_204.setText(_translate("Guest_Window", " ₱ 8,500.00"))
        self.avail_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Check the availability of the room that you have chosen. </p></body></html>"))
        self.avail_gst.setText(_translate("Guest_Window", "Click Room Availability"))
        self.label_88.setText(_translate("Guest_Window", "***Check the Room Availability first before paying and uploading your receipt.***"))
        self.label_8.setText(_translate("Guest_Window", "Check the Room Availability \n"
"first before paying and \n"
"uploading your receipt."))
        self.label_10.setText(_translate("Guest_Window", "Check-In Date:"))
        self.checkin_display_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>choose your check-in date from the calendar below</p></body></html>"))
        self.label_12.setText(_translate("Guest_Window", "Day/Month/Year"))
        self.label_11.setText(_translate("Guest_Window", "Check-Out Date:"))
        self.checkout_display_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>choose your check-out date from the calendar below</p></body></html>"))
        self.label_13.setText(_translate("Guest_Window", "Day/Month/Year"))
        self.label_89.setText(_translate("Guest_Window", "Send your payment through\n"
" this Bank Account Number:"))
        self.label_90.setText(_translate("Guest_Window", "10945629346"))
        self.receipt_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Please upload the photo of your receipt here.</p></body></html>"))
        self.receipt_btn_gst.setText(_translate("Guest_Window", "Upload Receipt"))
        self.rmv_btn_gst.setText(_translate("Guest_Window", "Remove Photo"))
        self.submit_rsv_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click this if you are done.</p></body></html>"))
        self.submit_rsv_btn_gst.setText(_translate("Guest_Window", "Submit Reservation"))
        self.label_19.setText(_translate("Guest_Window", "Your Personal Details"))
        self.label_6.setText(_translate("Guest_Window", "First Name"))
        self.fn_edit_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click here if you want some changes to your first name.</p></body></html>"))
        self.fn_edit_btn_gst.setText(_translate("Guest_Window", "edit"))
        self.ln_edit_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click here if you want some changes to your last name.</p></body></html>"))
        self.ln_edit_btn_gst.setText(_translate("Guest_Window", "edit"))
        self.label_14.setText(_translate("Guest_Window", "Last Name"))
        self.mn_edit_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click here if you want some changes to your middle name.</p></body></html>"))
        self.mn_edit_btn_gst.setText(_translate("Guest_Window", "edit"))
        self.label_15.setText(_translate("Guest_Window", "Middle Name"))
        self.label_17.setText(_translate("Guest_Window", "Address"))
        self.address_edit_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click here if you want some changes to your address.</p></body></html>"))
        self.address_edit_btn_gst.setText(_translate("Guest_Window", "edit"))
        self.label_91.setText(_translate("Guest_Window", "Email"))
        self.email_edit_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click here if you want some changes to your email.</p></body></html>"))
        self.email_edit_btn_gst.setText(_translate("Guest_Window", "edit"))
        self.ypd_submit_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click &quot;submit&quot; if you are done.</p></body></html>"))
        self.ypd_submit_btn_gst.setText(_translate("Guest_Window", "Submit"))
        self.RC_Tab.setTabText(self.RC_Tab.indexOf(self.tab), _translate("Guest_Window", "Accounts"))
        self.rsv_details_tbl_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Your reservation details will appear here.</p></body></html>"))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(0)
        item.setText(_translate("Guest_Window", "1."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(1)
        item.setText(_translate("Guest_Window", "2."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(2)
        item.setText(_translate("Guest_Window", "3."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(3)
        item.setText(_translate("Guest_Window", "4."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(4)
        item.setText(_translate("Guest_Window", "5."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(5)
        item.setText(_translate("Guest_Window", "6."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(6)
        item.setText(_translate("Guest_Window", "7."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(7)
        item.setText(_translate("Guest_Window", "8."))
        item = self.rsv_details_tbl_gst.verticalHeaderItem(8)
        item.setText(_translate("Guest_Window", "9."))
        item = self.rsv_details_tbl_gst.horizontalHeaderItem(0)
        item.setText(_translate("Guest_Window", "ID Number"))
        item = self.rsv_details_tbl_gst.horizontalHeaderItem(1)
        item.setText(_translate("Guest_Window", "Check -in Date"))
        item = self.rsv_details_tbl_gst.horizontalHeaderItem(2)
        item.setText(_translate("Guest_Window", "Check- out Date"))
        item = self.rsv_details_tbl_gst.horizontalHeaderItem(3)
        item.setText(_translate("Guest_Window", "Room Type"))
        item = self.rsv_details_tbl_gst.horizontalHeaderItem(4)
        item.setText(_translate("Guest_Window", "Status"))
        __sortingEnabled = self.rsv_details_tbl_gst.isSortingEnabled()
        self.rsv_details_tbl_gst.setSortingEnabled(False)
        self.rsv_details_tbl_gst.setSortingEnabled(__sortingEnabled)
        self.cancel_btn_gst.setToolTip(_translate("Guest_Window", "<html><head/><body><p>Click this if you are done selecting the reservation you want to cancel.</p></body></html>"))
        self.cancel_btn_gst.setText(_translate("Guest_Window", "Cancel Reservation"))
        self.label_20.setText(_translate("Guest_Window", "Reservation Details"))
        self.RC_Tab.setTabText(self.RC_Tab.indexOf(self.tab_2), _translate("Guest_Window", "Reservation"))
        
##############################METHODSSS

  
    def switch_page(self, page_index):
        self.stackedWidget.setCurrentIndex(page_index)
        
    def date_changed(self, date):
        if self.checkin_display_gst.date() and self.checkout_display_gst.date():
            self.submit_rsv_btn_gst.setEnabled(True)
    
    def enableEditingFN(self):
        self.ypd_firstname_gst.setReadOnly(False)
        self.ypd_submit_btn_gst.setEnabled(True)
    
    def enableEditingLN(self):
        self.ypd_lastname_gst.setReadOnly(False)
        self.ypd_submit_btn_gst.setEnabled(True)
        
    def enableEditingMN(self):
        self.ypd_middlename_gst.setReadOnly(False)
        self.ypd_submit_btn_gst.setEnabled(True)
        
    def enableEditingAD(self):
        self.ypd_address_gst.setReadOnly(False)
        self.ypd_submit_btn_gst.setEnabled(True)
        
    def enableEditingEM(self):
        self.ypd_email_gst.setReadOnly(False)
        self.ypd_submit_btn_gst.setEnabled(True)
        
    

###################################################################
 
import Hotel_rc


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Guest_Window = QtWidgets.QMainWindow()
    ui = Ui_Guest_Window()
    ui.setupUi(Guest_Window)
    Guest_Window.show()
    sys.exit(app.exec_())

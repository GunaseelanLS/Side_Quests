# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'notes.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy)
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 10, 780, 40))
        sizePolicy.setHeightForWidth(self.widget.sizePolicy().hasHeightForWidth())
        self.widget.setSizePolicy(sizePolicy)
        self.horizontalLayout_4 = QHBoxLayout(self.widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.clearButton = QPushButton(self.widget)
        self.clearButton.setObjectName(u"clearButton")

        self.horizontalLayout_4.addWidget(self.clearButton)

        self.switchButton = QPushButton(self.widget)
        self.switchButton.setObjectName(u"switchButton")

        self.horizontalLayout_4.addWidget(self.switchButton)

        self.saveButton = QPushButton(self.widget)
        self.saveButton.setObjectName(u"saveButton")

        self.horizontalLayout_4.addWidget(self.saveButton)

        self.exitButton = QPushButton(self.widget)
        self.exitButton.setObjectName(u"exitButton")

        self.horizontalLayout_4.addWidget(self.exitButton)

        self.drawArea = QLabel(self.centralwidget)
        self.drawArea.setObjectName(u"drawArea")
        self.drawArea.setGeometry(QRect(10, 60, 780, 530))
        sizePolicy.setHeightForWidth(self.drawArea.sizePolicy().hasHeightForWidth())
        self.drawArea.setSizePolicy(sizePolicy)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.clearButton.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
        self.switchButton.setText(QCoreApplication.translate("MainWindow", u"Switch", None))
        self.saveButton.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.exitButton.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.drawArea.setText("")
    # retranslateUi


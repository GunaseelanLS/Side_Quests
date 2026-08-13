from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import (
    QPainter,
    QPen,
    QPixmap,
    QShortcut,
    QKeySequence
)

from PySide6.QtCore import Qt, QPoint, QEvent

from ui_notes import Ui_MainWindow

import sys


class Window(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()

        self.setupUi(self)

        # Fullscreen
        self.showMaximized()

        # Screen size
        screen = QApplication.primaryScreen().availableGeometry()

        # Toolbar widget
        self.widget.setGeometry(
            10,
            10,
            screen.width() - 20,
            80
        )

        # Draw area
        self.drawArea.setGeometry(
            10,
            90,
            screen.width() - 20,
            screen.height() - 120
        )

        # Drawing state
        self.drawing = False
        self.last_point = QPoint()

        # Mode
        # True  -> Free movement
        # False -> Left click drawing
        self.free_mode = True

        # Initial mode text
        self.switchButton.setText(
            "Mode: Free Hand"
        )

        # Canvas
        self.canvas = QPixmap(
            self.drawArea.width(),
            self.drawArea.height()
        )

        self.canvas.fill(Qt.white)

        self.drawArea.setPixmap(self.canvas)

        # Buttons
        self.clearButton.clicked.connect(self.clear_canvas)
        self.saveButton.clicked.connect(self.save_canvas)
        self.exitButton.clicked.connect(self.close)

        # Switch button
        self.switchButton.clicked.connect(self.switch_mode)

        # Shortcuts
        self.clearButton.setShortcut("Ctrl+C")
        self.saveButton.setShortcut("Ctrl+S")
        self.exitButton.setShortcut("Ctrl+E")

        # Proper Ctrl+M shortcut
        self.modeShortcut = QShortcut(
            QKeySequence("Ctrl+M"),
            self
        )

        self.modeShortcut.activated.connect(
            self.switch_mode
        )

        # Mouse tracking
        self.drawArea.setMouseTracking(True)
        self.setMouseTracking(True)

        # Event filter
        self.drawArea.installEventFilter(self)

    # Resize handling
    def resizeEvent(self, event):

        screen = self.centralWidget().size()

        self.widget.setGeometry(
            10,
            10,
            screen.width() - 20,
            80
        )

        self.drawArea.setGeometry(
            10,
            90,
            screen.width() - 20,
            screen.height() - 110
        )

        super().resizeEvent(event)

    # Switch modes
    def switch_mode(self):

        self.free_mode = not self.free_mode

        self.last_point = QPoint()

        if self.free_mode:

            self.switchButton.setText(
                "Mode: Free Hand"
            )

        else:

            self.switchButton.setText(
                "Mode: Left Click"
            )

    # Event handling
    def eventFilter(self, source, event):

        if source == self.drawArea:

            # LEFT CLICK MODE
            if not self.free_mode:

                if event.type() == QEvent.MouseButtonPress:

                    if event.button() == Qt.LeftButton:

                        self.drawing = True

                        self.last_point = event.position().toPoint()

                elif event.type() == QEvent.MouseMove:

                    if self.drawing:

                        self.draw_line(
                            event.position().toPoint()
                        )

                elif event.type() == QEvent.MouseButtonRelease:

                    self.drawing = False

                    self.last_point = QPoint()

            # FREE MOVEMENT MODE
            else:

                # Reset on click
                if event.type() == QEvent.MouseButtonPress:

                    self.last_point = QPoint()

                # Draw without click
                elif event.type() == QEvent.MouseMove and not event.buttons():

                    current_point = event.position().toPoint()

                    if not self.last_point.isNull():

                        self.draw_line(current_point)

                    self.last_point = current_point

                # Reset after release
                elif event.type() == QEvent.MouseButtonRelease:

                    self.last_point = QPoint()

        return super().eventFilter(source, event)

    # Draw line
    def draw_line(self, current_point):

        pixmap = self.drawArea.pixmap()

        painter = QPainter(pixmap)

        pen = QPen(Qt.black, 3)
        pen.setCapStyle(Qt.RoundCap)

        painter.setPen(pen)

        painter.drawLine(
            self.last_point,
            current_point
        )

        painter.end()

        self.drawArea.setPixmap(pixmap)

        self.last_point = current_point

    # Clear canvas
    def clear_canvas(self):

        self.canvas.fill(Qt.white)

        self.drawArea.setPixmap(self.canvas)

        self.last_point = QPoint()

    # Save image
    def save_canvas(self):

        self.drawArea.pixmap().save("notes.png")

        print("Saved as notes.png")


app = QApplication(sys.argv)

window = Window()

window.show()

sys.exit(app.exec())
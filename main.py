from PyQt6.QtWidgets import QApplication, QWidget
from GUI import Ui_Form
from macro import *
from diary import *
from workout import *
from measurements import *


def main():

    application = QApplication([])

    window = QWidget()
    gui = Ui_Form()
    gui.setupUi(window)

    macro = Macro(gui)

    diary = Diary(gui)
    workout = Workout(gui)
    measurements = Measurements(gui)
    window.show()
    application.exec()


if __name__ == '__main__':
    main()
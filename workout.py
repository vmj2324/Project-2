from PyQt6.QtCore import QDateTime
from PyQt6.QtWidgets import *
from GUI import *
from pathlib import Path
import csv


class Workout:
    def __init__(self, gui: Ui_Form) -> None:
        super().__init__()
        """
        Records daily exercise, stretches and cardio. 
        """
        self.__gui = gui

        self.__gui.Save_Workout.clicked.connect(lambda: self.workout())
        self.__gui.date_time_workout.setDateTime(QDateTime.currentDateTime())
        self.__gui.message_workout.setWordWrap(True)



    def workout(self) -> None:
        """
        Records exercise, stretches, cardio and saves in a csv file.
        :return: None
        """
        try:
            time = self.__gui.date_time_workout.dateTime().toString("MM/dd/yyyy hh:mm AP")

            workout = self.__gui.Type_workout.currentText()
            exercise = self.__gui.Exercose_1_workout.text().lower().strip()
            reps = self.__gui.Reps_1_Workout.text().lower().strip()
            rest = self.__gui.Rest_1_Workout.text().lower().strip()

            stretch = self.__gui.Strech_textbox.text().lower().strip()
            sreps = self.__gui.Reps_6_Workout.text().lower().strip()
            srest = self.__gui.Rest_6_Workout.text().lower().strip()

            cardio= self.__gui.cardio_workout.text().lower().strip()
            ctime = self.__gui.carido_time_workout.text().lower().strip()


            if workout == "Select Workout":
                raise ValueError

            if not exercise:
                raise ValueError

            if not reps:
                raise ValueError

            if not rest:
                raise ValueError

            if not stretch:
                raise ValueError

            if not sreps:
                raise ValueError

            if not cardio:
                raise ValueError

            if not ctime:
                raise ValueError


            if not reps:
                raise ValueError



            workout_data = [time,exercise, reps, rest, stretch, sreps, srest, cardio, ctime,]
            with open('Workout_log.csv', 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(workout_data)


            self.__gui.message_workout.setText("Workout saved.")
            self.__gui.Type_workout.setCurrentIndex(0)
            self.__gui.Exercose_1_workout.clear()
            self.__gui.Reps_1_Workout.clear()
            self.__gui.Rest_1_Workout.clear()
            self.__gui.Strech_textbox.clear()
            self.__gui.Reps_6_Workout.clear()
            self.__gui.Rest_6_Workout.clear()
            self.__gui.cardio_workout.clear()
            self.__gui.carido_time_workout.clear()
            self.__gui.Exercose_1_workout.setFocus()

        except ValueError:
            self.__gui.message_workout.setStyleSheet("color: red;")
            self.__gui.message_workout.setText("Enter number(s) for Workout, Stretch, and/oor Cardio section.")
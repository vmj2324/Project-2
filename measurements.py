from PyQt6.QtCore import QDateTime
from PyQt6.QtWidgets import *
from GUI import *
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg


class Measurements:
    def __init__(self, gui: Ui_Form) -> None:
        super().__init__()
        """
        Records Body Measurements and display a line graph.
        """
        self.__gui = gui

        self.__gui.Measurement.clicked.connect(lambda: self.measurement_calculation())
        self.__gui.date_time_measurement.setDateTime(QDateTime.currentDateTime())

        self.__layout = QVBoxLayout(self.__gui.Line_measurement_chart)
        self.__fig, self.__ax = plt.subplots()
        self.__canvas = FigureCanvasQTAgg(self.__fig)
        self.__layout.addWidget(self.__canvas)

        self.line_graphic()

    def measurement_calculation(self) -> None:
        """
        Record and save body measurements.
        :return: None
        """
        try:
            time = self.__gui.date_time_measurement.dateTime().toString("MM/dd/yyyy hh:mm AP")
            neck = float(self.__gui.Neck_Measurements.text().lower().strip())
            l_upper_arm = float(self.__gui.L_Upper_Arm_Measurements.text().lower().strip())
            l_forearm = float(self.__gui.L_Forearm_Measurements.text().lower().strip())
            waist = float(self.__gui.Waist_Measurements_2.text().lower().strip())
            hip = float(self.__gui.Hip_Measurements_2.text().lower().strip())
            l_thigh = float(self.__gui.L_Thigh_Measurements.text().lower().strip())
            l_calf = float(self.__gui.L_Calf_Measurements_2.text().lower().strip())
            r_upper_arm = float(self.__gui.R_Upper_Arm_Measurements_2.text().lower().strip())
            r_forearm = float(self.__gui.R_Forearm_Measurements_2.text().lower().strip())
            r_thigh = float(self.__gui.R_Thigh_Measurements_2.text().lower().strip())
            r_calf = float(self.__gui.lR_Calf_Measurements_2.text().lower().strip())

            if neck < 0:
                raise ValueError

            if l_upper_arm < 0:
                raise ValueError

            if l_forearm < 0:
                raise ValueError

            if l_thigh < 0:
                raise ValueError

            if l_calf < 0:
                raise ValueError

            if r_upper_arm < 0:
                raise ValueError

            if r_forearm < 0:
                raise ValueError

            if r_thigh < 0:
                raise ValueError

            if waist < 0:
                raise ValueError

            if hip < 0:
                raise ValueError

            if r_calf < 0:
                raise ValueError

            body_measurements = [time, neck, l_upper_arm, l_forearm, waist, hip, l_thigh, l_calf,
                                 r_upper_arm, r_forearm, r_thigh, r_calf]

            with open('Measurements.csv', 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(body_measurements)

            self.line_graphic()

            self.__gui.messager_lable.setStyleSheet("color: white;")
            self.__gui.messager_lable.setText("Body measurements saved.")

        except ValueError:
            self.__gui.messager_lable.setStyleSheet("color: red;")
            self.__gui.messager_lable.setText("Please a for the neck, arms, forearms, thighs  and calves measurements.")

    def line_graphic(self) -> None:
        """
        Display all body measurements by date and time.
        :return: None
        """
        try:
            # Initialize lists for the graph
            dates = []
            neck_readings = []
            l_upper_arm_readings = []
            l_forearm_readings = []
            waist_readings = []
            hip_readings = []
            l_thigh_readings = []
            l_calf_readings = []
            r_upper_arm_readings = []
            r_forearm_readings = []
            r_thigh_readings = []
            r_calf_readings = []

            # Retrieve saved body measurements
            with open("Measurements.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    if len(row) >= 12:
                        try:
                            values = [float(val) for val in row[1:12]]
                        except ValueError:
                            continue

                        dates.append(row[0])
                        neck_readings.append(values[0])
                        l_upper_arm_readings.append(values[1])
                        l_forearm_readings.append(values[2])
                        waist_readings.append(values[3])
                        hip_readings.append(values[4])
                        l_thigh_readings.append(values[5])
                        l_calf_readings.append(values[6])
                        r_upper_arm_readings.append(values[7])
                        r_forearm_readings.append(values[8])
                        r_thigh_readings.append(values[9])
                        r_calf_readings.append(values[10])

            # Clear the previous graph
            self.__ax.clear()

            # Create the line graph
            self.__ax.plot(range(len(dates)), neck_readings,
                           marker="o", label="Neck")

            self.__ax.plot(range(len(dates)), l_upper_arm_readings,
                           marker="o", label="Left Upper Arm")

            self.__ax.plot(range(len(dates)), l_forearm_readings,
                           marker="o", label="Left Forearm")

            self.__ax.plot(range(len(dates)), waist_readings,
                           marker="o", label="Waist")

            self.__ax.plot(range(len(dates)), hip_readings,
                           marker="o", label="Hip")

            self.__ax.plot(range(len(dates)), l_thigh_readings,
                           marker="o", label="Left Thigh")

            self.__ax.plot(range(len(dates)), l_calf_readings,
                           marker="o", label="Left Calf")

            self.__ax.plot(range(len(dates)), r_upper_arm_readings,
                           marker="o", label="Right Upper Arm")

            self.__ax.plot(range(len(dates)), r_forearm_readings,
                           marker="o", label="Right Forearm")

            self.__ax.plot(range(len(dates)), r_thigh_readings,
                           marker="o", label="Right Thigh")

            self.__ax.plot(range(len(dates)), r_calf_readings,
                           marker="o", label="Right Calf")

            # Set the x-axis labels
            self.__ax.set_xticks(range(len(dates)))
            self.__ax.set_xticklabels(dates, rotation=45, ha="right")

            # Set the graph title and axis labels
            self.__ax.set_title("Body Measurements")
            self.__ax.set_xlabel("Date and Time")
            self.__ax.set_ylabel("Measurements")
            self.__ax.grid(True)

            # Display the names of each measurement
            self.__ax.legend(loc="center left",
                             bbox_to_anchor=(1, 0.5),
                             fontsize=7)

            # Display the updated graph
            self.__fig.tight_layout()
            self.__canvas.draw()

        except FileNotFoundError:
            return

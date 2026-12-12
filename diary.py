from datetime import datetime
from PyQt6.QtCore import Qt, QDateTime, QStringListModel
from PyQt6.QtWidgets import *
from PyQt6.QtWidgets import QCompleter
from GUI import *
import csv
import sys
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg


class Diary:
    def __init__(self, gui: Ui_Form) -> None:
        """
        Record and store blood sugar, daily meals,
        and GLP-1 doses in the database.
        :return: None
        """
        super().__init__()
        self.__gui = gui

        self.__gui.Blood_sugar_button.clicked.connect(lambda: self.blood_sugar())
        self.__gui.Food_Diary_button.clicked.connect(lambda: self.daily_meal())
        self.__gui.GLP_1_button.clicked.connect(lambda: self.glp_1_information())

        self.__gui.dateTimeEdit.setDateTime(QDateTime.currentDateTime())
        self.__gui.dateTimeEdit_2.setDateTime(QDateTime.currentDateTime())
        self.__gui.date_time_GLP1_diary.setDateTime(QDateTime.currentDateTime())

        self.__layout = QVBoxLayout(self.__gui.Blood_sugar_Line_chart)
        self.__fig, self.__ax = plt.subplots()
        self.__canvas = FigureCanvasQTAgg(self.__fig)
        self.__layout.addWidget(self.__canvas)
        self.line_graphic()

        self.__gui.Meal_info_Food_Diary_message.setWordWrap(True)
        self.__gui.Meal_info_Food_Diary_message.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        self.__gui.Bloodsugar_infor_Food_Diary_message.setWordWrap(True)
        self.__gui.Bloodsugar_infor_Food_Diary_message.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        self.__gui.Tab.currentChanged.connect(lambda: self.macro_countdown())
        self.foods = []

        with open("foodDatabase.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip the header row

            for row in reader:
                if len(row) > 2:
                    if row[2] not in self.foods:
                        self.foods.append(row[2])

        self.__model = QStringListModel(self.foods)
        self.__completer = QCompleter(self.__model)

        self.__completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)

        self.__gui.Food_Food_Diary.setCompleter(self.__completer)
        self.__completer.activated[str].connect(self.daily_meal)
        self.__gui.Food_Food_Diary.textEdited.connect(self.daily_meal)

        self.macro_countdown()

    def daily_meal(self, food: str | None = None) -> None:
        """
        Retrieve previously recorded food information,
        record and save daily meals and macros.
        :return: None
        """

        # Search for previously recorded food
        if food is not None:
            food = food.lower().strip()
            matching_row = None

            with open("foodDatabase.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    if len(row) >= 8:
                        if row[2].lower().strip() == food:
                            matching_row = row

            if matching_row is not None:
                self.__gui.Calories_Food_Diary.setText(matching_row[3])
                self.__gui.Protein_Food_Diary.setText(matching_row[4])
                self.__gui.Carbohydrates_Food_Diary.setText(matching_row[5])
                self.__gui.Fat_Food_Diary.setText(matching_row[6])
                self.__gui.Food_Portion_Food_Diary.setText(matching_row[7])
            else:
                self.__gui.Calories_Food_Diary.clear()
                self.__gui.Protein_Food_Diary.clear()
                self.__gui.Carbohydrates_Food_Diary.clear()
                self.__gui.Fat_Food_Diary.clear()
                self.__gui.Food_Portion_Food_Diary.clear()

            return

        try:

            meal_combobox = self.__gui.Meal_Daily_Meals_Food_Diary.currentText()
            food = self.__gui.Food_Food_Diary.text().lower().strip()
            calories = int(self.__gui.Calories_Food_Diary.text().lower().strip())
            protein = int(self.__gui.Protein_Food_Diary.text().lower().strip())
            fat = int(self.__gui.Fat_Food_Diary.text().lower().strip())
            carbohydrates = int(self.__gui.Carbohydrates_Food_Diary.text().lower().strip())
            portion = self.__gui.Food_Portion_Food_Diary.text().lower().strip()
            time = self.__gui.dateTimeEdit_2.dateTime().toString("MM/dd/yyyy hh:mm AP")

            if not meal_combobox:
                raise ValueError

            if not food:
                raise ValueError

            if not portion:
                raise ValueError

            if carbohydrates < 0:
                raise ValueError

            if calories < 0:
                raise ValueError

            if protein < 0:
                raise ValueError

            if fat < 0:
                raise ValueError

            macros = [time, meal_combobox, food, calories,
                      protein, carbohydrates, fat, portion]

            with open("foodDatabase.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(macros)

            if food not in self.foods:
                self.foods.append(food)
                self.__model.setStringList(self.foods)

            self.__gui.Food_Food_Diary.clear()
            self.__gui.Calories_Food_Diary.clear()
            self.__gui.Protein_Food_Diary.clear()
            self.__gui.Fat_Food_Diary.clear()
            self.__gui.Carbohydrates_Food_Diary.clear()
            self.__gui.Food_Portion_Food_Diary.clear()

            self.__gui.Meal_info_Food_Diary_message.setText(
                f"Date/Time: {time}\n"
                f"Meal: {meal_combobox}\n"
                f"Food: {food.title()}\n"
                f"Calories: {calories}\n"
                f"Protein: {protein} g\n"
                f"Carbohydrates: {carbohydrates} g\n"
                f"Fat: {fat} g\n"
                f"Serving: {portion}"
            )

            self.macro_countdown()

        except ValueError:
            self.__gui.Meal_info_Food_Diary_message.setStyleSheet("color: red;")
            self.__gui.Meal_info_Food_Diary_message.setText("Enter a number(s) food, protein, fat, "
                                                            "carbohydrate, and/or portion.")

    def blood_sugar(self) -> None:
        """
        Records blood sugar.
        :return: None
        """

        date_time = self.__gui.dateTimeEdit.dateTime().toString("MM/dd/yyyy hh:mm AP")
        blood_sugar = self.__gui.Bloodsugar_Food_Diary.text().lower().strip()
        meals = self.__gui.Tipe_Meal_Food_Diary.currentText()
        before_meal = self.__gui.Before_Meal_Food_Diary_radiobox.isChecked()
        after_meal = self.__gui.After_Meal_Food_Diary_radiobox.isChecked()
        morning = self.__gui.Morning_Food_Diary_radiobox.isChecked()
        afternoon = self.__gui.Afternoon_Food_Diary_radiobox.isChecked()
        evening = self.__gui.Evening_Food_Diary_radiobox.isChecked()

        try:

            before = ""
            after = ""
            mor = ""
            aft = ""
            eve = ""
            before_or_after = ""
            mealtime = ""
            reading = []

            if not before_meal and not after_meal:
                raise ValueError

            if not morning and not afternoon and not evening:
                raise ValueError

            if not meals:
                raise ValueError

            blood_sugar = float(blood_sugar)

            if blood_sugar <= 0:
                raise ValueError

            if before_meal is True:
                before = "Yes"
                before_or_after = "Before Meal"
            else:
                before = "No"

            if after_meal is True:
                after = "Yes"
                before_or_after = "After Meal"
            else:
                after = "No"

            if morning is True:
                mor = "Yes"
                mealtime = "Morning Time"
            else:
                mor = "No"

            if afternoon is True:
                aft = "Yes"
                mealtime = "Afternoon Time"
            else:
                aft = "No"

            if evening is True:
                eve = "Yes"
                mealtime = "Evening Time"
            else:
                eve = "No"

            reading = [date_time, blood_sugar, meals, before, after, mor, aft, eve]

            with open("BloodSugar.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(reading)

            self.__gui.Bloodsugar_infor_Food_Diary_message.setText(
                f"Time you took your blood sugar is {date_time}.\n"
                f"Your blood sugar is {blood_sugar}.\n"
                f"Your meal is {meals}.\n"
                f"You took your blood sugar {before_or_after},\n"
                f"at {mealtime}"
            )

            self.__gui.Bloodsugar_Food_Diary.clear()

            self.line_graphic()

        except ValueError:
            self.__gui.Bloodsugar_infor_Food_Diary_message.setStyleSheet("color: yellow;")
            self.__gui.Bloodsugar_infor_Food_Diary_message.setText("Please enter a number for the "
                                                                   "blood sugar measurement.")

    def glp_1_information(self) -> None:
        """
        Record the GLP-1 medication name, dosage, and
        the day of the week and time the medication was taken.
        :return: None
        """

        try:

            glp_name = self.__gui.glp1_types_food_diary.currentText()
            dosage = self.__gui.GLP1_Dosage_Food_Diary.currentText()
            day_of_the_week = self.__gui.comboBox.currentText()
            time = self.__gui.date_time_GLP1_diary.dateTime().toString("MM/dd/yyyy hh:mm AP")
            glp = []

            if glp_name == "Select GLP-1":
                raise ValueError

            if dosage == "Select Dosage":
                raise ValueError

            if day_of_the_week == "Select Day":
                raise ValueError

            glp = [glp_name, dosage, day_of_the_week, time]

            with open("GLP-1.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(glp)

        except ValueError:
            self.__gui.glp1_message.setStyleSheet("color: purple;")
            self.__gui.glp1_message.setText("Pick a GLP-1, dosage, and/or day of the week.")

    def macro_countdown(self) -> None:
        """
        Retrieve the current macro targets and subtract
        today's recorded meals to display the remaining macros.
        :return: None
        """

        try:

            today = datetime.now().date()

            # Retrieve the saved macro targets
            with open("diet.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                rows = list(reader)

            if not rows:
                return

            if not rows:
                return

            # Retrieve the most recently saved macro targets
            last_row = rows[-1]

            calories = float(last_row[1])
            protein = float(last_row[2])
            carbohydrates = float(last_row[3])
            fat = float(last_row[4])

            # Read previously recorded meals
            with open("foodDatabase.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)  # Skip the header row

                for row in reader:
                    if len(row) >= 8:
                        meal_date = datetime.strptime(row[0].split()[0], "%m/%d/%Y").date()

                        # Subtract meals recorded today
                        if meal_date == today:
                            calories -= float(row[3])
                            protein -= float(row[4])
                            carbohydrates -= float(row[5])
                            fat -= float(row[6])

            # Display remaining macros
            self.__gui.Total_Calories_Diet_macro_2.setText(f"{calories:.0f}")
            self.__gui.Total_Protein_Diet_macro_2.setText(f"{protein:.0f}")
            self.__gui.Carbohydrates_Total_Diet_macro_2.setText(f"{carbohydrates:.0f}")
            self.__gui.Fat_total_Diet_macro_2.setText(f"{fat:.0f}")

        except FileNotFoundError:
            self.__gui.Meal_info_Food_Diary_message.setStyleSheet("color: orange;")
            self.__gui.Meal_info_Food_Diary_message.setText("No macro targets found. Please calculate your macros "
                                                            "in the Diet Macro Calculator tab first.")

    def line_graphic(self) -> None:
        """
        Display blood sugar readings by date, time,
        and whether the reading was taken before or after a meal.
        :return: None
        """

        try:
            # Initialize lists for the graph
            dates = []
            blood_sugar_readings = []

            # Retrieve saved blood sugar readings
            with open("BloodSugar.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)

                for row in reader:
                    if len(row) >= 8:

                        date_time = row[0]
                        blood_sugar = float(row[1])

                        # Determine before or after a meal
                        if row[3] == "Yes":
                            meal_status = "Before Meal"

                        elif row[4] == "Yes":
                            meal_status = "After Meal"

                        else:
                            meal_status = ""

                        # Add information to the lists
                        dates.append(f"{date_time}\n{meal_status}")

                        blood_sugar_readings.append(blood_sugar)

            # Clear the previous graph
            self.__ax.clear()

            # Create the line graph
            self.__ax.plot(
                range(len(blood_sugar_readings)), blood_sugar_readings, marker="o")

            # Set the x-axis labels
            self.__ax.set_xticks(range(len(dates)))

            # Set the graph title and axis labels
            self.__ax.set_title("Blood Sugar Readings")
            self.__ax.set_xlabel("Date and Time")
            self.__ax.set_ylabel("Blood Sugar")
            self.__ax.grid(True)

            # Display the updated graph
            self.__fig.tight_layout()
            self.__canvas.draw()

        except FileNotFoundError:
            self.__gui.Bloodsugar_infor_Food_Diary_message.setText(
                "No blood sugar readings recorded.")
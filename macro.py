from PyQt6.QtWidgets import *
from GUI import *
import csv
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from datetime import datetime


class Macro:
    def __init__(self, gui: Ui_Form):
        super().__init__()
        """
        Provide BMR, TDEE, BMI, and macronutrient calculations for the Diet Macro Calculator.
        """

        self.__gui = gui

        self.__gui.Enter_Diety_Cal.clicked.connect(lambda: self.calulator())

        self.__gui.Weight_goal_button.clicked.connect(lambda: self.show_weight_goal())

        self.__gui.wgoal_combobox.currentTextChanged.connect(lambda: self.show_weight_goal())
        self.__gui.Enter_Diety_Cal.hide()

        self.__layout = QVBoxLayout(self.__gui.Pie_chart)
        self.__gui.BMI__Diet_Macro.hide()
        self.__gui.Total_Calories_Diet_macro.hide()
        self.__gui.Total_Protein_Diet_macro.hide()
        self.__gui.Carbohydrates_Total_Diet_macro.hide()
        self.__gui.Fat_total_Diet_macro.hide()
        self.__gui.ltdee_Diet_Macro.hide()
        self.__gui.Status_Diet_Macro.hide()
        self.__gui.Pie_chart.hide()
        self.__gui.deficit_maintenance_surplus_lable.hide()
        self.__gui.calculations_groupbox.hide()
        self.__gui.macro_groupbox.hide()
        self.__gui.weigh_goal_label.hide()
        self.__gui.wgoal_combobox.hide()
        self.__gui.label_9.hide()
        self.__gui.label_10.hide()
        self.__gui.label_11.hide()
        self.__gui.label_12.hide()
        self.__gui.BMI.hide()
        self.__gui.tdee.hide()
        self.__gui.label_16.hide()
        self.__gui.date_time_Diary_2.setDateTime(datetime.now())
        self.__gui.cal_def_sup_textbox.hide()

    def calulator(self) -> None:
        """
        Calculate the user's daily nutritional requirements.

        Convert pounds to kilograms and inches to centimeters when
        necessary. Calculate BMR using the Mifflin-St Jeor equation,
        then calculate TDEE, daily calories, protein, carbohydrates,
        and fat.

        :return: None
        """

        calories = 0
        fat = 0
        carbohydrate = 0
        protein = 0
        bmr = 0
        bmi = 0
        status = ""
        lbs_to_kg = 0
        in_to_cm = 0
        bmr = 0
        bmi = 0
        tdee = 0

        try:

            age_textbox = float(self.__gui.Age_diet_cal.text().lower().strip())
            weight_textbox = float(self.__gui.Weight_Diet_cal.text().lower().strip())
            height_textbox = self.__gui.Height_Diet_Cal.text().strip()
            activity_level_combobox = self.__gui.Activity_Level_Diet_Cal.currentText()
            gender_combobox = self.__gui.Gender_diet_cal.currentText()

            lbs_inches_radiobutton = self.__gui.Lbs_Inches_Diet_macro.isChecked()
            kg_cm_radiobutton = self.__gui.Kg_cm_Diet_macro.isChecked()
            date_time_edit = self.__gui.date_time_Diary_2.dateTime().toString("MM/dd/yyyy hh:mm AP")

            macros = []

            if lbs_inches_radiobutton:
                feet, inches = height_textbox.split("'")
                feet = float(feet)
                inches = float(inches)

                if feet < 0 or inches < 0 or inches >= 12:
                    raise ValueError

                height_textbox = ((feet * 12) + inches) * 2.54

            elif kg_cm_radiobutton:
                height_textbox = float(height_textbox)

            else:
                raise ValueError

            if age_textbox <= 0 or weight_textbox <= 0 or height_textbox <= 0:
                raise ValueError

            if not lbs_inches_radiobutton and not kg_cm_radiobutton:
                raise ValueError

            if gender_combobox == "Select Gender":
                raise ValueError

            if activity_level_combobox == "Select Activity Level":
                raise ValueError

            if kg_cm_radiobutton:
                if gender_combobox == "Male":
                    bmr = (10 * weight_textbox) + (6.25 * height_textbox) - (5 * age_textbox) + 5
                    bmi = weight_textbox / ((height_textbox / 100) ** 2)
                elif gender_combobox == "Female":
                    bmr = (10 * weight_textbox) + (6.25 * height_textbox) - (5 * age_textbox) - 161
                    bmi = weight_textbox / ((height_textbox / 100) ** 2)

            elif lbs_inches_radiobutton:
                if gender_combobox == "Male":
                    lbs_to_kg = float(weight_textbox * 0.45359237)
                    bmr = (10 * lbs_to_kg) + (6.25 * height_textbox) - (5 * age_textbox) + 5
                    bmi = lbs_to_kg / ((height_textbox / 100) ** 2)

                elif gender_combobox == "Female":
                    lbs_to_kg = float(weight_textbox * 0.45359237)
                    bmr = (10 * lbs_to_kg) + (6.25 * height_textbox) - (5 * age_textbox) - 161
                    bmi = lbs_to_kg / ((height_textbox / 100) ** 2)

            if activity_level_combobox == "Sedentary":
                tdee = round((bmr * 1.2), 2)
            elif activity_level_combobox == "Lightly active":
                tdee = round((bmr * 1.375), 2)
            elif activity_level_combobox == "Moderately active":
                tdee = round((bmr * 1.55), 2)
            elif activity_level_combobox == "Very active":
                tdee = round((bmr * 1.725), 2)
            elif activity_level_combobox == "Extremely active":
                tdee = round((bmr * 1.9), 2)

            result = self.status_calulator(tdee, bmi)

            if result is None:
                return

            calories, protein, carbohydrate, fat, status, protein_percentage, carb_percentage, fat_percentage = result

            if self.__layout.count() == 0:
                labels = 'Protein', 'Carbohydrates', 'Fat'
                sizes = [protein_percentage, carb_percentage, fat_percentage]

                fig, ax = plt.subplots()

                ax.pie(sizes, labels=labels, autopct='%1.1f%%', colors=['olivedrab', 'rosybrown', 'gray'])

                canvas = FigureCanvasQTAgg(fig)
                self.__layout.addWidget(canvas)
                canvas.draw()

            self.__gui.Pie_chart.show()

            self.__gui.BMI__Diet_Macro.show()
            self.__gui.BMI__Diet_Macro.setText(f"{bmi:.0f}")
            self.__gui.Total_Calories_Diet_macro.show()
            self.__gui.Total_Calories_Diet_macro.setText(f"{calories:.0f}")
            self.__gui.Total_Protein_Diet_macro.show()
            self.__gui.Total_Protein_Diet_macro.setText(f"{protein:.2f}")
            self.__gui.Carbohydrates_Total_Diet_macro.show()
            self.__gui.Carbohydrates_Total_Diet_macro.setText(f"{carbohydrate:.0f}")
            self.__gui.Fat_total_Diet_macro.show()
            self.__gui.Fat_total_Diet_macro.setText(f"{fat:.0f}")
            self.__gui.ltdee_Diet_Macro.show()
            self.__gui.ltdee_Diet_Macro.setText(f"{tdee:.0f}")
            self.__gui.Status_Diet_Macro.show()
            self.__gui.Status_Diet_Macro.setText(status)
            self.__gui.deficit_maintenance_surplus_lable.show()
            self.__gui.calculations_groupbox.show()
            self.__gui.macro_groupbox.show()

            self.__gui.label_9.show()
            self.__gui.label_10.show()
            self.__gui.label_11.show()
            self.__gui.label_12.show()
            self.__gui.BMI.show()
            self.__gui.tdee.show()
            self.__gui.label_16.show()

            macros = [date_time_edit, f"{calories:.2f}", protein, carbohydrate, fat, bmi, tdee, status]
            with open('diet.csv', 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(macros)

            self.__gui.message_macor_calc.clear()
            self.__gui.Age_diet_cal.clear()
            self.__gui.Weight_Diet_cal.clear()
            self.__gui.Height_Diet_Cal.clear()
            self.__gui.Age_diet_cal.setFocus()

        except ValueError:
            self.__gui.message_macor_calc.setStyleSheet("color: red;")
            self.__gui.message_macor_calc.setText("A number must be enter for: age, weight, and height.")

    def show_weight_goal(self) -> None:
        """
        Display the weight goal selections.
        """

        self.__gui.weigh_goal_label.show()
        self.__gui.wgoal_combobox.show()

        wgoal_combobox = self.__gui.wgoal_combobox.currentText()

        if wgoal_combobox == "Moderate deficit" or wgoal_combobox == "Aggressive deficit":
            self.__gui.deficit_maintenance_surplus_lable.setText("Calorie deficit")

        elif wgoal_combobox == "Lean bulk" or wgoal_combobox == "Standard bulk":
            self.__gui.deficit_maintenance_surplus_lable.setText("Calorie surplus")

        elif wgoal_combobox == "Maintain weight":
            self.__gui.deficit_maintenance_surplus_lable.setText("Calorie surplus or deficit")

        else:
            self.__gui.deficit_maintenance_surplus_lable.hide()
            self.__gui.cal_def_sup_textbox.hide()
            self.__gui.Enter_Diety_Cal.hide()
            return

        self.__gui.deficit_maintenance_surplus_lable.show()
        self.__gui.cal_def_sup_textbox.show()
        self.__gui.Enter_Diety_Cal.show()

    def status_calulator(self, tdee, bmi):
        try:
            wgoal_combobox = self.__gui.wgoal_combobox.currentText()
            goal_combobox = self.__gui.Goal_Diet_Cal.currentText()

            if goal_combobox == "Weight loss":

                calorie_sup_def_textbox = float(self.__gui.cal_def_sup_textbox.text().strip())

                if wgoal_combobox == "Moderate deficit":
                    if calorie_sup_def_textbox != 500:
                        raise ValueError

                    calories = tdee - calorie_sup_def_textbox

                elif wgoal_combobox == "Aggressive deficit":
                    if calorie_sup_def_textbox < 750 or calorie_sup_def_textbox > 1000:
                        raise ValueError

                    calories = tdee - calorie_sup_def_textbox

                else:
                    raise ValueError


            elif goal_combobox == "Maintain weight" and wgoal_combobox == "Maintain weight":

                calorie_sup_def_textbox = float(self.__gui.cal_def_sup_textbox.text().strip())

                if calorie_sup_def_textbox != 0:
                    if abs(calorie_sup_def_textbox) < 100 or abs(calorie_sup_def_textbox) > 200:
                        raise ValueError

                calories = tdee + calorie_sup_def_textbox

            elif goal_combobox == "Weight gain":

                calorie_sup_def_textbox = float(self.__gui.cal_def_sup_textbox.text().strip())

                if wgoal_combobox == "Lean bulk":
                    if calorie_sup_def_textbox < 200 or calorie_sup_def_textbox > 300:
                        raise ValueError

                    calories = tdee + calorie_sup_def_textbox

                elif wgoal_combobox == "Standard bulk":
                    if calorie_sup_def_textbox < 200 or calorie_sup_def_textbox > 300:
                        raise ValueError

                    calories = tdee + calorie_sup_def_textbox



                else:
                    raise ValueError

            else:
                raise ValueError

            if calories <= 0:
                raise ValueError

            if bmi < 18.5:
                status = "Underweight"
                self.__gui.Status_Diet_Macro.setText(status)
            elif bmi < 25:
                status = "Healthy Weight"
                self.__gui.Status_Diet_Macro.setText(status)
            elif bmi < 30:
                status = "Overweight"
                self.__gui.Status_Diet_Macro.setText(status)
            elif bmi < 35:
                status = "Class 1 Obesity"
                self.__gui.Status_Diet_Macro.setText(status)
            elif bmi < 40:
                status = "Class 2 Obesity"
                self.__gui.Status_Diet_Macro.setText(status)
            else:
                status = "Class 3 Obesity (Severe Obesity)"
                self.__gui.Status_Diet_Macro.setText(status)

            protein_percentage = 0.25
            carb_percentage = 0.45
            fat_percentage = 0.30

            protein = round(((calories * protein_percentage) / 4), 2)

            carbohydrate = round(((calories * carb_percentage) / 4), 2)

            fat = round(((calories * fat_percentage) / 9), 2)

            self.__gui.BMI__Diet_Macro.setText(f"{bmi:.2f}")
            self.__gui.ltdee_Diet_Macro.setText(f"{tdee:.2f}")
            self.__gui.Total_Protein_Diet_macro.setText(f"{protein:.2f}")
            self.__gui.Total_Calories_Diet_macro.setText(f"{calories:.2f}")
            self.__gui.Carbohydrates_Total_Diet_macro.setText(f"{carbohydrate:.2f}")

            return calories, protein, carbohydrate, fat, status, protein_percentage, carb_percentage, fat_percentage

        except ValueError:
            self.__gui.message_macor_calc.setStyleSheet("color: yellow;")
            self.__gui.message_macor_calc.setText("Enter number for the calorie adjustment.")
            return None


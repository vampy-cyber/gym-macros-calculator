print("=====================================")
print(" macros calculator for gym ")
print("=====================================")


weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in cm: "))
age = int(input("Enter your age: ").strip())
# ====================================================================
print("Choose your activity level:")
print("1. Sedentary (little or no exercise)")
print("2. Lightly active (light exercise/sports 1-3 days/week)")
print("3. Moderately active (moderate exercise/sports 3-5 days/week)")
print("4. Very active (hard exercise/sports 6-7 days a week)")
print("5. Extremely active (very hard exercise/sports & physical job or 2x training)")
activity_level = int(input("Enter the number corresponding to your activity level (1-5): "))
# ====================================================================
bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5  # BMR for men

if activity_level == 1:
    tdee = bmr * 1.2
elif activity_level == 2:
    tdee = bmr * 1.375
elif activity_level == 3:
    tdee = bmr * 1.55
elif activity_level == 4:
    tdee = bmr * 1.725
elif activity_level == 5:
    tdee = bmr * 1.9
else:
    print("Invalid activity level. Using 'Lightly active'.")
    tdee = bmr * 1.375

# ======================================================================
print("What's your goal?")
print("1. Cutting (lose weight)")
print("2. Bulking (gain weight)")
print("3. Maintain weight")

goal = int(input("Enter the number corresponding to your goal (1-3): "))

if goal == 1:
    calories = tdee - 500
    protein = weight * 2.2
    fat = weight * 0.8
elif goal == 2:
    calories = tdee + 400
    protein = weight * 2.0
    fat = weight * 1.0
else:
    if goal != 3:
        print("Invalid goal. Using 'Maintain weight'.")
    calories = tdee
    protein = weight * 2.0
    fat = weight * 0.9

remaining_calories = calories - (protein * 4 + fat * 9)
carbs = remaining_calories / 4

# ======================================================================
print("\nYour daily macronutrient targets are:")
print(f"Calories: {calories:.2f} kcal")
print(f"Protein: {protein:.2f} grams")
print(f"Fat: {fat:.2f} grams")
print(f"Carbs: {carbs:.2f} grams")
print("=====================================")
print("Thank you for using the macros calculator for gym!")
print("=====================================")

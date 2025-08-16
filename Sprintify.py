import tkinter as tk
from tkinter import messagebox
import json

USER_DATA_FILE = "user_data.json"

def save_user_data(data, username):
    all_data = load_all_user_data()
    all_data[username] = data
    with open(USER_DATA_FILE, "w") as f:
        json.dump(all_data, f)

def load_all_user_data():
    try:
        with open(USER_DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def calculate_bmi(weight, height):
    try:
        weight = float(weight)
        height = float(height) / 100
        bmi = weight / (height ** 2)
        if bmi<=0 or bmi >=50:
            return None
        return round(bmi, 2)
    except ValueError:
        return None

def recommend_exercises(goal,age):
    if age <= 30:
        if goal == "Lose Weight":
            return ["Running", "HIIT", "Swimming", "Kickboxing"]
        elif goal == "Build Muscle":
            return ["Weightlifting", "Bodyweight Exercises", "Squats", "Deadlifts"]
        elif goal == "Improve Endurance":
            return ["Long-distance Running", "Cycling", "Rowing", "Swimming"]
    
    elif 31 <= age <= 50:
        if goal == "Lose Weight":
            return ["Brisk Walking", "Running", "Cycling", "Circuit Training"]
        elif goal == "Build Muscle":
            return ["Strength Training", "Pilates", "Resistance Bands"]
        elif goal == "Improve Endurance":
            return ["Hiking", "Cycling", "Swimming", "Low-Impact Aerobics"]
        
    else:  
        if goal == "Lose Weight":
            return ["Walking","Chair Yoga", "Balance Exercises","Meditation"]
        elif goal == "Build Muscle":
            return ["Light Resistance Training", "Chair-Based Exercises", "Leg Raises"]
        elif goal == "Improve Endurance":
            return ["Water Exercises", "Walking", "Tai Chi", "Chair-Based Exercises"]

    return []

def recommend_diet(goal, age, veg):
    if age < 18:
        if veg:
            return "Young individuals need a balanced diet: include milk, paneer, lentils, nuts, and fresh fruits."
        else:
            return "Young individuals need proteins and fats: include eggs, chicken, fish, and dairy products."
    elif 18 <= age < 40:
        if veg:
            if goal == "Lose Weight":
                return "Low-calorie diet: vegetables, legumes, quinoa, and avoid processed carbs."
            elif goal == "Build Muscle":
                return "High protein: tofu, paneer, nuts, seeds, and whole grains."
            elif goal == "Improve Endurance":
                return "Carbs and protein: brown rice, oats, and lentils."
        else:
            if goal == "Lose Weight":
                return "Lean proteins: fish, chicken, eggs, and lots of vegetables."
            elif goal == "Build Muscle":
                return "High-protein: eggs, chicken, turkey, and fatty fish like salmon."
            elif goal == "Improve Endurance":
                return "Complex carbs: sweet potatoes, lean meat, and green vegetables."
    elif age >= 40:
        if veg:
            if goal == "Lose Weight":
                return "Fiber-rich diet: leafy greens, whole grains, and avoid fried food."
            elif goal == "Build Muscle":
                return "Light protein: tofu, beans, sprouts, and low-fat dairy."
            elif goal == "Improve Endurance":
                return "Antioxidants: berries, nuts, whole grains, and lentils."
        else:
            if goal == "Lose Weight":
                return "Focus on lean meat and lots of fiber: fish, chicken, and vegetables."
            elif goal == "Build Muscle":
                return "Moderate protein: fish, chicken, eggs, and legumes."
            elif goal == "Improve Endurance":
                return "Healthy fats and carbs: fish, nuts, and oats."

    return "No specific recommendation. Ensure a balanced diet with regular exercise."

def create_profile():
    global user_data
    username = name_entry.get()
    age=age_entry.get()
    vegetarian=veg_var.get()
    if not username:
        messagebox.showerror("Error", "Please enter a valid username.")
        return
    try:
        age = int(age)
        if age <=0 or age>100:
            raise ValueError("Error", "Please enter a valid age.") 
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid age.")
        return

    weight = weight_entry.get()
    height = height_entry.get()
    goal=goal_var.get()
    try:
        weight = float(weight)
        if weight <= 0:
            raise ValueError("Weight must be a positive number.")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for weight.")
        return
    try:
        height = float(height)  
        if height <= 0:
            raise ValueError("Height must be a positive number.")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for height.")
        return
    user_data = {
        "name": username,
        "age": age,
        "weight": weight,
        "height": height,
        "goal": goal_var.get(),
        "veg":veg_var.get(),
    }
    save_user_data(user_data, username)
    bmi = calculate_bmi(user_data["weight"], user_data["height"])
    if bmi:
        if bmi>=50:
            bmi_label.config(text="Invalid BMI data. Please check your inputs.")
        elif bmi<=18.5:
            bmi_label.config(text=f"Underweight BMI: {bmi}")
        elif 18.5<bmi<=24.9:
            bmi_label.config(text=f"Healthy BMI: {bmi}")
        elif 25<= bmi<=29.9:
            bmi_label.config(text=f"Overweight BMI: {bmi}")   
        else:
            bmi_label.config(text=f"Obese BMI: {bmi}")    
        
    else:
        bmi_label.config(text="Invalid BMI data")
    exercise_recommendations = recommend_exercises(user_data["goal"],age)
    diet_recommendations = recommend_diet(user_data["goal"],user_data["age"],user_data["veg"])
    recommendations_label.config(text=f"Recommended Exercises: {', '.join(exercise_recommendations)}\nRecommended Diet: {diet_recommendations}")
    messagebox.showinfo("Profile Created", "Your profile has been created successfully!")
    profile_window.destroy()

def log_workout():
    global workout_data
    if not user_data:
        messagebox.showerror("Error", "Please create a profile before logging a workout.")
        return
    sets=sets_entry.get()
    reps=reps_entry.get()
    weight=weight_entry_workout.get()
    exercise=exercise_entry.get()
   
    try:
        sets = int(sets)
        if sets<0:
            raise ValueError("Sets must be a positive number.")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid sets.")
        return
    try:
        reps = int(reps)
        if reps<0:
            raise ValueError("Reps must be a positive number.")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid sets.")
        return
    
    try:
        weight = float(weight)
        if weight < 0:
            raise ValueError("Weight must be a positive number.")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for weight.")
        return

    workout = {
        "exercise": exercise,
        "sets": sets,
        "reps": reps,
        "weight": weight,
    }
    workout_data.append(workout)
    messagebox.showinfo("Workout Logged", "Your workout has been logged successfully!")
    workout_window.destroy()

def display_profile():
    if user_data:
         profile_text = f"""
        Name: {user_data['name']}
        Age: {user_data['age']}
        Weight: {user_data['weight']}
        Height: {user_data['height']}
        Goal: {user_data['goal']}
        Vegetarian: {user_data['veg']}"""
         profile_label.config(text=profile_text)
    else:
        messagebox.showwarning("No profile","Please create a profile first")
def display_workouts():
    if not current_profile:
        messagebox.showerror("Error", "Please create a profile before viewing workouts.")
        return
    workouts_window = tk.Toplevel(root)
    workouts_window.title("Workouts Log")
    workouts_label = tk.Label(workouts_window, text="Logged Workouts:", font=("Helvetica", 14))
    workouts_label.pack(pady=10)
    for i, workout in enumerate(workout_data):
        workout_label = tk.Label(workouts_window, text=f"{i + 1}. Exercise: {workout['exercise']}, Sets: {workout['sets']}, Reps: {workout['reps']}, Weight: {workout['weight']}", font=("Helvetica", 12))
        workout_label.pack(pady=5)

def switch_profile_window():
    global profile_selector, switch_profile_window
    switch_profile_window = tk.Toplevel(root)
    switch_profile_window.title("Switch Profile")
    switch_profile_window.geometry("350x150")
    switch_profile_window.config(bg="#f4f4f9")
    all_profiles = load_all_user_data()
    if not all_profiles:
        messagebox.showerror("Error", "No profiles available.")
        return
    profiles = list(all_profiles.keys())
    profile_selector = tk.StringVar()
    profile_selector.set(profiles[0])
    profile_dropdown = tk.OptionMenu(switch_profile_window, profile_selector, *profiles)
    profile_dropdown.config(font=("Helvetica", 12))
    profile_dropdown.pack(pady=15)
    tk.Button(switch_profile_window, text="Switch Profile", command=switch_profile, font=("Helvetica", 12), bg="#4CAF50", fg="white", relief="flat", padx=20, pady=10).pack(pady=15)

def switch_profile():
    global current_profile
    selected_profile = profile_selector.get()
    current_profile = selected_profile
    user_data = load_all_user_data().get(selected_profile)
    if user_data:
        profile_label.config(text=f"Name: {user_data['name']}\nAge: {user_data['age']}\nWeight: {user_data['weight']}\nHeight: {user_data['height']}\nGoal: {user_data['goal']}")
        bmi = calculate_bmi(user_data["weight"], user_data["height"])
        if bmi:
            if bmi>=50:
             bmi_label.config(text="Invalid BMI data. Please check your inputs.")
            elif bmi<=18.5:
             bmi_label.config(text=f"Underweight BMI: {bmi}")
            elif 18.5<bmi<=24.9:
             bmi_label.config(text=f"Healthy BMI: {bmi}")
            elif 25<= bmi<=29.9:
             bmi_label.config(text=f"Overweight BMI: {bmi}")   
            else:
             bmi_label.config(text=f"Obese BMI: {bmi}")    
        
        else:
            bmi_label.config(text="Invalid BMI data")
        exercise_recommendations = recommend_exercises(user_data["goal"],user_data["age"])
        diet_recommendations = recommend_diet(user_data["goal"],user_data["age"],user_data["veg"])
        recommendations_label.config(text=f"Recommended Exercises: {', '.join(exercise_recommendations)}\nRecommended Diet: {diet_recommendations}")
        switch_profile_window.destroy()
    else:
        messagebox.showerror("Error", "Profile not found!")

root = tk.Tk()
root.title("Personalized Workout Tracker")
root.geometry("400x600")
root.config(bg="#f4f4f9")

user_data = None
create_profile_button = tk.Button(root, text="Create Profile", command=lambda: create_profile_window(), font=("Helvetica", 12), bg="#4CAF50", fg="white", relief="flat", padx=20, pady=10)
create_profile_button.pack(pady=15)

switch_profile_button = tk.Button(root, text="Switch Profile", command=switch_profile_window, font=("Helvetica", 12), bg="#FF9800", fg="white", relief="flat", padx=20, pady=10)
switch_profile_button.pack(pady=10)

view_profile_button = tk.Button(root, text="View Profile", command=display_profile, font=("Helvetica", 12), bg="#2196F3", fg="white", relief="flat", padx=20, pady=10)
view_profile_button.pack(pady=10)

log_workout_button = tk.Button(root, text="Log Workout", command=lambda: log_workout_window(), font=("Helvetica", 12), bg="#FF5722", fg="white", relief="flat", padx=20, pady=10)
log_workout_button.pack(pady=10)

view_workouts_button = tk.Button(root, text="View Workouts", command=display_workouts, font=("Helvetica", 12), bg="#9C27B0", fg="white", relief="flat", padx=20, pady=10)
view_workouts_button.pack(pady=10)

profile_label = tk.Label(root, text="Profile info will be shown here.", font=("Helvetica", 15), bg="#f4f4f9",fg="#000080")
profile_label.pack(pady=20)

bmi_label = tk.Label(root, text="BMI info will be displayed here.", font=("Helvetica", 15), bg="#f4f4f9",fg="#000080")
bmi_label.pack(pady=10)

recommendations_label = tk.Label(root, text="Diet and Exercise recommendations will be shown here.", font=("Helvetica", 15), bg="#f4f4f9", wraplength=350,fg="#000080")
recommendations_label.pack(pady=10)

def create_profile_window():
    global name_entry, age_entry, weight_entry, height_entry, goal_var, profile_window,veg_var
    profile_window = tk.Toplevel(root)
    profile_window.title("Create Profile")
    profile_window.geometry("500x600")
    profile_window.config(bg="#f4f4f9")
    tk.Label(profile_window, text="Name:", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    name_entry = tk.Entry(profile_window, font=("Helvetica", 12))
    name_entry.pack(pady=5)
    tk.Label(profile_window, text="Age:", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    age_entry = tk.Entry(profile_window, font=("Helvetica", 12))
    age_entry.pack(pady=5)
    tk.Label(profile_window, text="Weight (kg):", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    weight_entry = tk.Entry(profile_window, font=("Helvetica", 12))
    weight_entry.pack(pady=5)
    tk.Label(profile_window, text="Height (cm):", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    height_entry = tk.Entry(profile_window, font=("Helvetica", 12))
    height_entry.pack(pady=5)
    tk.Label(profile_window, text="Fitness Goal:", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    goal_var = tk.StringVar(value="Lose Weight")
    goal_options = ["Lose Weight", "Build Muscle", "Improve Endurance"]
    goal_menu = tk.OptionMenu(profile_window, goal_var, *goal_options)
    goal_menu.config(font=("Helvetica", 12))
    goal_menu.pack(pady=5)

    veg_var=tk.BooleanVar()
    tk.Label(profile_window, text="Veg/Non-veg",font=("Helevetica",12), bg="#f4f4f9").pack(pady=5)
    veg_checkbox=tk.Checkbutton(profile_window, text="Check for Vegetarian",variable=veg_var, bg="#f4f4f9")
    veg_checkbox.pack(pady=5)
    tk.Button(profile_window, text="Create Profile", command=create_profile, font=("Helvetica", 12), bg="#4CAF50", fg="white", relief="flat", padx=20, pady=10).pack(pady=20)

def log_workout_window():
    global exercise_entry, sets_entry, reps_entry, weight_entry_workout, workout_window
    workout_window = tk.Toplevel(root)
    workout_window.title("Log Workout")
    workout_window.geometry("400x400")
    workout_window.config(bg="#f4f4f9")
    tk.Label(workout_window, text="Exercise Name:", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    exercise_entry = tk.Entry(workout_window, font=("Helvetica", 12))
    exercise_entry.pack(pady=5)
    tk.Label(workout_window, text="Sets:", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    sets_entry = tk.Entry(workout_window, font=("Helvetica", 12))
    sets_entry.pack(pady=5)
    tk.Label(workout_window, text="Reps:", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    reps_entry = tk.Entry(workout_window, font=("Helvetica", 12))
    reps_entry.pack(pady=5)
    tk.Label(workout_window, text="Weight (kg):", font=("Helvetica", 12), bg="#f4f4f9").pack(pady=10)
    weight_entry_workout = tk.Entry(workout_window, font=("Helvetica", 12))
    weight_entry_workout.pack(pady=5)
    tk.Button(workout_window, text="Log Workout", command=log_workout, font=("Helvetica", 12), bg="#4CAF50", fg="white", relief="flat", padx=20, pady=10).pack(pady=20)

workout_data = []
root.mainloop()
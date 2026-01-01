import tkinter as tk
from openpyxl import load_workbook
from datetime import datetime

def save_workout():
    wb = load_workbook("Workouts_Gym.xls")
    ws = wb.active
    ws.append([
        datetime.today().strftime("%m/%d/%Y"),
        day_var.get(),
        type_var.get(),
        exercise_var.get(),
        sets_var.get(),
        reps_var.get(),
        weight_var.get(),
        duration_var.get(),
        notes_var.get()
    ])
    wb.save("Workouts_Gym.xls")

root = tk.Tk()
root.title("Workout Logger")

day_var = tk.StringVar(value="D1")
type_var = tk.StringVar(value="Strength")
exercise_var = tk.StringVar()
sets_var = tk.StringVar()
reps_var = tk.StringVar()
weight_var = tk.StringVar()
duration_var = tk.StringVar()
notes_var = tk.StringVar()

tk.Label(root, text="Day").grid(row=0, column=0)
tk.Entry(root, textvariable=day_var).grid(row=0, column=1)
tk.Label(root, text="Workout Type").grid(row=1, column=0)
tk.Entry(root, textvariable=type_var).grid(row=1, column=1)
tk.Label(root, text="Exercise").grid(row=2, column=0)
tk.Entry(root, textvariable=exercise_var).grid(row=2, column=1)
# ... add other fields similarly ...

tk.Button(root, text="Save Workout", command=save_workout).grid(row=10, column=0, columnspan=2)

root.mainloop()

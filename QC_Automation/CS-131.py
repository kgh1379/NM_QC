import tkinter as tk
import tkinter as tk
from tkinter import ttk
from datetime import datetime, timedelta

# Constants
INITIAL_ACTIVITY_MCI = 199.7# Reference activity of Cs-137 in mCi
HALF_LIFE_CS137_YEARS = 30.2  # Half-life in years
REFERENCE_DATE_CS137 = datetime(2009, 7, 1)  # Reference date

    "Tl-201": 1.05,
    "I-131": 0.87,
    "I-123": 0.91
}

def calculate_activity():
    """Calculate remaining Cs-137 activity based on selected date."""
    s
# Calibration factors for other isotopes relative to Cs-137
CALIBRATION_FACTORS = {
    "Tc-99m": 0.92,elected_date = datetime(int(year_var.get()), int(month_var.get()), int(day_var.get()))
    time_difference = selected_date - REFERENCE_DATE_CS137
    time_difference_in_years = time_difference.days / 365.25
    decay_factor = 0.5 ** (time_difference_in_years / HALF_LIFE_CS137_YEARS)
    remaining_activity = INITIAL_ACTIVITY_MCI * decay_factor
    result_label.config(text=f"Remaining Cs-137 Activity: {remaining_activity:.2f} mCi")

def calculate_monthly_activity():
    """Calculate remaining activity for all days in the selected month."""
    year = int(year_var.get())
    month = int(month_var.get())
    days_in_month = (datetime(year, month % 12 + 1, 1) - timedelta(days=1)).day
    activities = []
    
    for day in range(1, days_in_month + 1):
        selected_date = datetime(year, month, day)
        time_difference = selected_date - REFERENCE_DATE_CS137
        time_difference_in_years = time_difference.days / 365.25
        decay_factor = 0.5 ** (time_difference_in_years / HALF_LIFE_CS137_YEARS)
        remaining_activity = INITIAL_ACTIVITY_MCI * decay_factor
        activities.append(f"{year}-{month:02d}-{day:02d}: {remaining_activity:.2f} mCi")
    
    activity_text.delete(1.0, tk.END)
    activity_text.insert(tk.END, "\n".join(activities))

def calculate_constancy():
    """Calculate expected activity for Tc-99m, Tl-201, I-131, I-123."""
    selected_date = datetime(int(year_var.get()), int(month_var.get()), int(day_var.get()))
    time_difference = selected_date - REFERENCE_DATE_CS137
    time_difference_in_years = time_difference.days / 365.25
    decay_factor = 0.5 ** (time_difference_in_years / HALF_LIFE_CS137_YEARS)
    remaining_activity = INITIAL_ACTIVITY_MCI * decay_factor
    
    results = [f"Cs-137: {remaining_activity:.2f} mCi"]
    for isotope, calibration_factor in CALIBRATION_FACTORS.items():
        expected_value = remaining_activity * calibration_factor
        results.append(f"{isotope}: {expected_value:.2f} mCi")
    
    constancy_result_label.config(text="\n".join(results))

def calculate_monthly_constancy():
    """Calculate expected values for a whole month."""
    year = int(year_var.get())
    month = int(month_var.get())
    days_in_month = (datetime(year, month % 12 + 1, 1) - timedelta(days=1)).day
    results = []
    
    for day in range(1, days_in_month + 1):
        selected_date = datetime(year, month, day)
        time_difference = selected_date - REFERENCE_DATE_CS137
        time_difference_in_years = time_difference.days / 365.25
        decay_factor = 0.5 ** (time_difference_in_years / HALF_LIFE_CS137_YEARS)
        remaining_activity = INITIAL_ACTIVITY_MCI * decay_factor
        
        day_results = [f"{year}-{month:02d}-{day:02d} Cs-137: {remaining_activity:.2f} mCi"]
        for isotope, calibration_factor in CALIBRATION_FACTORS.items():
            expected_value = remaining_activity * calibration_factor
            day_results.append(f"{isotope}: {expected_value:.2f} mCi")
        results.append(" | ".join(day_results))
    
    constancy_text.delete(1.0, tk.END)
    constancy_text.insert(tk.END, "\n".join(results))

# Create GUI window
root = tk.Tk()
root.title("Cs-137 Activity Calculator")
root.geometry("500x500")

# Tabs
notebook = ttk.Notebook(root)
calc_tab = ttk.Frame(notebook)
month_tab = ttk.Frame(notebook)
constancy_tab = ttk.Frame(notebook)
monthly_constancy_tab = ttk.Frame(notebook)
notebook.add(calc_tab, text="Single Date")
notebook.add(month_tab, text="Monthly")
notebook.add(constancy_tab, text="Constancy Test")
notebook.add(monthly_constancy_tab, text="Monthly Constancy")
notebook.pack(expand=True, fill="both")

# Year, month, day dropdowns
year_var = tk.StringVar(value="2025")
month_var = tk.StringVar(value="2")
day_var = tk.StringVar(value="24")

def create_date_inputs(tab):
    tk.Label(tab, text="Year:").pack()
    ttk.Combobox(tab, textvariable=year_var, values=[str(y) for y in range(2009, 2101)]).pack()
    tk.Label(tab, text="Month:").pack()
    ttk.Combobox(tab, textvariable=month_var, values=[str(m) for m in range(1, 13)]).pack()
    tk.Label(tab, text="Day:").pack()
    ttk.Combobox(tab, textvariable=day_var, values=[str(d) for d in range(1, 32)]).pack()

create_date_inputs(calc_tab)
create_date_inputs(constancy_tab)
create_date_inputs(monthly_constancy_tab)

# Single date calculation
calc_button = tk.Button(calc_tab, text="Calculate", command=calculate_activity)
calc_button.pack()
result_label = tk.Label(calc_tab, text="")
result_label.pack()

# Monthly calculation
calc_month_button = tk.Button(month_tab, text="Calculate Monthly", command=calculate_monthly_activity)
calc_month_button.pack()
activity_text = tk.Text(month_tab, height=15, width=50)
activity_text.pack()

# Constancy Test
constancy_button = tk.Button(constancy_tab, text="Calculate", command=calculate_constancy)
constancy_button.pack()
constancy_result_label = tk.Label(constancy_tab, text="")
constancy_result_label.pack()

# Monthly Constancy
calc_month_constancy_button = tk.Button(monthly_constancy_tab, text="Calculate Monthly", command=calculate_monthly_constancy)
calc_month_constancy_button.pack()
constancy_text = tk.Text(monthly_constancy_tab, height=15, width=50)
constancy_text.pack()

root.mainloop()

import pandas as pd
from datetime import datetime, time
import calendar

# Load Excel data
df = pd.read_excel('attendance.xlsx')  # Change to your file name
df['Time'] = pd.to_datetime(df['Time'])

# Configurations
WORK_START = time(9, 0)
PERMITTED_MINUTES = 120
WEEKEND_DAYS = ['Friday', 'Saturday']
OFFICIAL_HOLIDAYS = [  # Add any official holiday dates here
    datetime(2025, 7, 6).date(),  # Example
]

# User-defined permission dates
employee_permissions = {
    'Youssef Ali': [datetime(2025, 7, 1).date()],
    'Mohamed Abdel Hafeez': [datetime(2025, 7, 7).date(), datetime(2025, 7, 13).date()],
    'Mohamed Abdel Rahman': []
    # Add others here
}

# Filter only C/In records
df_in = df[df['State'] == 'C/In']

# Initialize result dictionary
late_summary = {}

# Loop through each employee
for name in df_in['Name'].unique():
    employee_data = df_in[df_in['Name'] == name]
    total_late_minutes = 0

    for _, row in employee_data.iterrows():
        day = row['Time'].date()
        day_name = calendar.day_name[day.weekday()]

        if day_name in WEEKEND_DAYS or day in OFFICIAL_HOLIDAYS:
            continue

        check_in_time = row['Time'].time()
        if check_in_time >= time(17, 0):  # Arrived too late to count as work
            continue

        if check_in_time > WORK_START:
            late_delta = datetime.combine(day, check_in_time) - datetime.combine(day, WORK_START)
            late_minutes = int(late_delta.total_seconds() / 60)

            # Check if there's a 2-hour permission on this day
            if name in employee_permissions and day in employee_permissions[name]:
                late_minutes = max(0, late_minutes - PERMITTED_MINUTES)

            total_late_minutes += late_minutes

    late_summary[name] = total_late_minutes

# Output
for name, minutes in late_summary.items():
    print(f"Employee: {name} — Total Late Minutes: {minutes}")

# 🕒 Fingerprint Attendance Lateness Calculator

A Python script that processes employee fingerprint attendance data from Excel and calculates **total late minutes** for each employee, taking into account **weekends**, **official holidays**, and **2-hour permission leaves** per company policy.

---

## 📌 Features

✅ Calculates total **lateness in minutes** for each employee for a given month
✅ Automatically excludes:

* **Fridays and Saturdays** (weekends)
* **Official holidays** (user-defined)
* **Check-ins after 5:00 PM**

✅ Supports **two 2-hour permission leaves per month** per employee
✅ Takes attendance data from a structured **Excel file (.xlsx)**
✅ Outputs a clean summary report showing total late minutes per employee

---

## 🏢 Business Rules

* **Working Days**: Sunday to Thursday
* **Working Hours**: 9:00 AM – 5:00 PM (8 hours per day)
* **Late Entry**: Any check-in after 9:00 AM is considered late
* **Permission Leave**:

  * Each employee is allowed **two 2-hour permissions per month**
  * Permission can cover either **9:00–11:00 AM** or **3:00–5:00 PM**
  * If permission applies, late minutes are reduced by 120 minutes on that day

---

## 📁 Input Format

The Excel file should follow this format:

| AC-No. | Name                 | Time             | State |
| ------ | -------------------- | ---------------- | ----- |
| 9      | Mohamed Abdel Hafeez | 7/1/2025 8:38 AM | C/In  |
| 9      | Mohamed Abdel Hafeez | 7/1/2025 5:00 PM | C/Out |
| ...    | ...                  | ...              | ...   |

* **State** can be `C/In` (check-in) or `C/Out` (check-out)
* Only `C/In` rows are analyzed for lateness
* `Time` must be a valid datetime string

---

## ⚙️ How It Works

1. Load the attendance Excel sheet using **pandas**
2. Filter only the `C/In` records
3. For each check-in:

   * Ignore if on a weekend or holiday
   * If check-in is after 9:00 AM, calculate the difference in minutes
   * If the date has a permission leave, deduct 120 minutes
4. Summarize total late minutes for each employee

---

## 🧪 Output Example

```bash
Employee: Youssef Ali — Total Late Minutes: 15
Employee: Mohamed Abdel Hafeez — Total Late Minutes: 25
Employee: Mohamed Abdel Rahman — Total Late Minutes: 0
```

---

## 🛠 Setup Instructions

1. Make sure Python 3.8+ is installed
2. Install required libraries:

   ```bash
   pip install pandas openpyxl
   ```
3. Place your attendance Excel file (e.g., `attendance.xlsx`) in the same directory
4. Run the script:

   ```bash
   python attendance_lateness.py
   ```

---

## ✍️ Customize

* ✅ Edit `OFFICIAL_HOLIDAYS` list to include your country’s official days off
* ✅ Edit `employee_permissions` dictionary to add permission dates for each employee
* ✅ Modify the filename `'attendance.xlsx'` if your file name is different

---

## 🔒 Notes

* This script does not process `C/Out` times—only `C/In` is used for lateness
* You can expand the logic to include early leave, absence detection, or overtime calculations

---

## 📄 License

MIT License – Free to use and modify.


## 🚀 How to Use the Script

Follow these simple steps to run the lateness calculator:

1. **Clone or Download the Project**

   * Open VS Code and create a new folder (e.g., `attendance-lateness-project`)
   * Add the `attendance_lateness.py` script and your `attendance.xlsx` file inside it

2. **Set Up Your Environment**

   * (Optional) Create a virtual environment:

     ```bash
     python -m venv venv
     ```
   * Activate it:

     * **Windows:** `.\venv\Scripts\activate`
     * **macOS/Linux:** `source venv/bin/activate`

3. **Install Required Packages**

   ```bash
   pip install pandas openpyxl
   ```

4. **Customize the Script**

   * Add official holidays to the `OFFICIAL_HOLIDAYS` list
   * Add 2-hour permission leave dates in the `employee_permissions` dictionary

5. **Place Your Attendance File**

   * Save your attendance Excel file as `attendance.xlsx` in the project folder
   * Make sure the file has the correct format with columns: `AC-No.`, `Name`, `Time`, and `State`

6. **Run the Script**

   ```bash
   python attendance_lateness.py
   ```

7. **View the Results**

   * The script will display the total **late minutes** per employee in the terminal

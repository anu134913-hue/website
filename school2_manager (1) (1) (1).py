import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# ==========================================================
# DATABASE
# ==========================================================

db = sqlite3.connect("school_manager.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class_name TEXT NOT NULL,
    roll_no TEXT,
    subject TEXT,
    marks REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    subject TEXT NOT NULL,
    phone TEXT,
    email TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    title TEXT NOT NULL,
    teacher TEXT,
    due_date TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS timetable (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    day TEXT,
    period TEXT,
    subject TEXT,
    teacher TEXT,
    room TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student TEXT,
    class_name TEXT,
    date TEXT,
    status TEXT
)
""")

db.commit()


# ==========================================================
# COLORS
# ==========================================================

BG = "#f0f9ff"
NAVY = "#172554"
BLUE = "#2563eb"
PURPLE = "#7c3aed"
PINK = "#db2777"
GREEN = "#059669"
ORANGE = "#ea580c"
CYAN = "#0891b2"
RED = "#dc2626"

WHITE = "#ffffff"
TEXT = "#172033"
GRAY = "#64748b"
LIGHT_BLUE = "#dbeafe"


# ==========================================================
# MAIN WINDOW
# ==========================================================

root = tk.Tk()

root.title("School Manager - Academic Analyzer")
root.geometry("1250x750")
root.minsize(1050, 650)

root.configure(bg=BG)


# ==========================================================
# TKINTER STYLE
# ==========================================================

style = ttk.Style()

try:
    style.theme_use("clam")
except:
    pass

style.configure(
    "Treeview",
    background=WHITE,
    foreground=TEXT,
    rowheight=35,
    fieldbackground=WHITE,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=NAVY,
    foreground=WHITE,
    font=("Arial", 10, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", LIGHT_BLUE)],
    foreground=[("selected", TEXT)]
)


# ==========================================================
# CONTENT AREA
# ==========================================================

content = tk.Frame(
    root,
    bg=BG
)

content.pack(
    side="right",
    fill="both",
    expand=True
)


# ==========================================================
# COMMON FUNCTIONS
# ==========================================================

def clear_page():

    for widget in content.winfo_children():
        widget.destroy()


def page_title(title, subtitle):

    tk.Label(
        content,
        text=title,
        font=("Arial", 26, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(
        anchor="w",
        padx=30,
        pady=(25, 3)
    )

    tk.Label(
        content,
        text=subtitle,
        font=("Arial", 11),
        bg=BG,
        fg=GRAY
    ).pack(
        anchor="w",
        padx=30,
        pady=(0, 20)
    )


def button(parent, text, command, color=BLUE):

    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        font=("Arial", 10, "bold"),
        padx=15,
        pady=9,
        cursor="hand2"
    )


# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard():

    clear_page()

    page_title(
        "Welcome to School Manager 🎓",
        "Your colorful academic management dashboard"
    )

    # Statistics

    cursor.execute("SELECT COUNT(*) FROM students")
    students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM teachers")
    teachers = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM assignments")
    assignments = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM timetable")
    classes = cursor.fetchone()[0]

    stats = tk.Frame(content, bg=BG)
    stats.pack(fill="x", padx=30)

    card(
        stats,
        "🎓",
        "Students",
        students,
        BLUE,
        0
    )

    card(
        stats,
        "👨‍🏫",
        "Teachers",
        teachers,
        PURPLE,
        1
    )

    card(
        stats,
        "📝",
        "Assignments",
        assignments,
        PINK,
        2
    )

    card(
        stats,
        "📅",
        "Classes",
        classes,
        ORANGE,
        3
    )

    # Welcome panel

    panel = tk.Frame(
        content,
        bg=WHITE,
        highlightbackground="#dbe4f0",
        highlightthickness=1
    )

    panel.pack(
        fill="x",
        padx=30,
        pady=25
    )

    tk.Label(
        panel,
        text="🌈 One Place for Your School Records",
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(
        anchor="w",
        padx=25,
        pady=(20, 10)
    )

    tk.Label(
        panel,
        text=(
            "School Manager helps teachers organize student records, "
            "assignments, timetable, attendance and academic performance "
            "in one simple application."
        ),
        font=("Arial", 11),
        bg=WHITE,
        fg=GRAY,
        wraplength=850,
        justify="left"
    ).pack(
        anchor="w",
        padx=25,
        pady=(0, 20)
    )

    # Quick buttons

    tk.Label(
        content,
        text="Quick Actions",
        font=("Arial", 18, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(
        anchor="w",
        padx=30
    )

    actions = tk.Frame(content, bg=BG)
    actions.pack(
        anchor="w",
        padx=30,
        pady=15
    )

    button(
        actions,
        "🎓 Add Student",
        students_page,
        BLUE
    ).pack(side="left", padx=5)

    button(
        actions,
        "👨‍🏫 Add Teacher",
        teachers_page,
        PURPLE
    ).pack(side="left", padx=5)

    button(
        actions,
        "📝 Assignment",
        assignments_page,
        PINK
    ).pack(side="left", padx=5)

    button(
        actions,
        "📅 Timetable",
        timetable_page,
        ORANGE
    ).pack(side="left", padx=5)

    button(
        actions,
        "📋 Attendance",
        attendance_page,
        GREEN
    ).pack(side="left", padx=5)


def card(parent, icon, title, value, color, column):

    frame = tk.Frame(
        parent,
        bg=WHITE,
        highlightbackground="#dbe4f0",
        highlightthickness=1,
        height=130
    )

    frame.grid(
        row=0,
        column=column,
        padx=7,
        sticky="nsew"
    )

    parent.grid_columnconfigure(
        column,
        weight=1
    )

    tk.Label(
        frame,
        text=icon,
        font=("Arial", 25),
        bg=WHITE
    ).pack(
        anchor="w",
        padx=18,
        pady=(12, 0)
    )

    tk.Label(
        frame,
        text=title,
        font=("Arial", 10),
        bg=WHITE,
        fg=GRAY
    ).pack(
        anchor="w",
        padx=18
    )

    tk.Label(
        frame,
        text=str(value),
        font=("Arial", 25, "bold"),
        bg=WHITE,
        fg=color
    ).pack(
        anchor="w",
        padx=18
    )


# ==========================================================
# STUDENTS
# ==========================================================

def students_page():

    clear_page()

    page_title(
        "Student Management 🎓",
        "Store student information and academic marks"
    )

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="x", padx=30)

    tk.Label(form, text="Student Name", bg=WHITE).grid(
        row=0, column=0, padx=10, pady=(15, 5)
    )

    name = tk.Entry(form, width=20)
    name.grid(row=1, column=0, padx=10, pady=10)

    tk.Label(form, text="Class", bg=WHITE).grid(
        row=0, column=1, padx=10, pady=(15, 5)
    )

    class_name = tk.Entry(form, width=15)
    class_name.grid(row=1, column=1, padx=10)

    tk.Label(form, text="Roll No.", bg=WHITE).grid(
        row=0, column=2, padx=10, pady=(15, 5)
    )

    roll = tk.Entry(form, width=15)
    roll.grid(row=1, column=2, padx=10)

    tk.Label(form, text="Subject", bg=WHITE).grid(
        row=0, column=3, padx=10, pady=(15, 5)
    )

    subject = tk.Entry(form, width=18)
    subject.grid(row=1, column=3, padx=10)

    tk.Label(form, text="Marks", bg=WHITE).grid(
        row=0, column=4, padx=10, pady=(15, 5)
    )

    marks = tk.Entry(form, width=12)
    marks.grid(row=1, column=4, padx=10)

    table_frame = tk.Frame(content, bg=BG)
    table_frame.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=20
    )

    columns = (
        "ID",
        "Name",
        "Class",
        "Roll No.",
        "Subject",
        "Marks",
        "Performance"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        tree.heading(column, text=column)

    tree.pack(fill="both", expand=True)

    def performance(value):

        if value >= 90:
            return "Excellent ⭐"
        elif value >= 75:
            return "Very Good 👍"
        elif value >= 60:
            return "Good"
        elif value >= 40:
            return "Needs Improvement"
        else:
            return "Poor"

    def load():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute("""
            SELECT id, name, class_name,
                   roll_no, subject, marks
            FROM students
            ORDER BY id DESC
        """)

        for row in cursor.fetchall():

            tree.insert(
                "",
                "end",
                values=(
                    row[0],
                    row[1],
                    row[2],
                    row[3],
                    row[4],
                    row[5],
                    performance(row[5])
                )
            )

    def add():

        if not name.get() or not class_name.get() or not marks.get():

            messagebox.showwarning(
                "Missing Information",
                "Please enter student name, class and marks."
            )

            return

        try:

            mark = float(marks.get())

            if mark < 0 or mark > 100:
                raise ValueError

        except:

            messagebox.showerror(
                "Invalid Marks",
                "Marks must be between 0 and 100."
            )

            return

        cursor.execute("""
            INSERT INTO students(
                name,
                class_name,
                roll_no,
                subject,
                marks
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            name.get(),
            class_name.get(),
            roll.get(),
            subject.get(),
            mark
        ))

        db.commit()

        messagebox.showinfo(
            "Success",
            "Student added successfully!"
        )

        load()

    button(
        form,
        "＋ Add Student",
        add,
        BLUE
    ).grid(
        row=1,
        column=5,
        padx=15
    )

    load()


# ==========================================================
# TEACHERS
# ==========================================================

def teachers_page():

    clear_page()

    page_title(
        "Teacher Records 👨‍🏫",
        "Manage teacher information"
    )

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="x", padx=30)

    labels = [
        "Teacher Name",
        "Subject",
        "Phone",
        "Email"
    ]

    entries = []

    for i, label in enumerate(labels):

        tk.Label(
            form,
            text=label,
            bg=WHITE
        ).grid(
            row=0,
            column=i,
            padx=10,
            pady=(15, 5)
        )

        entry = tk.Entry(
            form,
            width=20
        )

        entry.grid(
            row=1,
            column=i,
            padx=10,
            pady=10
        )

        entries.append(entry)

    name, subject, phone, email = entries

    def add():

        if not name.get() or not subject.get():

            messagebox.showwarning(
                "Missing Information",
                "Name and subject are required."
            )

            return

        cursor.execute("""
            INSERT INTO teachers(
                name,
                subject,
                phone,
                email
            )
            VALUES (?, ?, ?, ?)
        """, (
            name.get(),
            subject.get(),
            phone.get(),
            email.get()
        ))

        db.commit()

        messagebox.showinfo(
            "Success",
            "Teacher added successfully!"
        )

        load()

    button(
        form,
        "＋ Add Teacher",
        add,
        PURPLE
    ).grid(
        row=1,
        column=4,
        padx=15
    )

    table = ttk.Treeview(
        content,
        columns=(
            "ID",
            "Teacher",
            "Subject",
            "Phone",
            "Email"
        ),
        show="headings"
    )

    for col in (
        "ID",
        "Teacher",
        "Subject",
        "Phone",
        "Email"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=20
    )

    def load():

        for item in table.get_children():
            table.delete(item)

        cursor.execute("""
            SELECT id, name, subject, phone, email
            FROM teachers
            ORDER BY id DESC
        """)

        for row in cursor.fetchall():
            table.insert(
                "",
                "end",
                values=row
            )

    load()


# ==========================================================
# ASSIGNMENTS
# ==========================================================

def assignments_page():

    clear_page()

    page_title(
        "Assignment Tracker 📝",
        "Track homework, projects and deadlines"
    )

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="x", padx=30)

    tk.Label(
        form,
        text="Subject",
        bg=WHITE
    ).grid(row=0, column=0, pady=10)

    subject = tk.Entry(form, width=18)
    subject.grid(row=1, column=0, padx=10)

    tk.Label(
        form,
        text="Assignment",
        bg=WHITE
    ).grid(row=0, column=1)

    title = tk.Entry(form, width=22)
    title.grid(row=1, column=1, padx=10)

    tk.Label(
        form,
        text="Teacher",
        bg=WHITE
    ).grid(row=0, column=2)

    teacher = tk.Entry(form, width=18)
    teacher.grid(row=1, column=2, padx=10)

    tk.Label(
        form,
        text="Due Date",
        bg=WHITE
    ).grid(row=0, column=3)

    date = tk.Entry(form, width=15)
    date.insert(
        0,
        datetime.now().strftime("%d-%m-%Y")
    )
    date.grid(row=1, column=3, padx=10)

    tk.Label(
        form,
        text="Status",
        bg=WHITE
    ).grid(row=0, column=4)

    status = ttk.Combobox(
        form,
        values=[
            "Pending",
            "Submitted",
            "Completed"
        ],
        state="readonly",
        width=15
    )

    status.set("Pending")
    status.grid(row=1, column=4, padx=10)

    table = ttk.Treeview(
        content,
        columns=(
            "ID",
            "Subject",
            "Assignment",
            "Teacher",
            "Due Date",
            "Status"
        ),
        show="headings"
    )

    for col in (
        "ID",
        "Subject",
        "Assignment",
        "Teacher",
        "Due Date",
        "Status"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=20
    )

    def load():

        for item in table.get_children():
            table.delete(item)

        cursor.execute("""
            SELECT
                id,
                subject,
                title,
                teacher,
                due_date,
                status
            FROM assignments
            ORDER BY id DESC
        """)

        for row in cursor.fetchall():
            table.insert(
                "",
                "end",
                values=row
            )

    def add():

        if not subject.get() or not title.get():

            messagebox.showwarning(
                "Missing Information",
                "Subject and assignment are required."
            )

            return

        cursor.execute("""
            INSERT INTO assignments(
                subject,
                title,
                teacher,
                due_date,
                status
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            subject.get(),
            title.get(),
            teacher.get(),
            date.get(),
            status.get()
        ))

        db.commit()

        messagebox.showinfo(
            "Success",
            "Assignment added!"
        )

        load()

    button(
        form,
        "＋ Add",
        add,
        PINK
    ).grid(
        row=1,
        column=5,
        padx=15
    )

    load()


# ==========================================================
# TIMETABLE
# ==========================================================

def timetable_page():

    clear_page()

    page_title(
        "School Timetable 📅",
        "Manage daily classes and rooms"
    )

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="x", padx=30)

    tk.Label(form, text="Day", bg=WHITE).grid(
        row=0, column=0
    )

    day = ttk.Combobox(
        form,
        values=[
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday"
        ],
        state="readonly",
        width=15
    )

    day.grid(row=1, column=0, padx=10, pady=10)

    tk.Label(form, text="Period", bg=WHITE).grid(
        row=0, column=1
    )

    period = tk.Entry(form, width=15)
    period.grid(row=1, column=1, padx=10)

    tk.Label(form, text="Subject", bg=WHITE).grid(
        row=0, column=2
    )

    subject = tk.Entry(form, width=18)
    subject.grid(row=1, column=2, padx=10)

    tk.Label(form, text="Teacher", bg=WHITE).grid(
        row=0, column=3
    )

    teacher = tk.Entry(form, width=18)
    teacher.grid(row=1, column=3, padx=10)

    tk.Label(form, text="Room", bg=WHITE).grid(
        row=0, column=4
    )

    room = tk.Entry(form, width=12)
    room.grid(row=1, column=4, padx=10)

    table = ttk.Treeview(
        content,
        columns=(
            "ID",
            "Day",
            "Period",
            "Subject",
            "Teacher",
            "Room"
        ),
        show="headings"
    )

    for col in (
        "ID",
        "Day",
        "Period",
        "Subject",
        "Teacher",
        "Room"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=20
    )

    def load():

        for item in table.get_children():
            table.delete(item)

        cursor.execute("""
            SELECT
                id,
                day,
                period,
                subject,
                teacher,
                room
            FROM timetable
            ORDER BY id DESC
        """)

        for row in cursor.fetchall():
            table.insert(
                "",
                "end",
                values=row
            )

    def add():

        if not day.get() or not subject.get():

            messagebox.showwarning(
                "Missing Information",
                "Please select a day and enter a subject."
            )

            return

        cursor.execute("""
            INSERT INTO timetable(
                day,
                period,
                subject,
                teacher,
                room
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            day.get(),
            period.get(),
            subject.get(),
            teacher.get(),
            room.get()
        ))

        db.commit()

        messagebox.showinfo(
            "Success",
            "Timetable entry added!"
        )

        load()

    button(
        form,
        "＋ Add Class",
        add,
        ORANGE
    ).grid(
        row=1,
        column=5,
        padx=15
    )

    load()


# ==========================================================
# ATTENDANCE
# ==========================================================

def attendance_page():

    clear_page()

    page_title(
        "Attendance Manager 📋",
        "Record daily student attendance"
    )

    form = tk.Frame(content, bg=WHITE)
    form.pack(fill="x", padx=30)

    tk.Label(
        form,
        text="Student Name",
        bg=WHITE
    ).grid(row=0, column=0, pady=10)

    student = tk.Entry(form, width=22)
    student.grid(row=1, column=0, padx=10)

    tk.Label(
        form,
        text="Class",
        bg=WHITE
    ).grid(row=0, column=1)

    class_name = tk.Entry(form, width=15)
    class_name.grid(row=1, column=1, padx=10)

    tk.Label(
        form,
        text="Date",
        bg=WHITE
    ).grid(row=0, column=2)

    date = tk.Entry(form, width=15)
    date.insert(
        0,
        datetime.now().strftime("%d-%m-%Y")
    )
    date.grid(row=1, column=2, padx=10)

    tk.Label(
        form,
        text="Status",
        bg=WHITE
    ).grid(row=0, column=3)

    status = ttk.Combobox(
        form,
        values=[
            "Present",
            "Absent"
        ],
        state="readonly",
        width=15
    )

    status.set("Present")
    status.grid(row=1, column=3, padx=10)

    table = ttk.Treeview(
        content,
        columns=(
            "ID",
            "Student",
            "Class",
            "Date",
            "Status"
        ),
        show="headings"
    )

    for col in (
        "ID",
        "Student",
        "Class",
        "Date",
        "Status"
    ):
        table.heading(col, text=col)

    table.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=20
    )

    def load():

        for item in table.get_children():
            table.delete(item)

        cursor.execute("""
            SELECT
                id,
                student,
                class_name,
                date,
                status
            FROM attendance
            ORDER BY id DESC
        """)

        for row in cursor.fetchall():
            table.insert(
                "",
                "end",
                values=row
            )

    def add():

        if not student.get() or not class_name.get():

            messagebox.showwarning(
                "Missing Information",
                "Please enter student name and class."
            )

            return

        cursor.execute("""
            INSERT INTO attendance(
                student,
                class_name,
                date,
                status
            )
            VALUES (?, ?, ?, ?)
        """, (
            student.get(),
            class_name.get(),
            date.get(),
            status.get()
        ))

        db.commit()

        messagebox.showinfo(
            "Success",
            "Attendance recorded!"
        )

        load()

    button(
        form,
        "＋ Record",
        add,
        GREEN
    ).grid(
        row=1,
        column=4,
        padx=15
    )

    load()


# ==========================================================
# SIDEBAR
# ==========================================================

sidebar = tk.Frame(
    root,
    bg=NAVY,
    width=240
)

sidebar.pack(
    side="left",
    fill="y"
)

sidebar.pack_propagate(False)


# Logo

logo = tk.Frame(
    sidebar,
    bg=NAVY
)

logo.pack(
    fill="x",
    pady=25
)

tk.Label(
    logo,
    text="🎓",
    font=("Arial", 30),
    bg=NAVY,
    fg=WHITE
).pack(
    side="left",
    padx=(20, 8)
)

tk.Label(
    logo,
    text="School\nManager",
    font=("Arial", 18, "bold"),
    bg=NAVY,
    fg=WHITE,
    justify="left"
).pack(
    side="left"
)


def sidebar_button(text, command):

    btn = tk.Button(
        sidebar,
        text=text,
        command=command,
        bg=NAVY,
        fg="#dbeafe",
        activebackground="#1e40af",
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        anchor="w",
        font=("Arial", 11),
        padx=25,
        pady=13,
        cursor="hand2"
    )

    btn.pack(
        fill="x",
        padx=10,
        pady=2
    )


sidebar_button(
    "🏠   Dashboard",
    dashboard
)

sidebar_button(
    "🎓   Students",
    students_page
)

sidebar_button(
    "👨‍🏫   Teachers",
    teachers_page
)

sidebar_button(
    "📝   Assignments",
    assignments_page
)

sidebar_button(
    "📅   Timetable",
    timetable_page
)

sidebar_button(
    "📋   Attendance",
    attendance_page
)


# Separator

tk.Frame(
    sidebar,
    bg="#334155",
    height=1
).pack(
    fill="x",
    padx=20,
    pady=20
)


def exit_program():

    db.close()
    root.destroy()


sidebar_button(
    "🚪   Exit",
    exit_program
)


# ==========================================================
# START
# ==========================================================

dashboard()

root.protocol(
    "WM_DELETE_WINDOW",
    exit_program
)

root.mainloop()
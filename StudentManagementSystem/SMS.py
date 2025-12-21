import os
import csv
import customtkinter as ctk
from tkinter import messagebox
from typing import List, Dict
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# --------------------- Configuration ---------------------
DATA_FILE = "students.txt"
HISTORY_FILE = "history.txt"
PASS_MARK = 55

# CustomTkinter Configuration
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# --------------------- Backend Functions ---------------------
def ensure_files():
    """Make sure data and history files exist."""
    if not os.path.exists(DATA_FILE):
        open(DATA_FILE, "w", encoding="utf-8").close()
    if not os.path.exists(HISTORY_FILE):
        open(HISTORY_FILE, "w", encoding="utf-8").close()

def load_students() -> List[Dict]:
    """Load active students from file."""
    students = []
    if not os.path.exists(DATA_FILE):
        return students
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) == 5:
                sid, name, age, grade, marks = row
                try:
                    sid, age, marks = int(sid), int(age), int(marks)
                    students.append({
                        "id": sid, "name": name.strip(), "age": age,
                        "grade": grade.strip(), "marks": marks
                    })
                except ValueError:
                    continue
    return students

def load_history() -> List[List]:
    """Load deleted students from history."""
    deleted = []
    if not os.path.exists(HISTORY_FILE):
        return deleted
    with open(HISTORY_FILE, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) == 5:
                deleted.append(row)
    return deleted

def save_students(students: List[Dict]):
    """Save updated student list."""
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for s in students:
            writer.writerow([s["id"], s["name"], s["age"], s["grade"], s["marks"]])

def save_to_history(student: Dict):
    """Save deleted student to history file."""
    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([student["id"], student["name"], student["age"], student["grade"], student["marks"]])

def assign_grade(marks: int) -> str:
    """Grade assignment with updated rules and validation."""
    if marks < 0 or marks > 100:
        return None
    if marks >= 90:
        return "A"
    elif 80 <= marks <= 89:
        return "B"
    elif 70 <= marks <= 79:
        return "C"
    elif 60 <= marks <= 69:
        return "D"
    elif 55 <= marks <= 59:
        return "E"
    else:
        return "F"

# --------------------- Main Application ---------------------
class StudentManagementApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Smart Student Management System")
        self.geometry("1500x900")
        
        # Color scheme
        self.colors = {
            "primary": "#1a1f2e",
            "secondary": "#2d3548",
            "accent": "#4f46e5",
            "accent_hover": "#6366f1",
            "success": "#10b981",
            "danger": "#ef4444",
            "warning": "#f59e0b",
            "sidebar_bg": "#1e2433",
            "content_bg": "#0f1419",
            "border": "#374151",
            "text_primary": "#f9fafb",
            "text_secondary": "#9ca3af"
        }
        
        ensure_files()
        self.current_view = "add"
        self.selected_analyses = []
        self.create_widgets()
        self.show_view("add")
    
    def create_widgets(self):
        """Create all GUI widgets."""
        # Main container with two columns
        self.grid_columnconfigure(0, weight=0)  # Sidebar (fixed width)
        self.grid_columnconfigure(1, weight=1)  # Content (expandable)
        self.grid_rowconfigure(0, weight=1)
        
        # --------------------- LEFT SIDEBAR ---------------------
        sidebar = ctk.CTkFrame(
            self, 
            width=280, 
            fg_color=self.colors["sidebar_bg"],
            corner_radius=0,
            border_width=2,
            border_color=self.colors["border"]
        )
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)
        
        # Logo and Title Section
        logo_frame = ctk.CTkFrame(sidebar, fg_color=self.colors["accent"], corner_radius=0, height=120)
        logo_frame.pack(fill="x", pady=0)
        logo_frame.pack_propagate(False)
        
        # Logo Icon
        ctk.CTkLabel(
            logo_frame,
            text="🎓",
            font=ctk.CTkFont(size=48),
        ).pack(pady=(15, 0))
        
        # System Name
        ctk.CTkLabel(
            logo_frame,
            text="STUDENT MGMT",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color="white"
        ).pack()
        
        ctk.CTkLabel(
            logo_frame,
            text="Professional Edition",
            font=ctk.CTkFont(size=10),
            text_color="white"
        ).pack(pady=(0, 10))
        
        # Navigation Buttons Frame
        nav_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        nav_frame.pack(fill="both", expand=True, pady=20, padx=15)
        
        # Navigation buttons
        self.nav_buttons = {}
        nav_items = [
            ("add", "✚  Add Student", "success"),
            ("view", "📋  View Students", "accent"),
            ("search", "🔍  Search", "accent"),
            ("update", "✏️  Update", "warning"),
            ("delete", "🗑️  Delete", "danger"),
            ("history", "📁  History", "secondary"),
            ("analyze", "📊  Analyze", "accent")
        ]
        
        for view_name, label, color_key in nav_items:
            btn_color = self.colors.get(color_key, self.colors["accent"])
            
            btn = ctk.CTkButton(
                nav_frame,
                text=label,
                command=lambda v=view_name: self.show_view(v),
                width=250,
                height=50,
                corner_radius=10,
                font=ctk.CTkFont(size=15, weight="bold"),
                fg_color=self.colors["secondary"],
                hover_color=btn_color,
                border_width=2,
                border_color=self.colors["border"],
                anchor="w",
                text_color=self.colors["text_primary"]
            )
            btn.pack(pady=8, padx=5)
            self.nav_buttons[view_name] = btn
        
        # Theme Toggle at Bottom
        self.theme_button = ctk.CTkButton(
            sidebar,
            text="☀️ Light Mode",
            command=self.toggle_theme,
            width=250,
            height=45,
            corner_radius=10,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color=self.colors["secondary"],
            hover_color=self.colors["accent"],
            border_width=2,
            border_color=self.colors["border"]
        )
        self.theme_button.pack(side="bottom", pady=20, padx=15)
        
        # --------------------- RIGHT CONTENT AREA ---------------------
        self.content_frame = ctk.CTkFrame(
            self,
            fg_color=self.colors["content_bg"],
            corner_radius=0,
            border_width=2,
            border_color=self.colors["border"]
        )
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        
        # Create all view frames
        self.views = {}
        self.create_add_view()
        self.create_view_view()
        self.create_search_view()
        self.create_update_view()
        self.create_delete_view()
        self.create_history_view()
        self.create_analyze_view()
    
    def toggle_theme(self):
        """Toggle between light and dark mode."""
        current = ctk.get_appearance_mode()
        new_mode = "light" if current == "Dark" else "dark"
        ctk.set_appearance_mode(new_mode)
        self.theme_button.configure(text="🌙 Dark Mode" if new_mode == "light" else "☀️ Light Mode")
    
    def show_view(self, view_name):
        """Show selected view and highlight button."""
        # Hide all views
        for view in self.views.values():
            view.pack_forget()
        
        # Show selected view
        if view_name in self.views:
            self.views[view_name].pack(fill="both", expand=True)
        
        # Update button styles
        for name, btn in self.nav_buttons.items():
            if name == view_name:
                btn.configure(
                    fg_color=self.colors["accent"],
                    border_color=self.colors["accent"],
                    text_color="white"
                )
            else:
                btn.configure(
                    fg_color=self.colors["secondary"],
                    border_color=self.colors["border"],
                    text_color=self.colors["text_primary"]
                )
        
        self.current_view = view_name
        
        # Refresh data if needed
        if view_name == "view":
            self.refresh_view()
        elif view_name == "history":
            self.refresh_history()
    
    def create_view_container(self, parent, title):
        """Create a standardized view container."""
        container = ctk.CTkFrame(parent, fg_color="transparent")
        
        # Title bar
        title_frame = ctk.CTkFrame(
            container, 
            fg_color=self.colors["primary"],
            corner_radius=15,
            border_width=2,
            border_color=self.colors["border"],
            height=80
        )
        title_frame.pack(fill="x", padx=25, pady=25)
        title_frame.pack_propagate(False)
        
        ctk.CTkLabel(
            title_frame,
            text=title,
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color=self.colors["text_primary"]
        ).pack(expand=True)
        
        # Content area
        content = ctk.CTkFrame(
            container,
            fg_color=self.colors["secondary"],
            corner_radius=15,
            border_width=2,
            border_color=self.colors["border"]
        )
        content.pack(fill="both", expand=True, padx=25, pady=(0, 25))
        
        return container, content
    
    def create_add_view(self):
        """Create Add Student view."""
        view, content = self.create_view_container(self.content_frame, "✚ Add New Student")
        self.views["add"] = view
        
        form_frame = ctk.CTkFrame(content, fg_color="transparent")
        form_frame.pack(expand=True, pady=40)
        
        # Input Fields
        fields = [
            ("👤 Student Name", "entry_name"),
            ("🆔 Student ID", "entry_id"),
            ("🎂 Age", "entry_age"),
            ("📝 Marks (0-100)", "entry_marks")
        ]
        
        for i, (label, var_name) in enumerate(fields):
            ctk.CTkLabel(
                form_frame,
                text=label,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=self.colors["text_primary"]
            ).grid(row=i, column=0, sticky="e", padx=(0, 20), pady=15)
            
            entry = ctk.CTkEntry(
                form_frame,
                width=400,
                height=50,
                corner_radius=10,
                font=ctk.CTkFont(size=14),
                border_width=2,
                border_color=self.colors["border"]
            )
            entry.grid(row=i, column=1, pady=15)
            setattr(self, var_name, entry)
        
        # Add Button
        ctk.CTkButton(
            form_frame,
            text="✚ Add Student",
            command=self.add_student,
            width=300,
            height=55,
            corner_radius=10,
            font=ctk.CTkFont(size=18, weight="bold"),
            fg_color=self.colors["success"],
            hover_color="#059669",
            border_width=2,
            border_color=self.colors["border"]
        ).grid(row=4, column=0, columnspan=2, pady=40)
    
    def create_view_view(self):
        """Create View Students view."""
        view, content = self.create_view_container(self.content_frame, "📋 All Students")
        self.views["view"] = view
        
        # Refresh Button
        ctk.CTkButton(
            content,
            text="🔄 Refresh List",
            command=self.refresh_view,
            width=200,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            border_width=2,
            border_color=self.colors["border"]
        ).pack(pady=20)
        
        # Scrollable Frame
        self.view_scroll_frame = ctk.CTkScrollableFrame(
            content,
            fg_color=self.colors["primary"],
            border_width=2,
            border_color=self.colors["border"]
        )
        self.view_scroll_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    
    def create_search_view(self):
        """Create Search view."""
        view, content = self.create_view_container(self.content_frame, "🔍 Search Students")
        self.views["search"] = view
        
        form_frame = ctk.CTkFrame(content, fg_color="transparent")
        form_frame.pack(expand=True, pady=40)
        
        # Search fields
        ctk.CTkLabel(
            form_frame,
            text="🆔 Search by ID",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colors["text_primary"]
        ).grid(row=0, column=0, sticky="e", padx=(0, 20), pady=15)
        self.entry_search_id = ctk.CTkEntry(
            form_frame,
            width=400,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=14),
            border_width=2,
            border_color=self.colors["border"]
        )
        self.entry_search_id.grid(row=0, column=1, pady=15)
        
        ctk.CTkLabel(
            form_frame,
            text="👤 Search by Name",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colors["text_primary"]
        ).grid(row=1, column=0, sticky="e", padx=(0, 20), pady=15)
        self.entry_search_name = ctk.CTkEntry(
            form_frame,
            width=400,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=14),
            border_width=2,
            border_color=self.colors["border"]
        )
        self.entry_search_name.grid(row=1, column=1, pady=15)
        
        # Search Button
        ctk.CTkButton(
            form_frame,
            text="🔍 Search",
            command=self.search_student,
            width=300,
            height=55,
            corner_radius=10,
            font=ctk.CTkFont(size=18, weight="bold"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            border_width=2,
            border_color=self.colors["border"]
        ).grid(row=2, column=0, columnspan=2, pady=35)
        
        # Results Frame
        self.search_results_frame = ctk.CTkScrollableFrame(
            form_frame,
            width=800,
            height=300,
            fg_color=self.colors["primary"],
            border_width=2,
            border_color=self.colors["border"]
        )
        self.search_results_frame.grid(row=3, column=0, columnspan=2, pady=10)
    
    def create_update_view(self):
        """Create Update view."""
        view, content = self.create_view_container(self.content_frame, "✏️ Update Student")
        self.views["update"] = view
        
        form_frame = ctk.CTkFrame(content, fg_color="transparent")
        form_frame.pack(expand=True, pady=40)
        
        # ID Entry with Load Button
        id_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        id_frame.grid(row=0, column=0, columnspan=2, pady=(0, 30))
        
        ctk.CTkLabel(
            id_frame,
            text="🆔 Enter Student ID",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colors["text_primary"]
        ).pack(side="left", padx=(0, 20))
        
        self.entry_update_id = ctk.CTkEntry(
            id_frame,
            width=300,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=14),
            border_width=2,
            border_color=self.colors["border"]
        )
        self.entry_update_id.pack(side="left", padx=10)
        
        ctk.CTkButton(
            id_frame,
            text="📥 Load",
            command=self.load_for_update,
            width=130,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            border_width=2,
            border_color=self.colors["border"]
        ).pack(side="left", padx=10)
        
        # Update Fields
        fields = [
            ("👤 Name", "entry_update_name"),
            ("🎂 Age", "entry_update_age"),
            ("📝 Marks", "entry_update_marks")
        ]
        
        for i, (label, var_name) in enumerate(fields, start=1):
            ctk.CTkLabel(
                form_frame,
                text=label,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=self.colors["text_primary"]
            ).grid(row=i, column=0, sticky="e", padx=(0, 20), pady=15)
            entry = ctk.CTkEntry(
                form_frame,
                width=400,
                height=50,
                corner_radius=10,
                font=ctk.CTkFont(size=14),
                border_width=2,
                border_color=self.colors["border"]
            )
            entry.grid(row=i, column=1, pady=15)
            setattr(self, var_name, entry)
        
        # Update Button
        ctk.CTkButton(
            form_frame,
            text="✏️ Update Student",
            command=self.update_student,
            width=300,
            height=55,
            corner_radius=10,
            font=ctk.CTkFont(size=18, weight="bold"),
            fg_color=self.colors["warning"],
            hover_color="#d97706",
            border_width=2,
            border_color=self.colors["border"]
        ).grid(row=4, column=0, columnspan=2, pady=40)
    
    def create_delete_view(self):
        """Create Delete view."""
        view, content = self.create_view_container(self.content_frame, "🗑️ Delete Student")
        self.views["delete"] = view
        
        form_frame = ctk.CTkFrame(content, fg_color="transparent")
        form_frame.pack(expand=True, pady=40)
        
        # Delete fields
        ctk.CTkLabel(
            form_frame,
            text="🆔 Delete by ID",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colors["text_primary"]
        ).grid(row=0, column=0, sticky="e", padx=(0, 20), pady=15)
        self.entry_delete_id = ctk.CTkEntry(
            form_frame,
            width=400,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=14),
            border_width=2,
            border_color=self.colors["border"]
        )
        self.entry_delete_id.grid(row=0, column=1, pady=15)
        
        ctk.CTkLabel(
            form_frame,
            text="👤 Delete by Name",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=self.colors["text_primary"]
        ).grid(row=1, column=0, sticky="e", padx=(0, 20), pady=15)
        self.entry_delete_name = ctk.CTkEntry(
            form_frame,
            width=400,
            height=50,
            corner_radius=10,
            font=ctk.CTkFont(size=14),
            border_width=2,
            border_color=self.colors["border"]
        )
        self.entry_delete_name.grid(row=1, column=1, pady=15)
        
        # Delete Button
        ctk.CTkButton(
            form_frame,
            text="🗑️ Delete Student",
            command=self.delete_student,
            width=300,
            height=55,
            corner_radius=10,
            font=ctk.CTkFont(size=18, weight="bold"),
            fg_color=self.colors["danger"],
            hover_color="#dc2626",
            border_width=2,
            border_color=self.colors["border"]
        ).grid(row=2, column=0, columnspan=2, pady=40)
    
    def create_history_view(self):
        """Create History view."""
        view, content = self.create_view_container(self.content_frame, "📁 Deleted Students History")
        self.views["history"] = view
        
        self.history_scroll_frame = ctk.CTkScrollableFrame(
            content,
            fg_color=self.colors["primary"],
            border_width=2,
            border_color=self.colors["border"]
        )
        self.history_scroll_frame.pack(fill="both", expand=True, padx=20, pady=20)
    
    def create_analyze_view(self):
        """Create Analyze view with option selection."""
        view, content = self.create_view_container(self.content_frame, "📊 Data Analysis")
        self.views["analyze"] = view
        
        # Options Frame
        options_frame = ctk.CTkFrame(
            content,
            fg_color=self.colors["primary"],
            corner_radius=10,
            border_width=2,
            border_color=self.colors["border"]
        )
        options_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(
            options_frame,
            text="Select Analysis Options:",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.colors["text_primary"]
        ).pack(pady=15)
        
        # Checkboxes Frame
        check_frame = ctk.CTkFrame(options_frame, fg_color="transparent")
        check_frame.pack(pady=10)
        
        self.analysis_vars = {}
        analysis_options = [
            ("statistics", "📈 Statistical Summary"),
            ("grade_pie", "📊 Grade Distribution (Pie Chart)"),
            ("pass_fail", "✅ Pass/Fail Rate (Pie Chart)"),
            ("marks_hist", "📉 Marks Distribution (Histogram)"),
            ("grade_bar", "📊 Grade Distribution (Bar Chart)")
        ]
        
        row = 0
        col = 0
        for key, label in analysis_options:
            var = ctk.BooleanVar(value=False)
            self.analysis_vars[key] = var
            
            cb = ctk.CTkCheckBox(
                check_frame,
                text=label,
                variable=var,
                font=ctk.CTkFont(size=14, weight="bold"),
                fg_color=self.colors["accent"],
                hover_color=self.colors["accent_hover"],
                border_width=2,
                border_color=self.colors["border"]
            )
            cb.grid(row=row, column=col, padx=20, pady=10, sticky="w")
            
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        # Generate Button
        ctk.CTkButton(
            options_frame,
            text="📊 Generate Selected Analysis",
            command=self.analyze_data,
            width=300,
            height=55,
            corner_radius=10,
            font=ctk.CTkFont(size=18, weight="bold"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            border_width=2,
            border_color=self.colors["border"]
        ).pack(pady=20)
        
        # Results Frame
        self.analyze_results_frame = ctk.CTkScrollableFrame(
            content,
            fg_color=self.colors["primary"],
            border_width=2,
            border_color=self.colors["border"]
        )
        self.analyze_results_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    
    # --------------------- Business Logic Methods ---------------------
    
    def add_student(self):
        """Add a new student."""
        name = self.entry_name.get().strip()
        sid = self.entry_id.get().strip()
        age = self.entry_age.get().strip()
        marks = self.entry_marks.get().strip()
        
        if not name or name.isdigit():
            messagebox.showerror("Error", "Enter a valid name.")
            return
        try:
            sid = int(sid)
            age = int(age)
            marks = int(marks)
        except ValueError:
            messagebox.showerror("Error", "Enter numeric values for ID, Age, and Marks.")
            return
        
        if marks < 0 or marks > 100:
            messagebox.showerror("Error", "Marks must be between 0 and 100.")
            return
        
        students = load_students()
        if any(s["id"] == sid for s in students):
            messagebox.showerror("Error", "This ID already exists.")
            return
        
        grade = assign_grade(marks)
        students.append({"id": sid, "name": name, "age": age, "grade": grade, "marks": marks})
        save_students(students)
        messagebox.showinfo("Success", f"Student '{name}' added with grade {grade}")
        
        # Clear entries
        self.entry_name.delete(0, "end")
        self.entry_id.delete(0, "end")
        self.entry_age.delete(0, "end")
        self.entry_marks.delete(0, "end")
    
    def refresh_view(self):
        """Refresh the view of all students."""
        for widget in self.view_scroll_frame.winfo_children():
            widget.destroy()
        
        students = load_students()
        if not students:
            ctk.CTkLabel(
                self.view_scroll_frame,
                text="No students found. Add some students to get started!",
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=self.colors["text_secondary"]
            ).pack(pady=30)
            return
        
        # Header
        header_frame = ctk.CTkFrame(
            self.view_scroll_frame,
            fg_color=self.colors["accent"],
            corner_radius=10,
            border_width=2,
            border_color=self.colors["border"],
            height=60
        )
        header_frame.pack(fill="x", pady=(0, 15))
        header_frame.pack_propagate(False)
        
        headers = ["ID", "Name", "Age", "Grade", "Marks"]
        for i, header in enumerate(headers):
            ctk.CTkLabel(
                header_frame,
                text=header,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color="white",
                width=200
            ).grid(row=0, column=i, padx=15, pady=15)
        
        # Student rows
        for s in sorted(students, key=lambda x: x["id"]):
            row_frame = ctk.CTkFrame(
                self.view_scroll_frame,
                fg_color=self.colors["secondary"],
                corner_radius=8,
                border_width=2,
                border_color=self.colors["border"]
            )
            row_frame.pack(fill="x", pady=5)
            
            grade_color = self.get_grade_color(s["grade"])
            
            ctk.CTkLabel(
                row_frame,
                text=str(s["id"]),
                width=200,
                font=ctk.CTkFont(size=14)
            ).grid(row=0, column=0, padx=15, pady=12)
            ctk.CTkLabel(
                row_frame,
                text=s["name"],
                width=200,
                font=ctk.CTkFont(size=14)
            ).grid(row=0, column=1, padx=15, pady=12)
            ctk.CTkLabel(
                row_frame,
                text=str(s["age"]),
                width=200,
                font=ctk.CTkFont(size=14)
            ).grid(row=0, column=2, padx=15, pady=12)
            ctk.CTkLabel(
                row_frame,
                text=s["grade"],
                width=200,
                text_color=grade_color,
                font=ctk.CTkFont(size=16, weight="bold")
            ).grid(row=0, column=3, padx=15, pady=12)
            ctk.CTkLabel(
                row_frame,
                text=str(s["marks"]),
                width=200,
                font=ctk.CTkFont(size=14)
            ).grid(row=0, column=4, padx=15, pady=12)
    
    def search_student(self):
        """Search for students."""
        for widget in self.search_results_frame.winfo_children():
            widget.destroy()
        
        students = load_students()
        id_query = self.entry_search_id.get().strip()
        name_query = self.entry_search_name.get().strip().lower()
        
        results = []
        if id_query:
            try:
                sid = int(id_query)
                results = [s for s in students if s["id"] == sid]
            except ValueError:
                messagebox.showerror("Error", "Enter a valid numeric ID.")
                return
        elif name_query:
            results = [s for s in students if name_query in s["name"].lower()]
        else:
            messagebox.showerror("Error", "Please enter either ID or Name to search.")
            return
        
        if not results:
            messagebox.showinfo("No Result", "No matching student found.")
            return
        
        # Display results
        for s in results:
            result_frame = ctk.CTkFrame(
                self.search_results_frame,
                fg_color=self.colors["secondary"],
                corner_radius=10,
                border_width=2,
                border_color=self.colors["border"]
            )
            result_frame.pack(fill="x", pady=8, padx=15)
            
            info_text = f"🆔 ID: {s['id']} | 👤 Name: {s['name']} | 🎂 Age: {s['age']} | 🎯 Grade: {s['grade']} | 📝 Marks: {s['marks']}"
            ctk.CTkLabel(
                result_frame,
                text=info_text,
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color=self.colors["text_primary"]
            ).pack(pady=15, padx=15)
    
    def load_for_update(self):
        """Load student data for updating."""
        sid = self.entry_update_id.get().strip()
        try:
            sid = int(sid)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid numeric ID.")
            return
        
        students = load_students()
        for s in students:
            if s["id"] == sid:
                self.entry_update_name.delete(0, "end")
                self.entry_update_name.insert(0, s["name"])
                self.entry_update_age.delete(0, "end")
                self.entry_update_age.insert(0, s["age"])
                self.entry_update_marks.delete(0, "end")
                self.entry_update_marks.insert(0, s["marks"])
                messagebox.showinfo("Loaded", f"Loaded data for {s['name']}")
                return
        messagebox.showinfo("Not Found", "Student not found.")
    
    def update_student(self):
        """Update student information."""
        sid = self.entry_update_id.get().strip()
        try:
            sid = int(sid)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid numeric ID.")
            return
        
        students = load_students()
        for s in students:
            if s["id"] == sid:
                new_name = self.entry_update_name.get().strip()
                new_age = self.entry_update_age.get().strip()
                new_marks = self.entry_update_marks.get().strip()
                
                if new_name:
                    s["name"] = new_name
                if new_age.isdigit():
                    s["age"] = int(new_age)
                if new_marks.isdigit():
                    m = int(new_marks)
                    if m < 0 or m > 100:
                        messagebox.showerror("Error", "Marks must be 0–100.")
                        return
                    s["marks"] = m
                    s["grade"] = assign_grade(s["marks"])
                
                save_students(students)
                messagebox.showinfo("Updated", "Student updated successfully.")
                return
        messagebox.showinfo("Not Found", "Student not found.")
    
    def delete_student(self):
        """Delete a student."""
        name_query = self.entry_delete_name.get().strip().lower()
        id_query = self.entry_delete_id.get().strip()
        students = load_students()
        
        matches = []
        
        if id_query:
            try:
                sid = int(id_query)
                matches = [s for s in students if s["id"] == sid]
            except ValueError:
                messagebox.showerror("Error", "Invalid ID.")
                return
        elif name_query:
            matches = [s for s in students if name_query in s["name"].lower()]
        else:
            messagebox.showerror("Error", "Enter name or ID to delete.")
            return
        
        if not matches:
            messagebox.showinfo("Not Found", "No matching students found.")
            return
        
        if len(matches) > 1:
            msg = "Multiple students found:\n"
            for s in matches:
                msg += f"ID {s['id']} → {s['name']} ({s['marks']})\n"
            msg += "\nEnter ID to delete exactly."
            messagebox.showinfo("Multiple Matches", msg)
            return
        
        student = matches[0]
        
        if not messagebox.askyesno("Confirm", f"Delete {student['name']} (ID {student['id']})?"):
            return
        
        save_to_history(student)
        new_list = [s for s in students if s["id"] != student["id"]]
        save_students(new_list)
        
        messagebox.showinfo("Deleted", "Student moved to History.")
    
    def refresh_history(self):
        """Refresh the history view."""
        for widget in self.history_scroll_frame.winfo_children():
            widget.destroy()
        
        deleted_students = load_history()
        if not deleted_students:
            ctk.CTkLabel(
                self.history_scroll_frame,
                text="No deleted students in history.",
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=self.colors["text_secondary"]
            ).pack(pady=30)
            return
        
        # Header
        header_frame = ctk.CTkFrame(
            self.history_scroll_frame,
            fg_color=self.colors["danger"],
            corner_radius=10,
            border_width=2,
            border_color=self.colors["border"],
            height=60
        )
        header_frame.pack(fill="x", pady=(0, 15))
        header_frame.pack_propagate(False)
        
        headers = ["ID", "Name", "Age", "Grade", "Marks"]
        for i, header in enumerate(headers):
            ctk.CTkLabel(
                header_frame,
                text=header,
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color="white",
                width=200
            ).grid(row=0, column=i, padx=15, pady=15)
        
        # History rows
        for row in deleted_students:
            row_frame = ctk.CTkFrame(
                self.history_scroll_frame,
                fg_color=self.colors["secondary"],
                corner_radius=8,
                border_width=2,
                border_color=self.colors["border"]
            )
            row_frame.pack(fill="x", pady=5)
            
            for i, value in enumerate(row):
                ctk.CTkLabel(
                    row_frame,
                    text=value,
                    width=200,
                    font=ctk.CTkFont(size=14)
                ).grid(row=0, column=i, padx=15, pady=12)
    
    def analyze_data(self):
        """Analyze student data based on selected options."""
        students = load_students()
        if not students:
            messagebox.showinfo("No Data", "No student records available.")
            return
        
        # Check if any option is selected
        selected = [key for key, var in self.analysis_vars.items() if var.get()]
        if not selected:
            messagebox.showwarning("No Selection", "Please select at least one analysis option.")
            return
        
        # Clear previous analysis
        for widget in self.analyze_results_frame.winfo_children():
            widget.destroy()
        
        marks = [s["marks"] for s in students]
        avg = sum(marks) / len(marks)
        hi, lo = max(marks), min(marks)
        top_students = [s["name"] for s in students if s["marks"] == hi]
        low_students = [s["name"] for s in students if s["marks"] == lo]
        
        grade_dist = {}
        for s in students:
            grade_dist[s["grade"]] = grade_dist.get(s["grade"], 0) + 1
        
        pass_rate = (sum(1 for m in marks if m >= PASS_MARK) / len(marks)) * 100
        fail_rate = 100 - pass_rate
        
        # Show Statistics if selected
        if "statistics" in selected:
            stats_frame = ctk.CTkFrame(
                self.analyze_results_frame,
                fg_color=self.colors["secondary"],
                corner_radius=10,
                border_width=2,
                border_color=self.colors["border"]
            )
            stats_frame.pack(fill="x", padx=20, pady=15)
            
            ctk.CTkLabel(
                stats_frame,
                text="📈 Statistical Summary",
                font=ctk.CTkFont(size=20, weight="bold"),
                text_color=self.colors["accent"]
            ).pack(pady=15)
            
            stats_text = f"""
📚 Total Students: {len(students)}
📊 Average Marks: {avg:.2f}
🏆 Highest Marks: {hi} ({', '.join(top_students)})
📉 Lowest Marks: {lo} ({', '.join(low_students)})
✅ Pass Rate (≥ {PASS_MARK}): {pass_rate:.2f}%
❌ Fail Rate: {fail_rate:.2f}%
            """
            
            ctk.CTkLabel(
                stats_frame,
                text=stats_text,
                font=ctk.CTkFont(size=15),
                justify="left",
                text_color=self.colors["text_primary"]
            ).pack(pady=10, padx=20)
        
        # Charts Container
        if any(key in selected for key in ["grade_pie", "pass_fail", "marks_hist", "grade_bar"]):
            charts_frame = ctk.CTkFrame(
                self.analyze_results_frame,
                fg_color=self.colors["secondary"],
                corner_radius=10,
                border_width=2,
                border_color=self.colors["border"]
            )
            charts_frame.pack(fill="both", expand=True, padx=20, pady=15)
            
            chart_row = 0
            chart_col = 0
            
            try:
                # Grade Distribution Pie Chart
                if "grade_pie" in selected:
                    fig = Figure(figsize=(6, 5), facecolor='#2d3548')
                    ax = fig.add_subplot(111)
                    
                    grades_sorted = sorted(grade_dist.items())
                    labels = [f"Grade {g}" for g, _ in grades_sorted]
                    sizes = [count for _, count in grades_sorted]
                    colors = ['#10b981', '#4f46e5', '#f59e0b', '#ef4444', '#dc2626', '#991b1b']
                    
                    ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, 
                           colors=colors[:len(sizes)], textprops={'color': 'white', 'fontsize': 11})
                    ax.set_title('Grade Distribution', color='white', fontsize=14, fontweight='bold', pad=20)
                    
                    canvas = FigureCanvasTkAgg(fig, charts_frame)
                    canvas.draw()
                    canvas.get_tk_widget().grid(row=chart_row, column=chart_col, padx=15, pady=15, sticky="nsew")
                    
                    chart_col += 1
                    if chart_col > 1:
                        chart_col = 0
                        chart_row += 1
                
                # Pass/Fail Rate Pie Chart
                if "pass_fail" in selected:
                    fig = Figure(figsize=(6, 5), facecolor='#2d3548')
                    ax = fig.add_subplot(111)
                    
                    pass_fail = [pass_rate, fail_rate]
                    labels_pf = ['Pass', 'Fail']
                    colors_pf = ['#10b981', '#ef4444']
                    explode = (0.05, 0)
                    
                    ax.pie(pass_fail, labels=labels_pf, autopct='%1.1f%%', startangle=90, 
                           colors=colors_pf, explode=explode, textprops={'color': 'white', 'fontsize': 11})
                    ax.set_title(f'Pass/Fail Rate (Pass Mark: {PASS_MARK})', color='white', 
                                fontsize=14, fontweight='bold', pad=20)
                    
                    canvas = FigureCanvasTkAgg(fig, charts_frame)
                    canvas.draw()
                    canvas.get_tk_widget().grid(row=chart_row, column=chart_col, padx=15, pady=15, sticky="nsew")
                    
                    chart_col += 1
                    if chart_col > 1:
                        chart_col = 0
                        chart_row += 1
                
                # Marks Distribution Histogram
                if "marks_hist" in selected:
                    fig = Figure(figsize=(12, 5), facecolor='#2d3548')
                    ax = fig.add_subplot(111)
                    
                    bins = range(0, 101, 10)
                    ax.hist(marks, bins=bins, color='#4f46e5', edgecolor='white', alpha=0.8)
                    ax.axvline(avg, color='#10b981', linestyle='--', linewidth=2.5, label=f'Average: {avg:.2f}')
                    ax.axvline(PASS_MARK, color='#ef4444', linestyle='--', linewidth=2.5, label=f'Pass Mark: {PASS_MARK}')
                    ax.set_xlabel('Marks', color='white', fontsize=12, fontweight='bold')
                    ax.set_ylabel('Number of Students', color='white', fontsize=12, fontweight='bold')
                    ax.set_title('Marks Distribution', color='white', fontsize=14, fontweight='bold', pad=20)
                    ax.tick_params(colors='white')
                    ax.legend(facecolor='#2d3548', edgecolor='white', labelcolor='white')
                    for spine in ax.spines.values():
                        spine.set_color('white')
                    
                    canvas = FigureCanvasTkAgg(fig, charts_frame)
                    canvas.draw()
                    canvas.get_tk_widget().grid(row=chart_row, column=0, columnspan=2, padx=15, pady=15, sticky="nsew")
                    
                    chart_row += 1
                
                # Grade Distribution Bar Chart
                if "grade_bar" in selected:
                    fig = Figure(figsize=(12, 5), facecolor='#2d3548')
                    ax = fig.add_subplot(111)
                    
                    grades_sorted = sorted(grade_dist.items())
                    grade_labels = [g for g, _ in grades_sorted]
                    grade_counts = [count for _, count in grades_sorted]
                    bar_colors = ['#10b981', '#4f46e5', '#f59e0b', '#ef4444', '#dc2626', '#991b1b']
                    
                    bars = ax.bar(grade_labels, grade_counts, color=bar_colors[:len(grade_labels)], 
                                 edgecolor='white', alpha=0.85, width=0.6)
                    ax.set_xlabel('Grade', color='white', fontsize=12, fontweight='bold')
                    ax.set_ylabel('Number of Students', color='white', fontsize=12, fontweight='bold')
                    ax.set_title('Students per Grade', color='white', fontsize=14, fontweight='bold', pad=20)
                    ax.tick_params(colors='white')
                    for spine in ax.spines.values():
                        spine.set_color('white')
                    
                    # Add value labels on bars
                    for bar in bars:
                        height = bar.get_height()
                        ax.text(bar.get_x() + bar.get_width()/2., height,
                               f'{int(height)}',
                               ha='center', va='bottom', color='white', fontweight='bold', fontsize=11)
                    
                    canvas = FigureCanvasTkAgg(fig, charts_frame)
                    canvas.draw()
                    canvas.get_tk_widget().grid(row=chart_row, column=0, columnspan=2, padx=15, pady=15, sticky="nsew")
                
                # Configure grid weights
                for i in range(chart_row + 1):
                    charts_frame.grid_rowconfigure(i, weight=1)
                charts_frame.grid_columnconfigure(0, weight=1)
                charts_frame.grid_columnconfigure(1, weight=1)
                
            except Exception as e:
                messagebox.showerror("Chart Error", f"Could not generate charts: {str(e)}")
    
    def get_grade_color(self, grade: str) -> str:
        """Return color based on grade."""
        colors = {
            "A": "#10b981",
            "B": "#4f46e5",
            "C": "#f59e0b",
            "D": "#ef4444",
            "E": "#dc2626",
            "F": "#991b1b"
        }
        return colors.get(grade, "#6b7280")


# --------------------- Run Application ---------------------
if __name__ == "__main__":
    app = StudentManagementApp()
    app.mainloop()

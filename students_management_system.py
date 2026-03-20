
import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque


# ==============================
# DATA STRUCTURES
# ==============================
class Student:
    def __init__(self, student_id, name, program, year):
        self.student_id = student_id
        self.name = name
        self.program = program
        self.year = year
        self.next = None
        self.transcript = {}

    def add_semester_courses(self, semester, courses):
        self.transcript[semester] = {course: "N/A" for course in courses}


class LinkedList:
    def __init__(self):
        self.head = None

    def add_student(self, student):
        if self.head is None:
            self.head = student
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = student

    def search_student(self, student_id):
        current = self.head
        while current:
            if current.student_id == student_id:
                return current
            current = current.next
        return None

    def delete_student(self, student_id):
        current = self.head
        previous = None

        while current:
            if current.student_id == student_id:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                current.next = None
                return current
            previous = current
            current = current.next
        return None

    def get_all_students(self):
        students = []
        current = self.head
        while current:
            students.append(current)
            current = current.next
        return students


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.items:
            return self.items.pop()
        return None
    
    def peek_all(self):
        return self.items[::-1]


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.items:
            return self.items.popleft()
        return None

    def get_all(self):
        return list(self.items)

    def search_student(self, student_id):
        for student in self.items:
            if student.student_id == student_id:
                return student
        return None

    def remove_by_id(self, student_id):
        for i, student in enumerate(self.items):
            if student.student_id == student_id:
                temp = list(self.items)
                removed = temp.pop(i)
                self.items = deque(temp)
                return removed
        return None


# ==============================
# LOGIN SCREEN
# ==============================
class LoginWindow:
    def __init__(self, root, on_success_callback):
        self.root = root
        self.on_success = on_success_callback
        
        self.root.title("Evelyn Hone College - Login")
        self.root.geometry("400x500")
        self.root.configure(bg="#0F172A")
        
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width // 2) - (200)
        y = (screen_height // 2) - (250)
        self.root.geometry(f"400x500+{x}+{y}")
        
        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="EVELYN HONE", font=("Segoe UI", 24, "bold"), bg="#0F172A", fg="white").pack(pady=(80, 5))
        tk.Label(self.root, text="STUDENT PORTAL", font=("Segoe UI", 12), bg="#0F172A", fg="#94A3B8").pack(pady=(0, 40))

        card = tk.Frame(self.root, bg="#1E293B", padx=40, pady=40)
        card.pack(padx=20, fill="x")

        tk.Label(card, text="Sign In", font=("Segoe UI", 16, "bold"), bg="#1E293B", fg="white").pack(anchor="w", pady=(0, 20))

        tk.Label(card, text="Username", bg="#1E293B", fg="#CBD5E1").pack(anchor="w")
        self.user_entry = tk.Entry(card, bg="#0F172A", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 10))
        self.user_entry.pack(fill="x", ipady=8, pady=(5, 15))

        tk.Label(card, text="Password", bg="#1E293B", fg="#CBD5E1").pack(anchor="w")
        self.pass_entry = tk.Entry(card, bg="#0F172A", fg="white", insertbackground="white", relief="flat", font=("Segoe UI", 10), show="•")
        self.pass_entry.pack(fill="x", ipady=8, pady=(5, 20))

        tk.Button(card, text="LOGIN", bg="#2563EB", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", command=self.authenticate).pack(fill="x", ipady=10)

        tk.Label(self.root, text="© 2023 Registry Department", bg="#0F172A", fg="#475569").pack(side="bottom", pady=20)

    def authenticate(self):
        user = self.user_entry.get()
        pwd = self.pass_entry.get()
        if user == "admin" and pwd == "password":
            self.on_success()
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password.\n(Hint: admin / password)")


# ==============================
# MAIN APPLICATION
# ==============================
class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Evelyn Hone College - Student Portal")
        
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        
        self.COLORS = {
            "sidebar_bg": "#1E293B", "primary": "#2563EB", "success": "#10B981",
            "danger": "#EF4444", "warning": "#F59E0B", "bg_main": "#F1F5F9",
            "card_bg": "#FFFFFF", "text_main": "#0F172A", "text_secondary": "#64748B",
            "border": "#E2E8F0",
        }

        self.students_list = LinkedList()
        self.deleted_stack = Stack()
        self.registration_queue = Queue()

        self.setup_styles()
        self.build_modern_ui()
        self.load_sample_data()
        self.refresh_all_views()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Modern.Treeview", rowheight=40, font=("Segoe UI", 10), background="white", fieldbackground="white", borderwidth=0)
        style.configure("Modern.Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#F8FAFC", foreground=self.COLORS["text_secondary"])
        style.map("Modern.Treeview", background=[("selected", "#DBEAFE")], foreground=[("selected", "#1E40AF")])
        
        # Style for Tabs
        style.configure("TNotebook", background=self.COLORS["bg_main"], borderwidth=0)
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[20, 10], background="#E2E8F0", foreground=self.COLORS["text_main"])
        style.map("TNotebook.Tab", background=[("selected", self.COLORS["primary"])], foreground=[("selected", "white")])

    def build_modern_ui(self):
        self.main_container = tk.Frame(self.root, bg=self.COLORS["bg_main"])
        self.main_container.pack(fill="both", expand=True)
        self.build_sidebar()
        self.build_main_content()

    def build_sidebar(self):
        sidebar = tk.Frame(self.main_container, bg=self.COLORS["sidebar_bg"], width=320)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Header
        header_frame = tk.Frame(sidebar, bg=self.COLORS["sidebar_bg"], pady=20)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="EVELYN HONE", font=("Segoe UI", 18, "bold"), bg=self.COLORS["sidebar_bg"], fg="white").pack(anchor="w", padx=20)
        tk.Label(header_frame, text="Registry Dashboard", font=("Segoe UI", 10), bg=self.COLORS["sidebar_bg"], fg="#94A3B8").pack(anchor="w", padx=20)

        # Form Section
        self.build_sidebar_form(sidebar)
        self.build_sidebar_actions(sidebar)
        self.build_user_profile(sidebar)

    def build_sidebar_form(self, parent):
        form_container = tk.Frame(parent, bg=self.COLORS["sidebar_bg"])
        form_container.pack(fill="x", padx=20, pady=10)

        self.entries = {}
        fields = [("Student ID", "Auto-generated if empty"), ("Full Name", "Enter name"), ("Program", "Select program"), ("Year", "Select year")]

        for label, placeholder in fields:
            tk.Label(form_container, text=label, font=("Segoe UI", 9), bg=self.COLORS["sidebar_bg"], fg="white").pack(anchor="w", pady=(5, 2))

            if label == "Program":
                widget = ttk.Combobox(form_container, values=["Diploma in IT", "Diploma in CS", "Diploma in Cyber Security", "Diploma in Business"], state="readonly", font=("Segoe UI", 9))
            elif label == "Year":
                widget = ttk.Combobox(form_container, values=["1", "2", "3", "4"], state="readonly", font=("Segoe UI", 9))
            else:
                widget = tk.Entry(form_container, font=("Segoe UI", 10), bg="#0F172A", fg="white", insertbackground="white", relief="flat", bd=0)
                widget.config(highlightthickness=1, highlightbackground="#475569", highlightcolor=self.COLORS["primary"])

            widget.pack(fill="x", pady=(0, 8), ipady=6)
            self.entries[label] = widget

    def build_sidebar_actions(self, parent):
        action_container = tk.Frame(parent, bg=self.COLORS["sidebar_bg"])
        action_container.pack(fill="x", padx=20, pady=5)

        btn_style = {"font": ("Segoe UI", 9, "bold"), "bd": 0, "cursor": "hand2", "activeforeground": "white"}
        
        # --- MAIN BUTTONS YOU ASKED FOR ---
        
        # 1. Add to Pending Approvals
        tk.Label(action_container, text="ENROLLMENT TOOLS", bg=self.COLORS["sidebar_bg"], fg="#94A3B8", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(10, 5))
        tk.Button(action_container, text="➕ Add to Pending", bg=self.COLORS["primary"], fg="white", command=self.add_student_to_queue, **btn_style).pack(fill="x", pady=2, ipady=6)
        tk.Button(action_container, text="💾 Save Directly", bg=self.COLORS["success"], fg="white", command=self.add_student_direct, **btn_style).pack(fill="x", pady=2, ipady=6)

        # 2. Process Approvals (Buttons to move from Pending -> Registered)
        tk.Label(action_container, text="QUEUE ACTIONS", bg=self.COLORS["sidebar_bg"], fg="#94A3B8", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(15, 5))
        tk.Button(action_container, text="✅ Approve Selected", bg="#0F172A", fg="white", command=self.process_selected_queue_student, **btn_style).pack(fill="x", pady=2, ipady=4)
        tk.Button(action_container, text="⏭️ Process Next (FIFO)", bg="#0F172A", fg="white", command=self.process_next_in_queue, **btn_style).pack(fill="x", pady=2, ipady=4)

        # Record Management
        tk.Label(action_container, text="RECORD MANAGEMENT", bg=self.COLORS["sidebar_bg"], fg="#94A3B8", font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(15, 5))
        grid_frame = tk.Frame(action_container, bg=self.COLORS["sidebar_bg"])
        grid_frame.pack(fill="x", pady=2)
        
        tk.Button(grid_frame, text="🔍 Search", bg="#475569", fg="white", command=self.search_student, width=14, **btn_style).grid(row=0, column=0, padx=1, pady=1, sticky="ew")
        tk.Button(grid_frame, text="✏️ Update", bg="#475569", fg="white", command=self.update_student, width=14, **btn_style).grid(row=0, column=1, padx=1, pady=1, sticky="ew")
        tk.Button(grid_frame, text="❌ Delete", bg=self.COLORS["danger"], fg="white", command=self.delete_student, width=14, **btn_style).grid(row=1, column=0, padx=1, pady=1, sticky="ew")
        tk.Button(grid_frame, text="↩️ Undo", bg=self.COLORS["warning"], fg="white", command=self.undo_delete, width=14, **btn_style).grid(row=1, column=1, padx=1, pady=1, sticky="ew")
        
        grid_frame.grid_columnconfigure(0, weight=1)
        grid_frame.grid_columnconfigure(1, weight=1)

    def build_user_profile(self, parent):
        profile_frame = tk.Frame(parent, bg=self.COLORS["sidebar_bg"], pady=10)
        profile_frame.pack(side="bottom", fill="x")
        tk.Label(profile_frame, text="👤 Admin User", font=("Segoe UI", 10), bg=self.COLORS["sidebar_bg"], fg="#94A3B8").pack(anchor="w", padx=20, pady=5)
        tk.Label(profile_frame, text="Registry Department", font=("Segoe UI", 9), bg=self.COLORS["sidebar_bg"], fg="#94A3B8").pack(anchor="w", padx=20)

    def build_main_content(self):
        main_area = tk.Frame(self.main_container, bg=self.COLORS["bg_main"])
        main_area.pack(side="right", fill="both", expand=True)

        # Header
        header = tk.Frame(main_area, bg=self.COLORS["bg_main"], pady=20, padx=25)
        header.pack(fill="x")
        tk.Label(header, text="Dashboard Overview", font=("Segoe UI", 20, "bold"), bg=self.COLORS["bg_main"], fg=self.COLORS["text_main"]).pack(side="left")

        # Stats Cards Row
        self.build_stats_cards(main_area)

        # Tabbed View (Registered vs Pending)
        notebook = ttk.Notebook(main_area)
        notebook.pack(fill="both", expand=True, padx=25, pady=(0, 25))
        
        # Tab 1: Registered Students
        registered_tab = tk.Frame(notebook, bg="white")
        notebook.add(registered_tab, text="  Registered Students  ")
        self.build_registered_table(registered_tab)

        # Tab 2: Pending Approvals (The feature you wanted more visible)
        pending_tab = tk.Frame(notebook, bg="white")
        notebook.add(pending_tab, text="  ⏳ Pending Approvals  ")
        self.build_pending_table(pending_tab)

    def build_stats_cards(self, parent):
        stats_frame = tk.Frame(parent, bg=self.COLORS["bg_main"])
        stats_frame.pack(fill="x", padx=25, pady=(0, 15))

        self.stat_cards = {}
        cards = [
            ("total", "Total Students", "0", "#2563EB"),
            ("queue", "Pending Approvals", "0", "#F59E0B"),
            ("deleted", "Deleted Records", "0", "#EF4444"),
        ]

        for key, title, value, color in cards:
            card = tk.Frame(stats_frame, bg="white", padx=15, pady=15)
            card.pack(side="left", fill="x", expand=True, padx=(0, 10))
            tk.Frame(card, bg=color, height=4).pack(fill="x", anchor="n")
            tk.Label(card, text=title, font=("Segoe UI", 9), bg="white", fg=self.COLORS["text_secondary"]).pack(anchor="w", pady=(5, 0))
            val_label = tk.Label(card, text=value, font=("Segoe UI", 24, "bold"), bg="white", fg=self.COLORS["text_main"])
            val_label.pack(anchor="w")
            self.stat_cards[key] = val_label

    def build_registered_table(self, parent):
        # Table Header
        tbl_header = tk.Frame(parent, bg="white", pady=15, padx=20)
        tbl_header.pack(fill="x")
        tk.Label(tbl_header, text="All Registered Students", font=("Segoe UI", 12, "bold"), bg="white", fg=self.COLORS["text_main"]).pack(side="left")
        self.table_count_label = tk.Label(tbl_header, text="0 Records", font=("Segoe UI", 9), bg="white", fg=self.COLORS["text_secondary"])
        self.table_count_label.pack(side="right")

        tk.Frame(parent, bg=self.COLORS["border"], height=1).pack(fill="x")

        tree_frame = tk.Frame(parent, bg="white", padx=10, pady=10)
        tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Full Name", "Program", "Year")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", style="Modern.Treeview")
        
        self.tree.heading("ID", text="STUDENT ID")
        self.tree.heading("Full Name", text="FULL NAME")
        self.tree.heading("Program", text="PROGRAM")
        self.tree.heading("Year", text="YEAR")

        self.tree.column("ID", width=120, anchor="w")
        self.tree.column("Full Name", width=200, anchor="w")
        self.tree.column("Program", width=300, anchor="w")
        self.tree.column("Year", width=80, anchor="center")

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

    def build_pending_table(self, parent):
        # This is the new visible table for pending students
        lbl_frame = tk.Frame(parent, bg="white", pady=15, padx=20)
        lbl_frame.pack(fill="x")
        tk.Label(lbl_frame, text="Students Awaiting Approval", font=("Segoe UI", 12, "bold"), bg="white", fg=self.COLORS["text_main"]).pack(side="left")
        
        tk.Frame(parent, bg=self.COLORS["border"], height=1).pack(fill="x")

        tree_frame = tk.Frame(parent, bg="white", padx=10, pady=10)
        tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Full Name", "Program", "Year")
        self.pending_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", style="Modern.Treeview")
        
        self.pending_tree.heading("ID", text="STUDENT ID")
        self.pending_tree.heading("Full Name", text="FULL NAME")
        self.pending_tree.heading("Program", text="PROGRAM")
        self.pending_tree.heading("Year", text="YEAR")

        self.pending_tree.column("ID", width=120, anchor="w")
        self.pending_tree.column("Full Name", width=200, anchor="w")
        self.pending_tree.column("Program", width=300, anchor="w")
        self.pending_tree.column("Year", width=80, anchor="center")

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.pending_tree.yview)
        self.pending_tree.configure(yscrollcommand=scrollbar.set)

        self.pending_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # If user clicks a pending student, populate the form
        self.pending_tree.bind("<<TreeviewSelect>>", self.on_pending_tree_select)

    # ==============================
    # LOGIC & HELPERS
    # ==============================
    def generate_student_id(self):
        count = len(self.students_list.get_all_students()) + len(self.registration_queue.get_all()) + 1
        return f"UNI{count:03d}"

    def get_form_data(self):
        sid = self.entries["Student ID"].get().strip()
        name = self.entries["Full Name"].get().strip()
        program = self.entries["Program"].get().strip()
        year = self.entries["Year"].get().strip()

        if not name or not program or not year:
            messagebox.showwarning("Input Error", "Please fill in Full Name, Program, and Year.")
            return None

        if not sid:
            sid = self.generate_student_id()

        return sid, name, program, year

    def assign_default_courses(self, student):
        if "Semester 1" not in student.transcript:
            student.add_semester_courses("Semester 1", ["Introduction to Programming", "Mathematics for IT", "Computer Networks"])

    def clear_fields(self):
        for widget in self.entries.values():
            if isinstance(widget, ttk.Combobox): widget.set("")
            else: widget.delete(0, "end")
        self.tree.selection_remove(self.tree.selection())
        self.pending_tree.selection_remove(self.pending_tree.selection())

    def populate_fields(self, student):
        self.clear_fields()
        self.entries["Student ID"].insert(0, student.student_id)
        self.entries["Full Name"].insert(0, student.name)
        self.entries["Program"].set(student.program)
        self.entries["Year"].set(student.year)

    def refresh_all_views(self):
        self.display_all_students()
        self.display_pending_students()
        self.update_stats()
        self.clear_fields()

    def update_stats(self):
        self.stat_cards["total"].config(text=str(len(self.students_list.get_all_students())))
        self.stat_cards["queue"].config(text=str(len(self.registration_queue.get_all())))
        self.stat_cards["deleted"].config(text=str(len(self.deleted_stack.items)))

    # ==============================
    # EVENTS
    # ==============================
    def on_tree_select(self, event=None):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            student = self.students_list.search_student(values[0])
            if student: self.populate_fields(student)

    def on_pending_tree_select(self, event=None):
        selected = self.pending_tree.focus()
        if selected:
            values = self.pending_tree.item(selected, "values")
            student = self.registration_queue.search_student(values[0])
            if student: self.populate_fields(student)

    # ==============================
    # ACTION FUNCTIONS
    # ==============================
    def add_student_direct(self):
        data = self.get_form_data()
        if not data: return
        sid, name, program, year = data
        if self.students_list.search_student(sid):
            messagebox.showwarning("Duplicate", "Student ID already exists.")
            return

        student = Student(sid, name, program, year)
        self.assign_default_courses(student)
        self.students_list.add_student(student)
        self.refresh_all_views()
        messagebox.showinfo("Success", f"Student {sid} enrolled successfully.")

    def add_student_to_queue(self):
        """Adds student to the pending approvals list."""
        data = self.get_form_data()
        if not data: return
        sid, name, program, year = data

        if self.registration_queue.search_student(sid):
            messagebox.showwarning("Duplicate", "Student is already pending approval.")
            return

        student = Student(sid, name, program, year)
        self.registration_queue.enqueue(student)
        self.refresh_all_views()
        messagebox.showinfo("Added to Queue", f"Student {sid} added to Pending Approvals.")

    def process_selected_queue_student(self):
        """Approves the student selected in the Pending tab."""
        selected = self.pending_tree.focus()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a student from the 'Pending Approvals' tab.")
            return

        values = self.pending_tree.item(selected, "values")
        sid = values[0]
        
        student = self.registration_queue.remove_by_id(sid)
        if student:
            self.assign_default_courses(student)
            self.students_list.add_student(student)
            self.refresh_all_views()
            messagebox.showinfo("Approved", f"Student {sid} has been registered.")

    def process_next_in_queue(self):
        """Processes the first student in the queue."""
        student = self.registration_queue.dequeue()
        if not student:
            messagebox.showwarning("Empty Queue", "No students pending approval.")
            return

        self.assign_default_courses(student)
        self.students_list.add_student(student)
        self.refresh_all_views()
        messagebox.showinfo("Processed", f"Processed next student: {student.student_id}")

    def search_student(self):
        sid = self.entries["Student ID"].get().strip()
        if not sid: return

        # Search in Registered
        student = self.students_list.search_student(sid)
        if student:
            self.populate_fields(student)
            return

        # Search in Pending
        student = self.registration_queue.search_student(sid)
        if student:
            self.populate_fields(student)
            messagebox.showinfo("Found", "Student found in Pending Approvals.")
        else:
            messagebox.showwarning("Not Found", "Student not found.")

    def update_student(self):
        sid = self.entries["Student ID"].get().strip()
        if not sid: return

        student = self.students_list.search_student(sid)
        if not student:
            # Check if in queue
            if self.registration_queue.search_student(sid):
                 messagebox.showinfo("Info", "Cannot update student while in Pending queue. Delete and re-add if necessary.")
                 return
            messagebox.showwarning("Error", "Student not found.")
            return

        student.name = self.entries["Full Name"].get().strip()
        student.program = self.entries["Program"].get().strip()
        student.year = self.entries["Year"].get().strip()
        self.refresh_all_views()
        messagebox.showinfo("Updated", "Record updated.")

    def delete_student(self):
        sid = self.entries["Student ID"].get().strip()
        if not sid: return

        if messagebox.askyesno("Confirm", f"Delete student {sid}?"):
            student = self.students_list.delete_student(sid)
            if student:
                self.deleted_stack.push(student)
                self.refresh_all_views()
                messagebox.showinfo("Deleted", "Student deleted.")

    def undo_delete(self):
        student = self.deleted_stack.pop()
        if student:
            self.students_list.add_student(student)
            self.refresh_all_views()
            messagebox.showinfo("Restored", "Student restored.")

    def display_all_students(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for s in self.students_list.get_all_students():
            self.tree.insert("", "end", values=(s.student_id, s.name, s.program, s.year))
        self.table_count_label.config(text=f"{len(self.students_list.get_all_students())} Records")

    def display_pending_students(self):
        for item in self.pending_tree.get_children():
            self.pending_tree.delete(item)
        for s in self.registration_queue.get_all():
            self.pending_tree.insert("", "end", values=(s.student_id, s.name, s.program, s.year))

    def load_sample_data(self):
        self.students_list.add_student(Student("UNI001", "Alice Banda", "Diploma in IT", "1"))
        self.students_list.add_student(Student("UNI002", "Brian Chanda", "Diploma in CS", "2"))
        # Sample Pending Data
        self.registration_queue.enqueue(Student("UNI003", "Clara Phiri", "Diploma in IT", "1"))
        self.registration_queue.enqueue(Student("UNI004", "David Zulu", "Diploma in Business", "1"))


# ==============================
# MAIN LAUNCHER
# ==============================
if __name__ == "__main__":
    root = tk.Tk()
    
    def start_app():
        for widget in root.winfo_children():
            widget.destroy()
        app = StudentManagementSystem(root)

    login = LoginWindow(root, start_app)
    root.mainloop()
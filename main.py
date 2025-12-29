import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from BKT import BayesianKnowledgeTracer, questions  # Importing the tracer and the question data

class PYQMasterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PYQ Master - Intelligent Privacy Coach")
        self.geometry("900x700")
        self.configure(bg="#1e1e2e") # Dark premium background
        
        # Styles
        self.setup_styles()

        # State
        self.tracer = BayesianKnowledgeTracer()
        self.current_question_index = 0
        # Filter questions that are essentially "fresh" (ignore any pre-filled results from the import if any)
        # We will work with a local copy to store results for this session
        self.session_questions = [q.copy() for q in questions] 
        # Reset results in our session copy just in case
        for q in self.session_questions:
            if 'result' in q:
                del q['result']

        # Container for screens
        self.container = tk.Frame(self, bg="#1e1e2e")
        self.container.pack(fill="both", expand=True)

        self.frames = {}
        
        # Initialize Screens
        for F in (WelcomeScreen, SubjectScreen, QuizVariableScreen, ScoreScreen):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("WelcomeScreen")

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colors
        bg_color = "#1e1e2e"
        fg_color = "#cdd6f4"
        accent_color = "#89b4fa"
        button_bg = "#313244"
        button_fg = "#ffffff"
        active_bg = "#45475a"

        style.configure("TFrame", background=bg_color)
        style.configure("TLabel", background=bg_color, foreground=fg_color, font=("Segoe UI", 12))
        style.configure("Header.TLabel", font=("Segoe UI", 24, "bold"), foreground=accent_color)
        style.configure("SubHeader.TLabel", font=("Segoe UI", 16), foreground="#a6adc8")
        
        style.configure("TButton", 
                        font=("Segoe UI", 11), 
                        padding=10, 
                        background=button_bg, 
                        foreground=button_fg,
                        borderwidth=0)
        style.map("TButton", 
                  background=[('active', active_bg)], 
                  foreground=[('active', "#ffffff")])

        # Custom class for option buttons to make them look distinct
        style.configure("Option.TButton", font=("Segoe UI", 12), padding=15, width=40, anchor="w")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()
        # If it's the score screen, refresh the data
        if page_name == "ScoreScreen":
            frame.update_scores()

    def start_quiz(self):
        self.current_question_index = 0
        self.show_frame("QuizVariableScreen")
        self.frames["QuizVariableScreen"].load_question(self.current_question_index)

    def process_answer(self, question_idx, selected_option):
        # Update logic
        q = self.session_questions[question_idx]
        is_correct = (selected_option == q['correct'])
        q['result'] = 1 if is_correct else 0
        
        # Update BKT Model
        self.tracer.process_question(q['tags'], is_correct)
        
        # Move to next
        self.current_question_index += 1
        if self.current_question_index < len(self.session_questions):
            self.frames["QuizVariableScreen"].load_question(self.current_question_index)
        else:
            messagebox.showinfo("Quiz Completed", "You have finished the questions! Let's check your performance.")
            self.show_frame("ScoreScreen")


class WelcomeScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2e")
        self.controller = controller
        
        center_frame = tk.Frame(self, bg="#1e1e2e")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        lbl_title = ttk.Label(center_frame, text="PYQ Master", style="Header.TLabel")
        lbl_title.pack(pady=20)
        
        lbl_sub = ttk.Label(center_frame, text="Your Personal AI Physics Coach", style="SubHeader.TLabel")
        lbl_sub.pack(pady=(0, 40))

        btn_frame = tk.Frame(center_frame, bg="#1e1e2e")
        btn_frame.pack()

        btn_physics = ttk.Button(btn_frame, text="Physics", command=lambda: controller.show_frame("SubjectScreen"))
        btn_physics.pack(side="left", padx=10, ipadx=20, ipady=10)

        btn_analytics = ttk.Button(btn_frame, text="Analytics", command=lambda: controller.show_frame("ScoreScreen"))
        btn_analytics.pack(side="left", padx=10, ipadx=20, ipady=10)

class SubjectScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2e")
        self.controller = controller
        
        tk.Button(self, text="← Back", command=lambda: controller.show_frame("WelcomeScreen"), 
                  bg="#313244", fg="white", bd=0, font=("Segoe UI", 10)).pack(anchor="nw", padx=20, pady=20)

        center_frame = tk.Frame(self, bg="#1e1e2e")
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        lbl_title = ttk.Label(center_frame, text="Select Mode", style="Header.TLabel")
        lbl_title.pack(pady=30)

        btn_pyq = ttk.Button(center_frame, text="Attempt Previous Year Questions (PYQ)", 
                             command=lambda: controller.start_quiz())
        btn_pyq.pack(pady=10, ipadx=20, ipady=5)

class QuizVariableScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2e")
        self.controller = controller
        
        # Top Bar
        top_bar = tk.Frame(self, bg="#1e1e2e")
        top_bar.pack(fill="x", padx=20, pady=20)
        
        btn_menu = tk.Button(top_bar, text="Menu", command=lambda: controller.show_frame("SubjectScreen"),
                             bg="#f38ba8", fg="#11111b", bd=0, font=("Segoe UI", 10, "bold"))
        btn_menu.pack(side="left")
        
        self.lbl_progress = ttk.Label(top_bar, text="Question 1/20", style="TLabel")
        self.lbl_progress.pack(side="right")

        # Question Area
        self.q_container = tk.Frame(self, bg="#1e1e2e")
        self.q_container.pack(fill="both", expand=True, padx=50, pady=10)

        # Status Label
        self.lbl_status = tk.Label(self.q_container, text="", font=("Segoe UI", 10, "italic"), bg="#1e1e2e", fg="#a6adc8")
        self.lbl_status.place(relx=1.0, rely=0.0, anchor="ne")

        self.lbl_question = tk.Label(self.q_container, text="", font=("Segoe UI", 14), 
                                     wraplength=800, justify="left", bg="#1e1e2e", fg="#ffffff")
        self.lbl_question.pack(pady=(30, 30), anchor="w")

        # Options Area
        self.options_frame = tk.Frame(self.q_container, bg="#1e1e2e")
        self.options_frame.pack(fill="x")
        
        self.btn_opts = {}
        for opt in ['A', 'B', 'C', 'D']:
            # Using tk.Button for better wrapping support
            btn = tk.Button(self.options_frame, text="", 
                            font=("Segoe UI", 12),
                            bg="#313244", fg="#ffffff",
                            activebackground="#45475a", activeforeground="#ffffff",
                            bd=0, padx=15, pady=10,
                            wraplength=750, justify="left", anchor="w",
                            command=lambda o=opt: self.submit_answer(o))
            btn.pack(pady=5, fill="x")
            self.btn_opts[opt] = btn

        # Navigation Bar
        nav_bar = tk.Frame(self, bg="#1e1e2e")
        nav_bar.pack(side="bottom", fill="x", padx=50, pady=(0, 30))
        
        self.btn_prev = tk.Button(nav_bar, text="← Previous", command=self.prev_question,
                                  bg="#45475a", fg="white", bd=0, font=("Segoe UI", 11), width=15)
        self.btn_prev.pack(side="left")
        
        self.btn_retry = tk.Button(nav_bar, text="⟳ Retry", command=self.retry_question,
                                  bg="#89b4fa", fg="#1e1e2e", bd=0, font=("Segoe UI", 11, "bold"), width=15)
        
        self.btn_next = tk.Button(nav_bar, text="Skip / Next →", command=self.next_question,
                                  bg="#45475a", fg="white", bd=0, font=("Segoe UI", 11), width=15)
        self.btn_next.pack(side="right")

    def load_question(self, index):
        q = self.controller.session_questions[index]
        total = len(self.controller.session_questions)
        
        self.lbl_progress.config(text=f"Question {index + 1}/{total}")
        self.lbl_question.config(text=f"Q{index+1}. {q['question']}")
        
        attempted = 'result' in q
        
        # Reset Buttons first
        for key, btn in self.btn_opts.items():
            val = q['options'][key]
            btn.config(text=f"{key}. {val}", state="normal", bg="#313244", fg="#ffffff")
        
        if attempted:
            res_text = "Correct" if q['result'] == 1 else "Incorrect"
            color = "#a6e3a1" if q['result'] == 1 else "#f38ba8"
            self.lbl_status.config(text=f"Attempted: {res_text}", fg=color)
            
            # Show Retry Button
            self.btn_retry.pack(side="left", padx=20)
            
            # Disable buttons and highlight correct answer
            for key, btn in self.btn_opts.items():
                btn.config(state="disabled")
                if key == q['correct']:
                    btn.config(bg="#a6e3a1", fg="#1e1e2e") # Highlight Correct
                elif q['result'] == 0:
                     # If we wanted to highlight what they picked we'd need to store it. 
                     # For now just showing correct is good.
                     pass
        else:
            self.lbl_status.config(text="Not Attempted", fg="#a6adc8")
            self.btn_retry.pack_forget()

        # Manage Nav Buttons
        self.btn_prev.config(state="normal" if index > 0 else "disabled")
        self.btn_next.config(text="Finish" if index == total - 1 else "Skip / Next →")

    def retry_question(self):
        idx = self.controller.current_question_index
        q = self.controller.session_questions[idx]
        if 'result' in q:
            del q['result']
            # Reload to reset UI
            self.load_question(idx)

    def next_question(self):
        # Move to next without answering
        index = self.controller.current_question_index
        total = len(self.controller.session_questions)
        
        if index < total - 1:
            self.controller.current_question_index += 1
            self.load_question(self.controller.current_question_index)
        else:
            messagebox.showinfo("Quiz Completed", "You have reached the end of the questions.")
            self.controller.show_frame("ScoreScreen")

    def prev_question(self):
        if self.controller.current_question_index > 0:
            self.controller.current_question_index -= 1
            self.load_question(self.controller.current_question_index)

    def submit_answer(self, option):
        # Check correctness locally first for feedback
        idx = self.controller.current_question_index
        q = self.controller.session_questions[idx]
        correct_ans = q['correct']
        
        if option == correct_ans:
            messagebox.showinfo("Result", "Correct! 🎉\nWell done.")
        else:
            messagebox.showerror("Result", f"Incorrect 😕\nThe correct answer is Option {correct_ans}")
            
        self.controller.process_answer(idx, option)

class ScoreScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2e")
        self.controller = controller
        
        # Header
        header_frame = tk.Frame(self, bg="#1e1e2e")
        header_frame.pack(fill="x", padx=20, pady=20)

        tk.Button(header_frame, text="← Home", command=lambda: controller.show_frame("WelcomeScreen"), 
                  bg="#313244", fg="white", bd=0, font=("Segoe UI", 10)).pack(side="left")
        
        ttk.Label(header_frame, text="Knowledge Mastery Report", style="Header.TLabel").pack(side="left", padx=20)

        # Controls
        ctrl_frame = tk.Frame(self, bg="#1e1e2e")
        ctrl_frame.pack(fill="x", padx=40, pady=10)
        
        ttk.Button(ctrl_frame, text="Sort by Score", command=lambda: self.sort_data("score")).pack(side="left", padx=5)
        ttk.Button(ctrl_frame, text="Sort A-Z", command=lambda: self.sort_data("alpha")).pack(side="left", padx=5)

        # Content Area (Stacking Treeview and Empty Label)
        self.content_frame = tk.Frame(self, bg="#1e1e2e")
        self.content_frame.pack(fill="both", expand=True, padx=40, pady=10)

        # Empty State Label
        self.lbl_empty = ttk.Label(self.content_frame, text="No questions attempted yet.\nGo back to Physics > PYQ to start learning!", style="SubHeader.TLabel", justify="center")
        
        # Treeview
        self.tree_frame = tk.Frame(self.content_frame, bg="#1e1e2e")
        
        self.tree = ttk.Treeview(self.tree_frame, columns=("Topic", "Mastery", "Status"), show="headings", height=15)
        self.tree.heading("Topic", text="Topic")
        self.tree.heading("Mastery", text="Mastery Probability")
        self.tree.heading("Status", text="Status")
        
        self.tree.column("Topic", width=300)
        self.tree.column("Mastery", width=150, anchor="center")
        self.tree.column("Status", width=150, anchor="center")
        
        self.tree.pack(side="left", fill="both", expand=True)
        
        scrollbar = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

    def update_scores(self):
        # Clear existing
        for i in self.tree.get_children():
            self.tree.delete(i)
            
        data = self.controller.tracer.knowledge_state
        
        if not data:
            self.tree_frame.pack_forget()
            self.lbl_empty.pack(fill="both", expand=True, pady=100)
        else:
            self.lbl_empty.pack_forget()
            self.tree_frame.pack(fill="both", expand=True)
            
            # Fetch data from BKT
            self.data_rows = []
            for tag, score in data.items():
                status = "Strong" if score >= 0.75 else ("Average" if score >= 0.45 else "Weak")
                self.data_rows.append({"Topic": tag, "Mastery": score, "Status": status})
                
            self.sort_data("score") # Default sort

    def sort_data(self, criteria):
        if criteria == "score":
            self.data_rows.sort(key=lambda x: x['Mastery'], reverse=True) # Descending score
        elif criteria == "alpha":
            self.data_rows.sort(key=lambda x: x['Topic'])
            
        # Refresh Tree
        for i in self.tree.get_children():
            self.tree.delete(i)
            
        for row in self.data_rows:
            # Format percentage for display
            display_score = f"{row['Mastery']:.1%}"
            self.tree.insert("", "end", values=(row['Topic'], display_score, row['Status']))

if __name__ == "__main__":
    app = PYQMasterApp()
    app.mainloop()

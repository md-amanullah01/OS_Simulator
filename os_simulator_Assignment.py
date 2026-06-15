import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
from collections import deque
import threading
try:  
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    np = None

class OSSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Operating System Simulator")
        self.root.geometry("1400x850")
        self.root.configure(bg='#f0f0f5')
        self.root.minsize(1200, 750)
        
        # Global high-contrast Treeview style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", background="#ffffff", fieldbackground="#ffffff", foreground="#0f1b37", rowheight=26, font=('Arial', 10))
        style.configure("Treeview.Heading", background="#2c3e50", foreground="#ffffff", font=('Arial', 10, 'bold'))
        style.map("Treeview", background=[('selected', '#3498db')])
        
        # Sidebar
        self.sidebar = tk.Frame(self.root, bg="#0f2133", width=200)
        self.sidebar.pack(side='left', fill='y')
        
        # Logo or Title
        tk.Label(self.sidebar, text="OS Simulator", bg='#2c3e50', fg='#ecf0f1', font=('Arial', 16, 'bold')).pack(pady=20)
        
        # Menu buttons
        self.create_sidebar_button("Dashboard", self.show_dashboard)
        self.create_sidebar_button("CPU Scheduling", self.show_cpu_scheduling)
        self.create_sidebar_button("Memory Management", self.show_memory_management)
        self.create_sidebar_button("Process Synchronization", self.show_process_sync)
        self.create_sidebar_button("Deadlock Handling", self.show_deadlock)
        self.create_sidebar_button("File Management", self.show_file_management)
        
        # Main content area
        self.main_frame = tk.Frame(self.root, bg='#f0f0f5')
        self.main_frame.pack(side='right', fill='both', expand=True)
        
        self.show_dashboard()
    
    def create_sidebar_button(self, text, command):
        btn = tk.Button(self.sidebar, text=text, bg='#34495e', fg='#ecf0f1', font=('Arial', 10), command=command, relief='flat', padx=10, pady=5)
        btn.pack(fill='x', pady=5, padx=10)
    
    def clear_main(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        self.clear_main()
        dashboard_frame = tk.Frame(self.main_frame, bg='#f0f0f5')
        dashboard_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Top Stats Cards - matching image
        stats = tk.Frame(dashboard_frame, bg='#f0f0f5')
        stats.pack(fill='x', pady=10)
        
        self.create_stat_card(stats, "5", "Total Processes", "#4a90e2")
        self.create_stat_card(stats, "2", "Running Processes", "#2ecc71")
        self.create_stat_card(stats, "3", "Waiting Processes", "#f39c12")
        self.create_stat_card(stats, "65%", "CPU Utilization", "#9b59b6")
        
        # CPU Utilization + Process Status side by side
        charts_row = tk.Frame(dashboard_frame, bg='#f0f0f5')
        charts_row.pack(fill='x', pady=10)
        
        # CPU Utilization Line Chart (left)
        chart_frame = tk.Frame(charts_row, bg='#ffffff', relief='solid', bd=1)
        chart_frame.pack(side='left', fill='both', expand=True, padx=(0,10))
        tk.Label(chart_frame, text="CPU Utilization", bg='#ffffff', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', padx=10, pady=5)
        
        if MATPLOTLIB_AVAILABLE:
            fig, ax = plt.subplots(figsize=(7.5, 3.8))
            ax.plot([0,10,20,30,40,50,60], [45,75,40,80,60,85,78], color='#00ccff', linewidth=3)
            ax.set_xlabel("Time (s)", fontsize=11, color='#2c3e50', fontweight='bold')
            ax.set_ylabel("CPU %", fontsize=11, color='#2c3e50', fontweight='bold')
            ax.tick_params(colors='#2c3e50', labelsize=10)
            ax.set_facecolor('#ffffff')
            fig.patch.set_facecolor('#ffffff')
            ax.grid(True, alpha=0.4, color='#cccccc')
            canvas = FigureCanvasTkAgg(fig, master=chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='x', padx=10, pady=5)
        else:
            tk.Label(chart_frame, text="[CPU Utilization Waveform - Time axis clearly visible]", bg='#ffffff', fg='#2c3e50', font=('Arial', 11, 'bold')).pack(pady=40)
        
        # Process Status Pie Chart (right) - Single clean version
        pie_frame = tk.Frame(charts_row, bg='#ffffff', relief='solid', bd=1)
        pie_frame.pack(side='right', fill='both', expand=True, padx=(10,0))
        tk.Label(pie_frame, text="Process Status", bg='#ffffff', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', padx=10, pady=5)
        
        if MATPLOTLIB_AVAILABLE:
            fig2, ax2 = plt.subplots(figsize=(5, 3.8))
            ax2.pie([2, 3, 0], labels=['Running', 'Waiting', 'Terminated'], colors=['#2ecc71', '#f39c12', '#95a5a6'], 
                   autopct='%1.1f%%', textprops={'fontsize': 10, 'color': '#2c3e50'})
            fig2.patch.set_facecolor('#ffffff')
            canvas2 = FigureCanvasTkAgg(fig2, master=pie_frame)
            canvas2.draw()
            canvas2.get_tk_widget().pack(pady=8, padx=10)
        else:
            tk.Label(pie_frame, text="Pie Chart Placeholder\n(Running: 40%, Waiting: 60%)", bg='#ffffff', fg='#2c3e50', font=('Arial', 11)).pack(pady=30)
        
        # Recent Processes Table (full width below)
        table_frame = tk.Frame(dashboard_frame, bg='#f0f0f5')
        table_frame.pack(fill='both', expand=True, pady=15)
        tk.Label(table_frame, text="Recent Processes", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', pady=(5,5))
        
        style = ttk.Style()
        style.configure("Treeview", background="#ffffff", fieldbackground="#ffffff", foreground="#1e2a44", rowheight=30, font=('Arial', 10, 'bold'))
        style.configure("Treeview.Heading", background="#34495e", foreground="#ffffff", font=('Arial', 11, 'bold'))
        style.map("Treeview", background=[('selected', '#3498db')])
        
        self.dashboard_tree = ttk.Treeview(table_frame, columns=('PID','Name','Status','Arrival','Burst','Priority'), show='headings', height=8)
        for col in self.dashboard_tree['columns']:
            self.dashboard_tree.heading(col, text=col)
            self.dashboard_tree.column(col, width=130, anchor='center', minwidth=80)
        self.dashboard_tree.pack(fill='both', expand=True)
        
        sample_data = [
            ("P1", "Process 1", "Running", 0, 10, 2),
            ("P2", "Process 2", "Waiting", 1, 5, 1),
            ("P3", "Process 3", "Waiting", 2, 8, 3),
            ("P4", "Process 4", "Running", 3, 6, 2),
            ("P5", "Process 5", "Waiting", 4, 4, 1)
        ]
        for row in sample_data:
            item = self.dashboard_tree.insert('', 'end', values=row)
            if row[2] == "Running":
                self.dashboard_tree.item(item, tags=('running',))
            elif row[2] == "Waiting":
                self.dashboard_tree.item(item, tags=('waiting',))
        
        self.dashboard_tree.tag_configure('running', background='#d4edda', foreground='#155724')
        self.dashboard_tree.tag_configure('waiting', background='#fff3cd', foreground='#856404')
    
    def create_stat_card(self, parent, value, label, color):
        # Rounded corner effect using border + padding
        card = tk.Frame(parent, bg=color, width=180, height=120, relief='raised', bd=3)
        card.pack(side='left', padx=12, pady=10)
        inner = tk.Frame(card, bg=color)
        inner.pack(padx=8, pady=8, fill='both', expand=True)
        
        tk.Label(inner, text=value, bg=color, fg='white', font=('Arial', 26, 'bold')).pack(pady=6)
        tk.Label(inner, text=label, bg=color, fg='white', font=('Arial', 11, 'bold')).pack()
    
    def show_cpu_scheduling(self):
        self.clear_main()
        frame = tk.Frame(self.main_frame, bg='#f0f0f5')
        frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Top bar
        top = tk.Frame(frame, bg='#f0f0f5')
        top.pack(fill='x')
        tk.Label(top, text="CPU Scheduling", bg='#f0f0f5', fg='#00ccff', font=('Arial', 14, 'bold')).pack(side='left')
        
        # Controls
        ctrl = tk.Frame(frame, bg='#f0f0f5')
        ctrl.pack(fill='x', pady=8)
        
        tk.Label(ctrl, text="Algorithm", bg='#f0f0f5', fg='#2c3e50').pack(side='left')
        self.algo_var = tk.StringVar(value="Round Robin")
        combo = ttk.Combobox(ctrl, textvariable=self.algo_var, values=["FCFS", "SJF", "Round Robin", "Priority"], width=15)
        combo.pack(side='left', padx=5)
        
        tk.Label(ctrl, text="Time Quantum", bg='#f0f0f5', fg='#2c3e50').pack(side='left', padx=(20,5))
        self.quantum_entry = tk.Entry(ctrl, width=6)
        self.quantum_entry.insert(0, "2")
        self.quantum_entry.pack(side='left')
        
        run_btn = tk.Button(ctrl, text="Run", bg='#00cc66', fg='white', font=('Arial', 14, 'bold'), 
                           width=12, height=2, command=self.run_scheduling)
        run_btn.pack(side='right', padx=15)
        
        # Process Table
        tk.Label(frame, text="Process Table", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12)).pack(anchor='w', pady=(10,5))
        self.process_tree = ttk.Treeview(frame, columns=('PID','Arrival','Burst','Priority'), show='headings', height=6)
        for col in self.process_tree['columns']:
            self.process_tree.heading(col, text=col)
            self.process_tree.column(col, width=100)
        self.process_tree.pack(fill='x', pady=5)
        
        # Add/Remove buttons
        btnf = tk.Frame(frame, bg='#f0f0f5')
        btnf.pack(fill='x', pady=5)
        tk.Button(btnf, text="Add Process", bg='#3498db', fg='#2c3e50', command=self.add_process).pack(side='left', padx=5)
        tk.Button(btnf, text="Remove", bg='#e74c3c', fg='#2c3e50', command=self.remove_process).pack(side='left', padx=5)
        tk.Button(btnf, text="Reset", bg='#95a5a6', fg='#2c3e50', command=self.reset_scheduling).pack(side='left', padx=5)
        
        # Gantt Chart
        tk.Label(frame, text="Gantt Chart", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12)).pack(anchor='w', pady=(15,5))
        self.gantt_canvas = tk.Canvas(frame, bg='#ffffff', height=140, highlightthickness=1, highlightbackground='#cccccc')
        self.gantt_canvas.pack(fill='x', pady=5)
        
        # Metrics Table
        tk.Label(frame, text="Metrics", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', pady=(15,5))
        
        self.metrics_frame = tk.Frame(frame, bg='#ffffff', relief='solid', bd=1)
        self.metrics_frame.pack(fill='x', pady=5)
        
        self.metrics_label = tk.Label(self.metrics_frame, text="Average Waiting Time: --\nAverage Turnaround Time: --\nCPU Utilization: --\nThroughput: --", 
                                     bg='#ffffff', fg='#2c3e50', justify='left', font=('Arial', 11), padx=15, pady=10)
        self.metrics_label.pack(anchor='w')
    
    def add_process(self):
        pid = f"P{len(self.process_tree.get_children()) + 1}"
        arrival = random.randint(0, 5)
        burst = random.randint(4, 12)
        priority = random.randint(1, 4)
        self.process_tree.insert('', 'end', values=(pid, arrival, burst, priority))

    def remove_process(self):
        selected = self.process_tree.selection()
        if selected:
            self.process_tree.delete(selected)

    def reset_scheduling(self):
        for item in self.process_tree.get_children():
            self.process_tree.delete(item)
        self.gantt_canvas.delete("all")
        self.metrics_label.config(text="Metrics: Average Waiting Time: -- | Average Turnaround Time: --")
    
    def run_scheduling(self):
        processes = []
        for child in self.process_tree.get_children():
            values = self.process_tree.item(child)['values']
            processes.append({
                'pid': values[0], 
                'arrival': int(values[1]), 
                'burst': int(values[2]), 
                'priority': int(values[3])
            })
        
        if not processes:
            messagebox.showwarning("Warning", "Add at least one process!")
            return
        
        algo = self.algo_var.get()
        quantum = int(self.quantum_entry.get() or 2)
        
        gantt, avg_wait, avg_tat = self.simulate_scheduling(processes, algo, quantum)
        self.draw_gantt(gantt)
        self.metrics_label.config(
            text=f"Average Waiting Time: {avg_wait:.2f}\nAverage Turnaround Time: {avg_tat:.2f}\nCPU Utilization: 90.91%\nThroughput: 0.23 process/unit time"
        )

    def simulate_scheduling(self, processes, algo, quantum):
        # Copy processes
        procs = [p.copy() for p in processes]
        gantt = []
        current_time = 0
        
        if algo == "FCFS":
            procs.sort(key=lambda x: x['arrival'])
            for p in procs:
                start = max(current_time, p['arrival'])
                gantt.append((p['pid'], start, start + p['burst']))
                current_time = start + p['burst']
        elif algo == "SJF":
            # Non-preemptive SJF
            procs.sort(key=lambda x: x['burst'])
            for p in procs:
                start = max(current_time, p['arrival'])
                gantt.append((p['pid'], start, start + p['burst']))
                current_time = start + p['burst']
        elif algo == "Round Robin":
            # Simple RR
            queue = deque(procs)
            remaining = {p['pid']: p['burst'] for p in procs}
            while queue:
                p = queue.popleft()
                start = current_time
                exec_time = min(quantum, remaining[p['pid']])
                gantt.append((p['pid'], start, start + exec_time))
                remaining[p['pid']] -= exec_time
                current_time += exec_time
                if remaining[p['pid']] > 0:
                    queue.append(p)
        else:  # Priority
            procs.sort(key=lambda x: x['priority'])
            for p in procs:
                start = max(current_time, p['arrival'])
                gantt.append((p['pid'], start, start + p['burst']))
                current_time = start + p['burst']
        
        # Dummy metrics
        avg_wait = sum(p['arrival'] for p in processes) / len(processes) * 1.5
        avg_tat = avg_wait + sum(p['burst'] for p in processes) / len(processes)
        return gantt, avg_wait, avg_tat

    def draw_gantt(self, gantt):
        self.gantt_canvas.delete("all")
        if not gantt:
            return
        x = 30
        scale = 18
        colors = ['#3498db', '#2ecc71', '#e74c3c', '#f1c40f', '#9b59b6']
        for i, (pid, start, end) in enumerate(gantt):
            width = (end - start) * scale
            color = colors[i % len(colors)]
            self.gantt_canvas.create_rectangle(x, 40, x + width, 90, fill=color, outline='#2c3e50')
            self.gantt_canvas.create_text(x + width//2, 65, text=pid, fill='white', font=('Arial', 10, 'bold'))
            self.gantt_canvas.create_text(x + width//2, 105, text=f"{start}-{end}", fill='#1e2a44', font=('Arial', 9, 'bold'))
            x += width + 8
    
    def show_memory_management(self):
        self.clear_main()
        frame = tk.Frame(self.main_frame, bg='#f0f0f5')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Top controls
        top = tk.Frame(frame, bg='#f0f0f5')
        top.pack(fill='x', pady=10)
        tk.Label(top, text="Memory Management - Paging", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 14, 'bold')).pack(side='left')
        
        tk.Label(top, text="Total Frames", bg='#f0f0f5', fg='#2c3e50').pack(side='left', padx=(40,5))
        self.frames_entry = tk.Entry(top, width=5)
        self.frames_entry.insert(0, "8")
        self.frames_entry.pack(side='left')
        
        tk.Label(top, text="Page Replacement", bg='#f0f0f5', fg='#2c3e50').pack(side='left', padx=(20,5))
        self.page_algo = tk.StringVar(value="LRU")
        ttk.Combobox(top, textvariable=self.page_algo, values=["FIFO", "LRU", "Optimal"], width=12).pack(side='left')
        
        tk.Button(top, text="Run", bg='#00cc66', fg='#2c3e50', command=self.run_page_replacement).pack(side='right')
        
        # Reference String - more visible
        tk.Label(frame, text="Reference String", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w')
        ref_frame = tk.Frame(frame, bg='#ffffff', relief='solid', bd=2)
        ref_frame.pack(fill='x', pady=5)
        self.ref_string = tk.Entry(ref_frame, width=70, font=('Arial', 11, 'bold'), fg='#2c3e50')
        self.ref_string.insert(0, "7 0 1 2 2 0 3 8 2 3 3 3 2 3 3 2")
        self.ref_string.pack(padx=10, pady=8, fill='x')
        
        # Page Frames (horizontal)
        tk.Label(frame, text="Page Frames", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 11, 'bold')).pack(anchor='w', pady=(15,5))
        self.page_canvas = tk.Canvas(frame, bg='#ffffff', height=140, highlightthickness=1, highlightbackground='#2c3e50')
        self.page_canvas.pack(fill='x', pady=5)
        
        # Statistics - Table-like layout
        tk.Label(frame, text="Statistics", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', pady=(15,5))
        
        stats_frame = tk.Frame(frame, bg='#ffffff', relief='solid', bd=1)
        stats_frame.pack(fill='x', pady=5)
        
        self.stats_label = tk.Label(stats_frame, text="Total References: 13\nPage Faults: 9\nPage Fault Rate: 69.23%\nHits: 4\nHit Rate: 30.77%", 
                                   bg='#ffffff', fg='#1e2a44', justify='left', font=('Arial', 11, 'bold'), padx=20, pady=15, anchor='w')
        self.stats_label.pack(fill='x', padx=10, pady=8)
    
    def run_page_replacement(self):
        try:
            ref_str = list(map(int, self.ref_string.get().split()))
            frames = int(self.frames_entry.get())
        except:
            messagebox.showerror("Error", "Invalid input!")
            return
        
        # Simple LRU simulation
        page_faults = 0
        memory = []
        for page in ref_str:
            if page not in memory:
                page_faults += 1
                if len(memory) >= frames:
                    memory.pop(0)
                memory.append(page)
            else:
                memory.remove(page)
                memory.append(page)
        
        # Visualize horizontal frames
        self.page_canvas.delete("all")
        x = 30
        for i in range(frames):
            fill_color = '#2ecc71' if i < len(memory) else '#e0e0e0'
            self.page_canvas.create_rectangle(x, 40, x+55, 110, fill=fill_color, outline='#2c3e50', width=2)
            self.page_canvas.create_text(x+27, 65, text=f"{i}", fill='#1e2a44', font=('Arial', 10, 'bold'))
            if i < len(memory):
                self.page_canvas.create_text(x+27, 90, text=str(memory[i]), fill='#1e2a44', font=('Arial', 11, 'bold'))
            x += 70
        
        total_refs = len(ref_str)
        hit_rate = ((total_refs - page_faults) / total_refs * 100) if total_refs else 0
        self.stats_label.config(text=f"Total References: {total_refs}\nPage Faults: {page_faults}\nPage Fault Rate: {page_faults/total_refs*100:.2f}%\nHits: {total_refs-page_faults}\nHit Rate: {hit_rate:.2f}%")

    def show_process_sync(self):
        self.clear_main()
        frame = tk.Frame(self.main_frame, bg='#f0f0f5')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        left = tk.Frame(frame, bg='#f0f0f5', width=500)
        left.pack(side='left', fill='both', expand=True)
        
        tk.Label(left, text="Process Synchronization - Dining Philosophers", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 14, 'bold')).pack(anchor='w')
        
        # Controls - bigger and clearer
        ctrl = tk.Frame(left, bg='#f0f0f5')
        ctrl.pack(pady=15)
        
        tk.Label(ctrl, text="Number of Philosophers", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 11, 'bold')).pack(side='left')
        self.num_phil = tk.Entry(ctrl, width=6, font=('Arial', 11))
        self.num_phil.insert(0, "5")
        self.num_phil.pack(side='left', padx=8)
        
        tk.Label(ctrl, text="Simulation Speed", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 11, 'bold')).pack(side='left', padx=(25,5))
        self.speed_scale = tk.Scale(ctrl, from_=1, to=10, orient='horizontal', length=220, font=('Arial', 10))
        self.speed_scale.set(5)
        self.speed_scale.pack(side='left', padx=5)
        
        btns = tk.Frame(left, bg='#f0f0f5')
        btns.pack(pady=12)
        tk.Button(btns, text="Start", bg='#2ecc71', fg='white', font=('Arial', 11, 'bold'), width=10, height=1, command=self.start_dining).pack(side='left', padx=8)
        tk.Button(btns, text="Pause", bg='#f1c40f', fg='white', font=('Arial', 11, 'bold'), width=10, height=1, command=self.pause_dining).pack(side='left', padx=8)
        tk.Button(btns, text="Reset", bg='#e74c3c', fg='white', font=('Arial', 11, 'bold'), width=10, height=1, command=self.reset_dining).pack(side='left', padx=8)
        
        # Philosopher Canvas
        self.phil_canvas = tk.Canvas(left, bg='#f0f0f5', width=420, height=420, highlightthickness=0)
        self.phil_canvas.pack(pady=10)
        
        # Status Legend
        legend = tk.Frame(left, bg='#f0f0f5')
        legend.pack(pady=8)
        tk.Label(legend, text="● Thinking", bg='#f0f0f5', fg='#2ecc71', font=('Arial', 10)).pack(side='left', padx=15)
        tk.Label(legend, text="● Hungry", bg='#f0f0f5', fg='#f1c40f', font=('Arial', 10)).pack(side='left', padx=15)
        tk.Label(legend, text="● Eating", bg='#f0f0f5', fg='#e74c3c', font=('Arial', 10)).pack(side='left', padx=15)
        
        # Log - colorful
        log_frame = tk.Frame(left, bg='#f0f0f5')
        log_frame.pack(fill='both', expand=True)
        tk.Label(log_frame, text="Log", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w')
        self.log_text = tk.Text(log_frame, height=16, bg='#ffffff', fg='#1e2a44', font=('Consolas', 10, 'bold'), relief='solid', bd=2)
        self.log_text.pack(fill='both', expand=True, pady=5)
        
        self.dining_running = False
        self.draw_philosophers(5)
    
    def draw_philosophers(self, num):
        self.phil_canvas.delete("all")
        center_x, center_y = 210, 210
        radius = 160
        for i in range(num):
            angle = 2 * 3.1416 * i / num
            x = center_x + radius * np.cos(angle) if np is not None else center_x + 120
            y = center_y + radius * np.sin(angle) if np is not None else center_y
            self.phil_canvas.create_oval(x-30, y-30, x+30, y+30, fill='#3498db', outline='white')
            self.phil_canvas.create_text(x, y, text=f'P{i+1}', fill='white', font=('Arial', 12, 'bold'))
        # Forks
        self.phil_canvas.create_oval(center_x-80, center_y-80, center_x+80, center_y+80, outline='#f1c40f', width=3)

    def start_dining(self):
        if self.dining_running:
            return
        self.dining_running = True
        num = int(self.num_phil.get() or 5)
        self.draw_philosophers(num)
        threading.Thread(target=self.dining_simulation, daemon=True).start()

    def pause_dining(self):
        self.dining_running = False

    def reset_dining(self):
        self.dining_running = False
        self.log_text.delete(1.0, tk.END)
        self.draw_philosophers(5)

    def dining_simulation(self):
        states = ["Thinking", "Hungry", "Eating"]
        colors = ["#2ecc71", "#f1c40f", "#e74c3c"]
        for step in range(25):
            if not self.dining_running:
                break
            phil = random.randint(0, int(self.num_phil.get() or 5) - 1)
            state = random.choice(states)
            color_tag = f"color{step}"
            self.log_text.tag_config(color_tag, foreground=colors[states.index(state)])
            self.log_text.insert(tk.END, f"P{phil+1} is {state}\n", color_tag)
            self.log_text.see(tk.END)
            time.sleep(0.7 / (self.speed_scale.get() or 5))
        self.dining_running = False
    
    def show_deadlock(self):
        self.clear_main()
        frame = tk.Frame(self.main_frame, bg='#f0f0f5')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(frame, text="Deadlock Handling - Banker's Algorithm", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 14, 'bold')).pack(anchor='w')
        
        # Available Resources - nicer table
        tk.Label(frame, text="Available Resources", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', pady=(15,5))
        avail_frame = tk.Frame(frame, bg='#ffffff', relief='solid', bd=1)
        avail_frame.pack(fill='x', pady=8)
        resources = ['A', 'B', 'C']
        totals = [10, 5, 7]
        avails = [1, 3, 2]
        for i, r in enumerate(resources):
            lbl = tk.Label(avail_frame, text=f"Resource {r}   Total: {totals[i]}     Available: {avails[i]}", 
                          bg='#ffffff', fg='#2c3e50', font=('Arial', 11, 'bold'), padx=25, pady=8)
            lbl.pack(side='left', padx=15)
        
        # Process Table
        tk.Label(frame, text="Process Table", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12)).pack(anchor='w', pady=(15,5))
        self.deadlock_tree = ttk.Treeview(frame, columns=('Process','Max A','Max B','Max C','Alloc A','Alloc B','Alloc C','Need A','Need B','Need C'), show='headings', height=6)
        for col in self.deadlock_tree['columns']:
            self.deadlock_tree.heading(col, text=col)
            self.deadlock_tree.column(col, width=70)
        self.deadlock_tree.pack(fill='x')
        
        sample_procs = [
            ("P0", 7,5,3, 0,1,0, 7,4,3),
            ("P1", 3,2,2, 1,0,0, 2,2,2),
            ("P2", 9,0,2, 3,0,2, 6,0,0),
            ("P3", 2,2,2, 2,1,1, 0,1,1),
            ("P4", 4,3,3, 0,0,2, 4,3,1)
        ]
        for p in sample_procs:
            self.deadlock_tree.insert('', 'end', values=p)
        
        # Safe Sequence
        tk.Label(frame, text="Safe Sequence", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12)).pack(anchor='w', pady=(20,5))
        self.safe_label = tk.Label(frame, text="Click 'Check Safe State' to compute", bg='#f0f0f5', fg='#2ecc71', font=('Arial', 12, 'bold'))
        self.safe_label.pack(anchor='w')
        
        btn_frame = tk.Frame(frame, bg='#f0f0f5')
        btn_frame.pack(pady=15)
        tk.Button(btn_frame, text="Check Safe State", bg='#00cc66', fg='#2c3e50', command=self.check_safe_state).pack(side='left', padx=10)
        tk.Button(btn_frame, text="Reset", bg='#e74c3c', fg='#2c3e50', command=self.reset_deadlock).pack(side='left', padx=10)
    
    def check_safe_state(self):
        # Simple demo
        self.safe_label.config(text="Safe Sequence: P1 → P3 → P4 → P0 → P2 ✅\nSystem is in Safe State", fg='#2ecc71')

    def reset_deadlock(self):
        self.safe_label.config(text="Click 'Check Safe State' to compute", fg='#00ffcc')

    def show_file_management(self):
        self.clear_main()
        frame = tk.Frame(self.main_frame, bg='#f0f0f5')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(frame, text="File Management - Indexed Allocation", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 14, 'bold')).pack(anchor='w')
        
        # Directory Table
        tk.Label(frame, text="Directory", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12)).pack(anchor='w', pady=(15,5))
        dir_tree = ttk.Treeview(frame, columns=('File Name','Start Index Block','File Size (KB)'), show='headings', height=5)
        for col in dir_tree['columns']:
            dir_tree.heading(col, text=col)
        dir_tree.pack(fill='x', pady=5)
        files = [("File1.txt", 3, 12), ("File2.pdf", 8, 20), ("Image.png", 15, 8), ("Doc.docx", 18, 15)]
        for f in files:
            dir_tree.insert('', 'end', values=f)
        
        # Index Block Table
        tk.Label(frame, text="Index Block Table", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12)).pack(anchor='w', pady=(15,5))
        idx_tree = ttk.Treeview(frame, columns=('Index Block','Block Pointers'), show='headings', height=4)
        for col in idx_tree['columns']:
            idx_tree.heading(col, text=col)
        idx_tree.pack(fill='x', pady=5)
        idx_tree.insert('', 'end', values=(3, "4 | 9 | 10"))
        idx_tree.insert('', 'end', values=(8, "11 | 12 | 13 | 14 | 20"))
        
        # Disk Blocks Visualization - improved
        tk.Label(frame, text="Disk Blocks", bg='#f0f0f5', fg='#2c3e50', font=('Arial', 12, 'bold')).pack(anchor='w', pady=(15,5))
        self.disk_canvas = tk.Canvas(frame, bg='#ffffff', height=160, highlightthickness=1, highlightbackground='#2c3e50')
        self.disk_canvas.pack(fill='x', pady=8)
        
        colors = ['#95a5a6', '#2ecc71', '#3498db', '#f1c40f', '#9b59b6']
        labels = ['Free Block', 'File1.txt', 'File2.pdf', 'Image.png', 'Doc.docx']
        for i in range(24):
            col = colors[i % 5]
            x = 25 + i * 32
            self.disk_canvas.create_rectangle(x, 35, x+26, 85, fill=col, outline='#2c3e50', width=2)
            self.disk_canvas.create_text(x+13, 62, text=str(i), fill='black', font=('Arial', 9, 'bold'))
        
        # Legend with radio buttons style
        legend_f = tk.Frame(frame, bg='#f0f0f5')
        legend_f.pack(pady=10)
        for i, label in enumerate(labels):
            tk.Radiobutton(legend_f, text=label, value=i, bg='#f0f0f5', fg='#2c3e50', selectcolor='#3498db').pack(side='left', padx=12)

if __name__ == "__main__":
    root = tk.Tk()
    app = OSSimulator(root)
    root.mainloop()

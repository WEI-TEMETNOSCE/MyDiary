"""
LogManager.py - Wei博士专属科研日志管理工具
版本: v2.8.1 (工程优化版)
功能: 深度自动清理、静默编译、ST4 联动、全自动目录维护
"""

import os
import re
import shutil
import datetime
import threading
import subprocess
import tkinter as tk
from tkinter import messagebox

# =============================================================================
# 1. 全局配置 (Global Configuration)
# =============================================================================
CONFIG = {
    "RESEARCHER": "Wei",
    "PROJECT": "Personal Notes",
    "ENGINE": "xelatex",
    "ROOT_DIR": os.getcwd(),  # 动态获取当前目录，增强移植性
    "ST4_CMD": "subl.exe"
}

# =============================================================================
# 2. 核心逻辑工具 (Core Utilities)
# =============================================================================

def get_safe_filename(text):
    """关键词安全转换"""
    text = text.strip().replace(' ', '_')
    return re.sub(r'(?u)[^-\w.]', '', text)

def prepare_environment(target_dir):
    """模板自动同步"""
    cls_filename = "phd-diary.cls"
    src = os.path.join(CONFIG["ROOT_DIR"], cls_filename)
    dst = os.path.join(target_dir, cls_filename)
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copy(src, dst)

def clean_auxiliary_files(target_dir, file_name):
    """单文件编译后的精准清理 (Post-build clean)"""
    file_stem = os.path.splitext(file_name)[0]
    extensions = ['.aux', '.log', '.fls', '.fdb_latexmk', '.synctex.gz', '.bcf', '.run.xml', '.xdv', '.out']
    for ext in extensions:
        target_path = os.path.join(target_dir, file_stem + ext)
        if os.path.exists(target_path):
            try:
                os.remove(target_path)
            except Exception:
                pass

def deep_clean(root_path):
    """启动时的全盘深度维护 (Startup Maintenance)"""
    KEEP_EXTS = ['.tex', '.pdf', '.py', '.cls', '.md', '.bib', '.exe']
    TRASH_DIRS = ['build', 'dist', '__pycache__']
    print(f"--- Starting Master Cleanup in: {root_path} ---")
    for root, dirs, files in os.walk(root_path):
        for d in dirs:
            if d in TRASH_DIRS:
                shutil.rmtree(os.path.join(root, d), ignore_errors=True)
        for f in files:
            name, ext = os.path.splitext(f)
            if ext.lower() not in KEEP_EXTS and f.lower() != 'readme.txt':
                try:
                    os.remove(os.path.join(root, f))
                except:
                    pass

# =============================================================================
# 3. 文档生成逻辑 (Document Generation)
# =============================================================================

def generate_log_thread(project_name, topic_keyword, btn_ref):
    try:
        now = datetime.datetime.now()
        year_month_path = os.path.join(CONFIG["ROOT_DIR"], now.strftime("%Y"), now.strftime("%m"))
        os.makedirs(year_month_path, exist_ok=True)

        prepare_environment(year_month_path)

        date_str = now.strftime("%A, %B %d, %Y")
        logs_today = [f for f in os.listdir(year_month_path) if f.startswith(date_str) and f.endswith(".tex")]
        serial_num = len(logs_today) + 1
        safe_topic = get_safe_filename(topic_keyword)
        file_name = f"{date_str}-{serial_num:02d}-{safe_topic}.tex"
        full_path = os.path.join(year_month_path, file_name)

        latex_template = rf"""% !TEX program = xelatex
\documentclass{{phd-diary}}

\researcher{{{CONFIG['RESEARCHER']}}}
\project{{{project_name}}}

\begin{{document}}

\logentry{{}} 

\section{{Research Summary}}
% --- Start writing here ---


\end{{document}}
"""
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(latex_template)

        # 编译与清理
        os.chdir(year_month_path)
        subprocess.run([CONFIG["ENGINE"], "-interaction=nonstopmode", file_name], capture_output=True)
        clean_auxiliary_files(year_month_path, file_name)
        os.chdir(CONFIG["ROOT_DIR"])

        messagebox.showinfo("Success", f"Log created & cleaned:\n{file_name}")
        try:
            subprocess.Popen([CONFIG["ST4_CMD"], full_path])
        except FileNotFoundError:
            os.startfile(year_month_path)

    except Exception as e:
        messagebox.showerror("Error", f"Error: {str(e)}")
    finally:
        btn_ref.config(state=tk.NORMAL, text="GENERATE NEW LOG", bg="#003366")

# =============================================================================
# 4. 用户界面 (GUI)
# =============================================================================

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Wei's Log Manager v2.8.1")
        self.geometry("420x280")
        self.configure(padx=20, pady=20)
        self._build_ui()

    def _build_ui(self):
        tk.Label(self, text="Project Name:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.entry_project = tk.Entry(self, width=45)
        self.entry_project.insert(0, CONFIG["PROJECT"])
        self.entry_project.pack(pady=(0, 15))

        tk.Label(self, text="Filename Keyword:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.entry_topic = tk.Entry(self, width=45)
        self.entry_topic.pack(pady=(0, 20))

        self.btn_submit = tk.Button(
            self, text="GENERATE NEW LOG", command=self.on_submit,
            bg="#003366", fg="white", font=("Arial", 11, "bold"),
            height=2, width=25, relief=tk.FLAT
        )
        self.btn_submit.pack()

    def on_submit(self):
        proj = self.entry_project.get()
        topic = self.entry_topic.get()
        if not topic:
            messagebox.showwarning("Warning", "Keyword is required!")
            return
        self.btn_submit.config(state=tk.DISABLED, text="Compiling...", bg="#555555")
        threading.Thread(target=generate_log_thread, args=(proj, topic, self.btn_submit), daemon=True).start()

# =============================================================================
# 5. 程序入口 (Main Entry)
# =============================================================================

if __name__ == "__main__":
    # 启动前自动执行全盘深度清理，确保目录“精英化”
    deep_clean(CONFIG["ROOT_DIR"])
    
    # 启动 GUI
    app = App()
    app.mainloop()

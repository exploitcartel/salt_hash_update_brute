# Cracking Station ©exploitcartel
# Single-file Python GUI hash cracker (educational / lab use)
# Optimized: Multi-hash matching, Stop button & Live Try Log

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import hashlib
import threading
import time
import os
import itertools
import string

# -------------------- Hash Utilities --------------------

HASH_ALGOS = {
    "MD5": hashlib.md5,
    "SHA-1": hashlib.sha1,
    "SHA-224": hashlib.sha224,
    "SHA-256": hashlib.sha256,
    "SHA-384": hashlib.sha384,
    "SHA-512": hashlib.sha512,
}

def detect_hash_type(h):
    h = h.strip().lower()
    ln = len(h)
    if ln == 32: return "MD5", 0.90
    if ln == 40: return "SHA-1", 0.90
    if ln == 56: return "SHA-224", 0.85
    if ln == 64: return "SHA-256", 0.92
    if ln == 96: return "SHA-384", 0.85
    if ln == 128: return "SHA-512", 0.90
    return "Unknown", 0.0

def hash_word(word, algo):
    return HASH_ALGOS[algo](word.encode()).hexdigest()

# -------------------- GUI App --------------------

class CrackingStation(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cracking Station ©exploitcartel")
        self.geometry("1200x780")
        self.configure(bg="#0b1020")
        self.running = False
        self.wordlist = []
        self._setup_style()
        self._build_ui()

    def _setup_style(self):
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("TFrame", background="#0b1020")
        style.configure("TLabel", background="#0b1020", foreground="#dbe2ff")
        style.configure("TButton", background="#1b2a6b", foreground="white")
        style.map("TButton", background=[("active", "#3a6df0")])
        style.configure("Treeview", background="#0f1733", fieldbackground="#0f1733", foreground="#e9edff")
        style.configure("Custom.TCombobox", fieldbackground="white", background="white", foreground="black")
        style.configure("Custom.TEntry", fieldbackground="#0f1733", foreground="#e9edff", insertcolor="white")
        # Style for scrollbar
        style.configure("Vertical.TScrollbar", background="#1b2a6b", arrowcolor="white")

    def _build_ui(self):
        left = ttk.Frame(self)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        right = ttk.Frame(self)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- Hash Input ---
        ttk.Label(left, text="Hash input (one per line)").pack(anchor="w")
        h_frame = ttk.Frame(left)
        h_frame.pack(fill=tk.X, pady=5)
        
        self.hash_text = tk.Text(h_frame, height=6, bg="#0f1733", fg="#e9edff", insertbackground="white", wrap="none")
        h_scroll = ttk.Scrollbar(h_frame, orient="vertical", command=self.hash_text.yview)
        self.hash_text.configure(yscrollcommand=h_scroll.set)
        
        h_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.hash_text.pack(side=tk.LEFT, fill=tk.X, expand=True)

        row = ttk.Frame(left)
        row.pack(fill=tk.X)
        self.detect_lbl = ttk.Label(row, text="Detected: -")
        self.detect_lbl.pack(side=tk.LEFT)
        ttk.Button(row, text="Identify", command=self.identify).pack(side=tk.LEFT, padx=5)
        self.algo_var = tk.StringVar(value="Auto")
        ttk.Combobox(row, textvariable=self.algo_var, values=["Auto"] + list(HASH_ALGOS.keys()), state="readonly", style="Custom.TCombobox").pack(side=tk.RIGHT)

        # --- Wordlist ---
        ttk.Label(left, text="Manual Wordlist").pack(anchor="w", pady=(10,0))
        w_frame = ttk.Frame(left)
        w_frame.pack(fill=tk.X, pady=5)
        
        self.manual_words = tk.Text(w_frame, height=4, bg="#0f1733", fg="#e9edff", insertbackground="white", wrap="none")
        w_scroll = ttk.Scrollbar(w_frame, orient="vertical", command=self.manual_words.yview)
        self.manual_words.configure(yscrollcommand=w_scroll.set)
        
        w_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.manual_words.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        lw = ttk.Frame(left)
        lw.pack(fill=tk.X)
        ttk.Button(lw, text="Load .txt", command=self.load_wordlist).pack(side=tk.LEFT)
        self.wl_lbl = ttk.Label(lw, text="no file selected")
        self.wl_lbl.pack(side=tk.LEFT, padx=10)

        # --- Options ---
        opt = ttk.Frame(left)
        opt.pack(fill=tk.X, pady=10)
        self.case_var = tk.BooleanVar()
        self.trim_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(opt, text="Case-sensitive", variable=self.case_var).pack(side=tk.LEFT)
        ttk.Checkbutton(opt, text="Trim whitespace", variable=self.trim_var).pack(side=tk.LEFT, padx=10)

        # --- Brute Force ---
        bf = ttk.LabelFrame(left, text="Brute Force Settings")
        bf.pack(fill=tk.X, pady=5)
        self.brute_var = tk.BooleanVar()
        ttk.Checkbutton(bf, text="Enable Brute Force", variable=self.brute_var).pack(anchor="w")
        row2 = ttk.Frame(bf)
        row2.pack(fill=tk.X, pady=5)
        ttk.Label(row2, text="Min:").pack(side=tk.LEFT)
        self.min_len = ttk.Entry(row2, width=5, style="Custom.TEntry"); self.min_len.insert(0,"1"); self.min_len.pack(side=tk.LEFT, padx=5)
        ttk.Label(row2, text="Max:").pack(side=tk.LEFT)
        self.max_len = ttk.Entry(row2, width=5, style="Custom.TEntry"); self.max_len.insert(0,"4"); self.max_len.pack(side=tk.LEFT, padx=5)

        # --- Controls ---
        ex = ttk.Frame(left)
        ex.pack(fill=tk.X, pady=10)
        self.run_btn = ttk.Button(ex, text="RUN", command=self.run)
        self.run_btn.pack(side=tk.LEFT)
        self.stop_btn = ttk.Button(ex, text="STOP", command=self.stop, state="disabled")
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        ttk.Button(ex, text="Clear", command=self.clear).pack(side=tk.LEFT)

        self.status_lbl = ttk.Label(left, text="Ready", foreground="#8ff0a4")
        self.status_lbl.pack(anchor="w")

        # --- Log with Scrollbar ---
        log_frame = ttk.Frame(left)
        log_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.log = tk.Text(log_frame, height=10, bg="#0f1733", fg="#8ff0a4", font=("Consolas", 9), wrap="none")
        log_scroll = ttk.Scrollbar(log_frame, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=log_scroll.set)
        
        log_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # --- Treeview with Scrollbar ---
        t_frame = ttk.Frame(right)
        t_frame.pack(fill=tk.BOTH, expand=True)
        
        self.tree = ttk.Treeview(t_frame, columns=("i", "hash", "pass", "algo", "type"), show="headings")
        t_scroll = ttk.Scrollbar(t_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=t_scroll.set)
        
        for c in ("i", "hash", "pass", "algo", "type"): 
            self.tree.heading(c, text=c)
            self.tree.column(c, width=100)
            
        t_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # -------------------- Logic --------------------

    def identify(self):
        hashes = self._get_hashes()
        if hashes:
            algo, conf = detect_hash_type(hashes[0])
            self.detect_lbl.config(text=f"Detected: {algo} ({int(conf*100)}%)")

    def load_wordlist(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, "r", errors="ignore") as f: self.wordlist = [l.strip() for l in f]
            self.wl_lbl.config(text=os.path.basename(path))

    def stop(self):
        self.running = False
        self._log("!!! STOP SIGNAL SENT !!!")

    def run(self):
        hashes = self._get_hashes()
        if not hashes: return
        self.running = True
        self.run_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.tree.delete(*self.tree.get_children())
        threading.Thread(target=self._crack_engine, args=(hashes,), daemon=True).start()

    def _crack_engine(self, hashes):
        target_hashes = {h.lower() for h in hashes}
        found_count = 0
        total_initial = len(target_hashes)
        algo_sel = self.algo_var.get()
        algos_to_test = [algo_sel] if algo_sel != "Auto" else list(HASH_ALGOS.keys())
        
        words = self._get_words()
        
        # 1. Dictionary Mode
        self.status_lbl.config(text="Mode: Dictionary...")
        for algo in algos_to_test:
            if not self.running or not target_hashes: break
            self._log(f"[*] Starting {algo} Wordlist Check...")
            for w in words:
                if not self.running or not target_hashes: break
                ww = w.strip() if self.trim_var.get() else w
                if not self.case_var.get(): ww = ww.lower()
                
                # LIVE TRY LOG
                self._log(f"[TRY] {ww}")
                
                h_attempt = hash_word(ww, algo)
                if h_attempt in target_hashes:
                    found_count += 1
                    self._add_result(found_count, h_attempt, ww, algo, "dict")
                    target_hashes.remove(h_attempt)
                    self._log(f"[+++] MATCH FOUND: {ww}")

        # 2. Brute Force Mode
        if self.brute_var.get() and self.running and target_hashes:
            self.status_lbl.config(text="Mode: Brute Force...")
            charset = string.ascii_lowercase + string.digits
            try:
                min_l, max_l = int(self.min_len.get()), int(self.max_len.get())
            except: min_l, max_l = 1, 4

            for length in range(min_l, max_l + 1):
                if not self.running or not target_hashes: break
                self._log(f"[*] Brute Force - Length: {length}")
                for combo in itertools.product(charset, repeat=length):
                    if not self.running or not target_hashes: break
                    pwd = "".join(combo)
                    
                    # LIVE TRY LOG
                    self._log(f"[BRUTE] {pwd}")
                    
                    for algo in algos_to_test:
                        h_attempt = hash_word(pwd, algo)
                        if h_attempt in target_hashes:
                            found_count += 1
                            self._add_result(found_count, h_attempt, pwd, algo, "brute")
                            target_hashes.remove(h_attempt)
                            self._log(f"[+++] MATCH FOUND: {pwd}")
                            break

        self.status_lbl.config(text=f"Finished. Found {found_count}/{total_initial}")
        self.run_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        self.running = False

    def clear(self):
        self.hash_text.delete("1.0", "end"); self.manual_words.delete("1.0", "end")
        self.log.delete("1.0", "end"); self.tree.delete(*self.tree.get_children())

    def _get_hashes(self): return [h.strip() for h in self.hash_text.get("1.0", "end").splitlines() if h.strip()]
    def _get_words(self): return list(dict.fromkeys(self.wordlist + self.manual_words.get("1.0", "end").splitlines()))
    def _add_result(self, i, h, p, a, t): self.tree.insert("", "end", values=(i, h[:20]+"...", p, a, t))
    def _log(self, msg): 
        self.log.insert("end", msg + "\n")
        self.log.see("end")
        if "[TRY]" in msg or "[BRUTE]" in msg:
            self.update_idletasks()

if __name__ == "__main__":
    CrackingStation().mainloop()
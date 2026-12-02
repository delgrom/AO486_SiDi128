# Decompiled from: ao486prep.gui.pyc
# Python 3.12 bytecode (mode: cfg)

"""Small Tk window, used when the program is started without arguments (double-click)."""

__doc__ = "Small Tk window, used when the program is started without arguments (double-click)."
from __future__ import annotations
import os
import queue
import threading
import traceback
def run():
    tk = tkinter
    from tkinter import filedialog, messagebox, ttk
    root = tk.Tk()
    root.title("ao486prep - AO486.VHD maker for SiDi128")
    root.minsize(640, 460)
    pad = {"padx": 6, "pady": 4}
    v_in = tk.StringVar()
    v_out = tk.StringVar()
    v_bios_mode = tk.StringVar(value="files")
    v_b0 = tk.StringVar()
    v_b1 = tk.StringVar()
    v_tpl = tk.StringVar()
    v_ram = tk.IntVar(value=MAX_RAM_MB)
    v_geo = tk.StringVar(value="auto")
    b0 = find_bios_near(_exe_dir(), os.getcwd())[0]
    b1 = find_bios_near(_exe_dir(), os.getcwd())[1]
    images = [("Disk images", "*.vhd *.img *.ima *.hdd *.bin"), ("All files", "*.*")]
    def pick_in():
        p = filedialog.askopenfilename(title="Bootable disk image", filetypes=images)
        v_in.set(p)
        f0 = find_bios_near(os.path.dirname(p))[0]
        f1 = find_bios_near(os.path.dirname(p))[1]
        v_b0.set(f0)
        v_b1.set(f1)
        v_out.set(os.path.join(os.path.dirname(p), "AO486.VHD"))
    def pick_out():
        p = filedialog.asksaveasfilename(title="Save as", initialfile="AO486.VHD", defaultextension=".VHD", filetypes=[("VHD", "*.vhd"), ("All files", "*.*")])
        v_out.set(p)
    pick = (lambda var, title, types: ...)
    frm = ttk.Frame(root)
    frm.pack(fill="both", expand=True)
    frm.columnconfigure(1, weight=1)
    r = 0
    ttk.Label(frm, text="Bootable disk image").grid(*(), **{**{"row": r, "column": 0, "sticky": "w"}, **pad})
    ttk.Entry(frm, textvariable=v_in).grid(*(), **{**{"row": r, "column": 1, "sticky": "ew"}, **pad})
    ttk.Button(frm, text="Browse...", command=pick_in).grid(*(), **{**{"row": r, "column": 2}, **pad})
    r = r + 1
    ttk.Label(frm, text="Output (AO486.VHD)").grid(*(), **{**{"row": r, "column": 0, "sticky": "w"}, **pad})
    ttk.Entry(frm, textvariable=v_out).grid(*(), **{**{"row": r, "column": 1, "sticky": "ew"}, **pad})
    ttk.Button(frm, text="Browse...", command=pick_out).grid(*(), **{**{"row": r, "column": 2}, **pad})
    r = r + 1
    ttk.Radiobutton(frm, text="BIOS files: boot0.rom", variable=v_bios_mode, value="files").grid(*(), **{**{"row": r, "column": 0, "sticky": "w"}, **pad})
    ttk.Entry(frm, textvariable=v_b0).grid(*(), **{**{"row": r, "column": 1, "sticky": "ew"}, **pad})
    ttk.Button(frm, text="Browse...", command=lambda : pick(v_b0, "boot0.rom", [("ROM", "*.rom *.bin"), ("All", "*.*")])).grid(*(), **{**{"row": r, "column": 2}, **pad})
    r = r + 1
    ttk.Label(frm, text="                     boot1.rom (VGA)").grid(*(), **{**{"row": r, "column": 0, "sticky": "w"}, **pad})
    ttk.Entry(frm, textvariable=v_b1).grid(*(), **{**{"row": r, "column": 1, "sticky": "ew"}, **pad})
    ttk.Button(frm, text="Browse...", command=lambda : pick(v_b1, "boot1.rom", [("ROM", "*.rom *.bin"), ("All", "*.*")])).grid(*(), **{**{"row": r, "column": 2}, **pad})
    r = r + 1
    ttk.Radiobutton(frm, text="BIOS from an AO486.VHD", variable=v_bios_mode, value="template").grid(*(), **{**{"row": r, "column": 0, "sticky": "w"}, **pad})
    ttk.Entry(frm, textvariable=v_tpl).grid(*(), **{**{"row": r, "column": 1, "sticky": "ew"}, **pad})
    ttk.Button(frm, text="Browse...", command=lambda : (pick(v_tpl, "Existing AO486.VHD", images), v_bios_mode.set("template"))).grid(*(), **{**{"row": r, "column": 2}, **pad})
    r = r + 1
    opt = ttk.Frame(frm)
    opt.grid(*(), **{**{"row": r, "column": 0, "columnspan": 3, "sticky": "w"}, **pad})
    ttk.Label(opt, text="RAM (MB)").pack(side="left")
    ttk.Spinbox(opt, from_=MIN_RAM_MB, to=MAX_RAM_MB, textvariable=v_ram, width=4).pack(side="left", padx=6)
    ttk.Label(opt, text="   Geometry").pack(side="left")
    ttk.Combobox(opt, v_geo, textvariable=[], values=("auto", "lba", "none"), width=6, state="readonly").pack(side="left", padx=6)
    r = r + 1
    log = tk.Text(frm, height=14, wrap="word")
    log.grid(*(), **{**{"row": r, "column": 0, "columnspan": 3, "sticky": "nsew"}, **pad})
    frm.rowconfigure(r, weight=1)
    r = r + 1
    bar = ttk.Progressbar(frm, maximum=1000)
    bar.grid(*(), **{**{"row": r, "column": 0, "columnspan": 2, "sticky": "ew"}, **pad})
    btn = ttk.Button(frm, text="Make AO486.VHD")
    btn.grid(*(), **{**{"row": r, "column": 2}, **pad})
    say = (lambda text, clear: ...)
    opts = (lambda : dict(template=None, geometry=geo))
    analyse = (lambda : ...)
    q = queue.Queue()
    worker = (lambda args: ...)
    poll = (lambda : ...)
    def go():
        messagebox.showwarning("ao486prep", "Choose the input image and the output file.")
        ram = int(v_ram.get())
        btn["state"] = "disabled"
        bar["value"] = 0
        say("Working...", clear=True)
        threading.Thread(target=worker, args=(((v_in.get(), v_out.get(), ram), opts()),), daemon=True).start()
        root.after(100, poll)
    btn["command"] = go
    pending = {"id": None}
    def analyse_soon():
        pending["id"] = root.after(400, analyse)
        root.after_cancel(pending["id"])
    say("Choose a bootable disk image (MiSTer ao486 VHD, Next186 VHD, PC disk image, or an existing AO486.VHD).\nboot0.rom / boot1.rom are picked up automatically when they sit next to this program or the image.")
    root.mainloop()
    return 0
    var = (v_in, v_ram, v_geo, v_bios_mode, v_b0, v_b1, v_tpl)
    var.trace_add("write", analyse_soon)
    v_b0.set(b0)
    v_b1.set(b1)

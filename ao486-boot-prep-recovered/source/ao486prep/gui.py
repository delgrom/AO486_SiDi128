# Source Generated with Decompyle++
# Decompiled by MUHAMMAD SHAKIB
# GitHub: https://github.com/0xSHAK1B
# File: ao486prep.gui.pyc (Python 3.12)

'''Small Tk window, used when the program is started without arguments (double-click).'''
from __future__ import annotations
import os
import queue
import threading
import traceback
from core import MAX_RAM_MB, MIN_RAM_MB, PrepError, find_bios_near, prepare

def run():
    import tkinter as tk
    filedialog = filedialog
    messagebox = messagebox
    ttk = ttk
    import tkinter
    _exe_dir = _exe_dir
    import cli
    root = tk.Tk()
    root.title('ao486prep - AO486.VHD maker for SiDi128')
    root.minsize(640, 460)
    pad = {
        'padx': 6,
        'pady': 4 }
    v_in, v_out = tk.StringVar(), tk.StringVar()
    v_bios_mode = tk.StringVar(value = 'files')
    v_b0, v_b1, v_tpl = tk.StringVar(), tk.StringVar(), tk.StringVar()
    v_ram = tk.IntVar(value = MAX_RAM_MB)
    v_geo = tk.StringVar(value = 'auto')
    (b0, b1) = find_bios_near(_exe_dir(), os.getcwd())
    if b0:
        v_b0.set(b0)
        v_b1.set(b1)
    images = [
        ('Disk images', '*.vhd *.img *.ima *.hdd *.bin'),
        ('All files', '*.*')]
    
    def pick_in():
        p = filedialog.askopenfilename(title = 'Bootable disk image', filetypes = images)
        if p:
            if not v_out.get():
                v_out.set(os.path.join(os.path.dirname(p), 'AO486.VHD'))
            if not v_b0.get():
                (f0, f1) = find_bios_near(os.path.dirname(p))
                if f0:
                    v_b0.set(f0)
                    v_b1.set(f1)
            v_in.set(p)
            return None

    
    def pick_out():
        p = filedialog.asksaveasfilename(title = 'Save as', initialfile = 'AO486.VHD', defaultextension = '.VHD', filetypes = [
            ('VHD', '*.vhd'),
            ('All files', '*.*')])
        if p:
            v_out.set(p)
            return None

    
    def pick(var = None, title = None, types = None):
        p = filedialog.askopenfilename(title = title, filetypes = types)
        if p:
            var.set(p)
            return None

    frm = ttk.Frame(root)
    frm.pack(fill = 'both', expand = True)
    frm.columnconfigure(1, weight = 1)
    r = 0
# WARNING: Decompyle incomplete


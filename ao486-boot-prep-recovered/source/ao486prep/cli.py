# Source Generated with Decompyle++
# Decompiled by MUHAMMAD SHAKIB
# GitHub: https://github.com/0xSHAK1B
# File: ao486prep.cli.pyc (Python 3.12)

'''Command line front end.'''
from __future__ import annotations
import argparse
import os
import sys
from  import __version__
from core import MAX_RAM_MB, MIN_RAM_MB, PrepError, find_bios_near, prepare

def _exe_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return None(os.path.dirname(os.path.abspath.argv[0]))


def build_parser():
    p = argparse.ArgumentParser(prog = 'ao486prep', description = 'Make AO486.VHD for the SiDi128 ao486 core from any bootable hard-disk image (MiSTer ao486 VHD, Next186 VHD, raw PC disk image or an existing AO486.VHD).')
    p.add_argument('input', help = 'bootable disk image (.vhd / .img)')
    p.add_argument('-o', '--output', help = 'output file (default: AO486.VHD next to the input)')
    p.add_argument('--ram', type = int, default = MAX_RAM_MB, metavar = 'MB', help = f'''RAM size in MB, {MIN_RAM_MB}..{MAX_RAM_MB} (default {MAX_RAM_MB})''')
    g = p.add_argument_group('BIOS (default: boot0.rom + boot1.rom next to the program or the input, or the BIOS already inside an AO486.VHD input)')
    g.add_argument('--bios', help = 'system BIOS (boot0.rom)')
    g.add_argument('--vgabios', help = 'VGA BIOS (boot1.rom)')
    g.add_argument('--template', metavar = 'AO486.VHD', help = 'copy both BIOSes from an existing AO486.VHD')
    p.add_argument('--geometry', choices = [
        'auto',
        'lba',
        'none'], default = 'auto', help = 'auto (default): match the file system; lba: LBA translation like MiSTer; none: heads/sectors of the file system 1:1')
    p.add_argument('-n', '--analyze', action = 'store_true', help = 'only show what would be done')
    p.add_argument('-y', '--yes', action = 'store_true', help = 'overwrite the output file if it exists')
    p.add_argument('--version', action = 'version', version = f'''%(prog)s {__version__}''')
    return p


def main(argv = None):
    args = build_parser().parse_args(argv)
    if not args.output:
        args.output
    out = os.path.join(os.path.dirname(os.path.abspath(args.input)), 'AO486.VHD')
    tpl = args.template
    vga = args.vgabios
    bios = args.bios
    if not tpl and bios and vga:
        (bios, vga) = find_bios_near(_exe_dir(), os.path.dirname(os.path.abspath(args.input)), os.getcwd())
    if (bios is None) != (vga is None):
        print('error: give both --bios and --vgabios', file = sys.stderr)
        return 2
    if not args.analyze and os.path.exists(out) and args.yes:
        print(f'''error: {out} exists (use -y to overwrite, or -o to choose another name)''', file = sys.stderr)
        return 2
    
    def progress(done, total):
        pct = done * 100 // total
        sys.stdout.write(f'''\rCopying disk: {pct:3d}%''')
        sys.stdout.flush()

    
    try:
        rep = prepare(args.input, out, args.ram, bios, vga, tpl, None if args.geometry == 'auto' else args.geometry, dry_run = args.analyze, progress = None if args.analyze else progress)
        if not args.analyze:
            print()
        print('\n'.join(rep.lines()))
        if not args.analyze:
            print(f'''Written    : {out}''')
            print('Copy it to the root of the SD card as AO486.VHD.')
        return 0
    except PrepError:
        e = None
        print(f'''\nerror: {e}''', file = sys.stderr)
        e = None
        del e
        return 1
        e = None
        del e
        except OSError:
            e = None
            print(f'''\nerror: {e}''', file = sys.stderr)
            e = None
            del e
            return 1
            e = None
            del e



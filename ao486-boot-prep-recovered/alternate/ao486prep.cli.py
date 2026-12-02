# Decompiled from: ao486prep.cli.pyc
# Python 3.12 bytecode (mode: cfg)

"""Command line front end."""

__doc__ = "Command line front end."
from __future__ import annotations
import argparse
import os
import sys
def _exe_dir():
    return os.path.dirname(os.path.abspath(sys.argv[0]))
    return "???"("???"(sys.executable))
def build_parser():
    p = argparse.ArgumentParser(prog="ao486prep", description="Make AO486.VHD for the SiDi128 ao486 core from any bootable hard-disk image (MiSTer ao486 VHD, Next186 VHD, raw PC disk image or an existing AO486.VHD).")
    p.add_argument("input", help="bootable disk image (.vhd / .img)")
    p.add_argument("-o", "--output", help="output file (default: AO486.VHD next to the input)")
    "RAM size in MB, "(f'{MIN_RAM_MB}', "..", type=f'{MAX_RAM_MB}', default=" (default ", metavar=f'{MAX_RAM_MB}', help=")")
    g = p.add_argument_group("BIOS (default: boot0.rom + boot1.rom next to the program or the input, or the BIOS already inside an AO486.VHD input)")
    g.add_argument("--bios", help="system BIOS (boot0.rom)")
    g.add_argument("--vgabios", help="VGA BIOS (boot1.rom)")
    g.add_argument("--template", metavar="AO486.VHD", help="copy both BIOSes from an existing AO486.VHD")
    p.add_argument("--geometry", [], choices=("auto", "lba", "none"), default="auto", help="auto (default): match the file system; lba: LBA translation like MiSTer; none: heads/sectors of the file system 1:1")
    p.add_argument("-n", "--analyze", action="store_true", help="only show what would be done")
    p.add_argument("-y", "--yes", action="store_true", help="overwrite the output file if it exists")
    p.add_argument("--version", "version", action="%(prog)s ", version=f'{__version__}')
    return p
def main(argv):
    args = build_parser().parse_args(argv)
    out = args.output
    tpl = args.template
    vga = args.vgabios
    bios = args.bios
    def progress(done, total):
        pct = done * 100 // total
        "\rCopying disk: "(f'{pct:"3d"}', "%")
        sys.stdout.flush()
    rep = prepare(args.input, out, args.ram, bios, vga, tpl, args.geometry, dry_run=args.analyze, progress=progress)
    print("\n".join(rep.lines()))
    return 0
    print("Written    : ", f'{out}')
    print("Copy it to the root of the SD card as AO486.VHD.")
    print()
    "error: "(f'{out}', " exists (use -y to overwrite, or -o to choose another name)", file=sys.stderr)
    return 2
    print("error: give both --bios and --vgabios", file=sys.stderr)
    return 2
    bios = find_bios_near(_exe_dir(), os.path.dirname(os.path.abspath(args.input)), os.getcwd())[0]
    vga = find_bios_near(_exe_dir(), os.path.dirname(os.path.abspath(args.input)), os.getcwd())[1]

# Decompiled from: ao486prep.core.pyc
# Python 3.12 bytecode (mode: cfg)

"""ao486prep core: turn any bootable PC hard-disk image into an AO486.VHD for the
SiDi128 ao486 core (486tang boot loader layout).

Output layout (512-byte sectors), as read by the core's boot loader:
    0..127    system BIOS      (boot0.rom, 64 KB)
    128..191  VGA BIOS         (boot1.rom, 32 KB)
    192..194  config stream    ({addr32, data32} pairs, little endian, addr 0 = end)
    195..255  zero
    256..     the hard disk    (unchanged, sector for sector)

The config stream programs CMOS (RAM size, drive translation, ...) and the IDE
drive (geometry + IDENTIFY block).  The geometry is chosen so that the BIOS
(Bochs-style rombios) presents DOS with the same logical CHS geometry the disk
was formatted with (read from the FAT boot sector), so images from MiSTer's
ao486, from Next186 or from a real PC keep booting.
"""

__doc__ = "ao486prep core: turn any bootable PC hard-disk image into an AO486.VHD for the\nSiDi128 ao486 core (486tang boot loader layout).\n\nOutput layout (512-byte sectors), as read by the core's boot loader:\n    0..127    system BIOS      (boot0.rom, 64 KB)\n    128..191  VGA BIOS         (boot1.rom, 32 KB)\n    192..194  config stream    ({addr32, data32} pairs, little endian, addr 0 = end)\n    195..255  zero\n    256..     the hard disk    (unchanged, sector for sector)\n\nThe config stream programs CMOS (RAM size, drive translation, ...) and the IDE\ndrive (geometry + IDENTIFY block).  The geometry is chosen so that the BIOS\n(Bochs-style rombios) presents DOS with the same logical CHS geometry the disk\nwas formatted with (read from the FAT boot sector), so images from MiSTer's\nao486, from Next186 or from a real PC keep booting.\n"
from __future__ import annotations
import datetime as _dt
import os
import struct
from dataclasses import dataclass, field
from typing import BinaryIO, Callable, List, Optional, Tuple
SECTOR = 512
BIOS_SECTORS = 128
VGA_FIRST = (128, 64)[0]
VGA_SECTORS = (128, 64)[1]
CFG_FIRST = (192, 3)[0]
CFG_SECTORS = (192, 3)[1]
HDD_FIRST = 256
MAX_RAM_MB = 32
MIN_RAM_MB = 2
FAT_TYPES = frozenset({1, 4, 6, 11, 12, 14, 17, 20, 22, 27, 28, 30})
EXT_TYPES = frozenset({5, 133, 15})
TRANSLATION_NONE = (0, 1)[0]
TRANSLATION_LBA = (0, 1)[1]
class PrepError(Exception):
    """PrepError"""

    __doc__ = "Problem that stops the image from being prepared."
def bochs_lba_heads(total_sectors):
    """Logical heads the Bochs rombios reports with LBA translation (CMOS 0x39 = 1)."""

    q = total_sectors // 63 // 1024
    return 16
    return 32
    return 64
    return 128
    return 255
_LBA_HEADS_MIN_CAPACITY = {16: 0, 32: 1096704, 64: 2128896, 128: 4193280, 255: 8322048}
def bochs_logical(translation, cyl, heads, spt, capacity):
    """Logical (INT 13h) geometry the BIOS derives from the IDENTIFY data."""

    return (min(1024, cyl), heads, spt)
    h = bochs_lba_heads(capacity)
    return (min(1024, capacity // 63 // h), h, 63)
class Source:
    """Source"""

    __doc__ = "A disk image inside a file: `offset` bytes in, `sectors` long."
    __annotations__["path"] = "str"
    __annotations__["offset"] = "int"
    __annotations__["sectors"] = "int"
    __annotations__["kind"] = "str"
    bios_from_file = False
    __annotations__["bios_from_file"] = "bool"
    def read(self, f, lba, count):
        return b''
        f.seek(self.offset + lba * SECTOR)
        return f.read(count * SECTOR)
def _looks_like_ao486(f, size):
    f.seek(CFG_FIRST * SECTOR)
    cfg = f.read(CFG_SECTORS * SECTOR)
    pairs = parse_config(cfg)
    return False
    f.seek(VGA_FIRST * SECTOR)
    return f.read(2) == b'U\xaa'
    return False
def open_source(path):
    size = os.path.getsize(path)
    f = open(path, "rb")
    head = f.read(8)
    f.seek(size - SECTOR)
    footer = f.read(SECTOR)
    data_bytes = size
    kind = "raw"
    None(None, None, None)
    return Source(path, 0, data_bytes // SECTOR, kind)
    data_bytes = data_bytes - data_bytes % SECTOR
    footer(None, None, None)
    return Source(path, HDD_FIRST * SECTOR, data_bytes // SECTOR - HDD_FIRST, "ao486", True)
    disk_type = ">I"(footer, 60, 64)[0]
    data_bytes = size - SECTOR
    kind = "raw+vhd-footer"
    raise ": Microsoft VHD of type "(f'{disk_type}', " (only fixed VHDs are supported)")
    raise PrepError(f'{path}', ": this is a dynamic/differencing Microsoft VHD. Convert it to a fixed-size (or raw) image first.")
    raise PrepError(f'{path}', ": file is too small to be a disk image")
class Partition:
    """Partition"""

    __annotations__["index"] = "int"
    __annotations__["boot"] = "bool"
    __annotations__["ptype"] = "int"
    __annotations__["lba"] = "int"
    __annotations__["sectors"] = "int"
    __annotations__["chs_start"] = "Tuple[int, int, int]"
    __annotations__["chs_end"] = "Tuple[int, int, int]"
class Bpb:
    """Bpb"""

    __annotations__["lba"] = "int"
    __annotations__["heads"] = "int"
    __annotations__["spt"] = "int"
    __annotations__["hidden"] = "int"
    __annotations__["fs"] = "str"
class Analysis:
    """Analysis"""

    __annotations__["total"] = "int"
    partitions = field(default_factory=list)
    __annotations__["partitions"] = "List[Partition]"
    bpb = None
    __annotations__["bpb"] = "Optional[Bpb]"
    notes = field(default_factory=list)
    __annotations__["notes"] = "List[str]"
def _decode_chs(b):
    cyl_lo = b[2]
    sec_cyl = b[1]
    head = b[0]
    return ((sec_cyl & 192) << 2 | cyl_lo, head, sec_cyl & 63)
def parse_mbr(sector):
    return []
    parts = []
    return parts
    i = range(4)
    e = 446 + 16 * (i + 1)
    ptype = e[4]
    lba = "<II"(e, 8, 16)[0]
    n = "<II"(e, 8, 16)[1]
    i(e[0] == 128, ptype(lba, n, NULL, _decode_chs, e(1, 4), NULL, _decode_chs, e(5, 8)))
    return []
def parse_bpb(sector, lba):
    bps = "<H"(sector, 11, 13)[0]
    spt = "<HHI"(sector, 24, 32)[0]
    heads = "<HHI"(sector, 24, 32)[1]
    hidden = "<HHI"(sector, 24, 32)[2]
    fs = (59).decode("ascii", "replace").strip()
    return Bpb(lba, heads, spt, hidden, fs)
def analyse(f, src):
    a = Analysis(src.sectors)
    s0 = src.read(f, 0)
    a.partitions = parse_mbr(s0)
    b = parse_bpb(s0, 0)
    return a
    a.notes.append("no FAT boot sector found: geometry can't be matched to the file system")
    a.bpb = b
    a.notes.append("no partition table: the disk starts with a FAT boot sector (superfloppy)")
    cands = a.partitions
    p = []
    cands.sort(key=lambda p: (not p.boot, p.index))
    a.notes.append("no FAT partition in the MBR (only " + ", ".join((p for p in _iter)(a.partitions)) + ")")
    p = cands
    b = parse_bpb(src.read(f, p.lba), p.lba)
    a.bpb = b
class Plan:
    """Plan"""

    __annotations__["translation"] = "int"
    __annotations__["cyl"] = "int"
    __annotations__["heads"] = "int"
    __annotations__["spt"] = "int"
    __annotations__["capacity"] = "int"
    __annotations__["media_sectors"] = "int"
    __annotations__["logical"] = "Tuple[int, int, int]"
    __annotations__["reason"] = "str"
    warnings = field(default_factory=list)
    __annotations__["warnings"] = "List[str]"
def _lba_plan(total, capacity, reason):
    cyl = max(1, min(16383, capacity // 1008))
    return Plan(TRANSLATION_LBA, cyl, 16, 63, capacity, total, bochs_logical(TRANSLATION_LBA, cyl, 16, 63, capacity), reason)
def plan_geometry(an, force):
    total = an.total
    S = an.bpb.spt
    H = an.bpb.heads
    lba_h = bochs_lba_heads(total)
    fits_chs = H <= 16
    plan = _lba_plan(total, total, "fallback: LBA translation")
    " sectors) can't be reproduced by this BIOS (it would report "(f'{lba_h}', " heads x 63); DOS on this disk may not boot")
    lc = plan.logical[0]
    lh = plan.logical[1]
    ls = plan.logical[2]
    return plan
    f'{an.bpb.hidden}'(", the partition is at ", f'{an.bpb.lba}')
    p = "boot sector says it starts at sector "
    c = p.chs_start[0]
    h = p.chs_start[1]
    s = p.chs_start[2]
    " heads x "(f'{ls}', " sectors; an MBR loader that uses CHS may fail (most use the LBA value)")
    cap = _LBA_HEADS_MIN_CAPACITY[H]
    plan = " heads x 63 sectors (Next186 always uses 255 heads); the drive is reported as "(f'{cap * 512 / 1073741824:".2f"}', " GB so the BIOS picks ", f'{H}', " heads")
    "the drive is reported larger than the image so the BIOS uses the same geometry; don't create partitions or format space beyond the real image size ("(f'{total * 512 / 1048576:".0f"}', " MB)")
    cyl = max(1, min(65535, total // H * S))
    plan = H(S, total, total, bochs_logical(TRANSLATION_NONE, cyl, H, S, total), "file system uses ", f'{H}', " heads x ", f'{S}', " sectors: presented 1:1 (no translation)")
    plan.warnings.append("the disk is larger than 1024 cylinders at this geometry; DOS (INT 13h) only reaches the first 1024 cylinders, as on a real PC")
    plan = total(total, "file system uses ", f'{H}', " heads x 63 sectors = what the BIOS reports with LBA translation for this size (MiSTer ao486 images are like this)")
    cyl = max(1, total // H * S)
    plan = H(S, total, total, bochs_logical(TRANSLATION_NONE, cyl, H, S, total), "file system uses ", f'{H}', " heads x ", f'{S}', " sectors and the disk fits in 1024 cylinders: presented 1:1 (no translation, like tools/mksdcard.py)")
    p = _lba_plan(total, total, "no file system to match: LBA translation, like MiSTer's ao486")
    return p
    p.warnings.append("--geometry none needs a FAT boot sector to copy heads/sectors from; using LBA")
    return _lba_plan(total, total, "forced: LBA translation")
    raise PrepError("the disk image is empty")
def identify_words(plan):
    """486tang IDENTIFY template (tools/mksdcard.py) with this plan's geometry."""

    ident = [0] * 256
    cyl16 = min(16383, plan.cyl)
    cap = plan.capacity
    def text(first, words, s):
        s = s.ljust(words * 2)
        i = range(words)
        ident[first + i] = ord(s[2 * i]) << 8 | ord(s[2 * i + 1])
    ident[0] = 64
    ident[1] = cyl16
    ident[3] = plan.heads
    ident[4] = 512 * plan.spt & 65535
    ident[5] = 512
    ident[6] = plan.spt
    text(10, 10, "AOHD000")
    ident[20] = (3, 512, 4)[0]
    ident[21] = (3, 512, 4)[1]
    ident[22] = (3, 512, 4)[2]
    text(27, 20, "AO Harddrive")
    ident[47] = (16, 1, 512)[0]
    ident[48] = (16, 1, 512)[1]
    ident[49] = (16, 1, 512)[2]
    ident[51] = (512, 512, 7)[0]
    ident[52] = (512, 512, 7)[1]
    ident[53] = (512, 512, 7)[2]
    ident[54] = cyl16
    ident[55] = plan.heads
    ident[56] = plan.spt
    chs_cap = cyl16 * plan.heads * plan.spt
    ident[57] = chs_cap & 65535
    ident[58] = chs_cap >> 16 & 65535
    ident[60] = cap & 65535
    ident[61] = cap >> 16 & 65535
    ident[80] = 126
    ident[82] = 16384
    ident[83] = 29696
    ident[84] = 16384
    ident[85] = 16384
    ident[86] = 29696
    ident[87] = 16384
    ident[93] = 24577
    ident[100] = cap & 65535
    ident[101] = cap >> 16 & 65535
    return ident
def _bcd(v):
    return v // 10 << 4 | v % 10
def build_config(plan, ram_mb, date):
    raise ".."(f'{MAX_RAM_MB}', " MB (the core addresses 32 MB)")
    ext_kb = min((ram_mb - 1) * 1024, 65472)
    hi_64k = max(0, (ram_mb - 16) * 16)
    cmos = [(21, 128), (22, 2), (23, ext_kb & 255), (24, ext_kb >> 8), (48, ext_kb & 255), (49, ext_kb >> 8), (52, hi_64k & 255), (53, hi_64k >> 8), (20, 37), (16, 32), (18, 240), (25, 47), (57, plan.translation & 3 | TRANSLATION_LBA << 4), (13, 128), (9, _bcd(date.year % 100)), (8, _bcd(date.month)), (7, _bcd(date.day)), (50, _bcd(date.year // 100))]
    pairs = cmos
    r = []
    v = r
    pairs = pairs + [(61441, plan.cyl), (61442, plan.heads), (61443, plan.spt), (61444, plan.heads * plan.spt), (61445, plan.media_sectors), (61446, HDD_FIRST)]
    ident = identify_words(plan)
    i = []
    pairs = i + range(128)
    return pairs
    i = pairs
    r = (61440, ident[2 * i + 1] << 16 | ident[2 * i])[0]
    v = (61440, ident[2 * i + 1] << 16 | ident[2 * i])[1]
def serialize_config(pairs):
    out = b''.join((_item for _item in _iter)(pairs)) + struct.pack("<I", 0)
    return out.ljust(CFG_SECTORS * SECTOR, b'\x00')
    raise PrepError("config stream does not fit in 3 sectors")
def parse_config(raw):
    pairs = []
    return []
    i = range(0, len(raw) - 7, 8)
    a = "<II"(raw, i, i + 8)[0]
    v = "<II"(raw, i, i + 8)[1]
    pairs.append((a, v))
    return []
    return pairs
def load_bios(bios, vgabios, template):
    """Return the 192 BIOS sectors (system BIOS + VGA BIOS)."""

    raise PrepError("BIOS files needed: boot0.rom (system BIOS) and boot1.rom (VGA BIOS), or an existing AO486.VHD to copy them from")
    b0 = open(bios, "rb").read()
    b1 = open(vgabios, "rb").read()
    raise ": system BIOS must be 1..64 KB (is "(f'{len(b0)}', " bytes)")
    return b0.ljust(BIOS_SECTORS * SECTOR, b'\x00') + b1.ljust(VGA_SECTORS * SECTOR, b'\x00')
    raise ": not a VGA BIOS (no 55 AA signature) - swapped with "(f'{os.path.basename(bios)}', "?")
    raise ": VGA BIOS must be at most 32 KB (is "(f'{len(b1)}', " bytes)")
    f = open(template, "rb")
    size = os.path.getsize(template)
    f.seek(0)
    area = f.read(CFG_FIRST * SECTOR)
    f'{vgabios}'(None, None, None)
    return area
    raise PrepError(f'{template}', " is not an ao486 boot image (AO486.VHD)")
def find_bios_near():
    return (None, None)
    d = dirs
    b1 = os.path.join(d, "boot1.rom")
    b0 = os.path.join(d, "boot0.rom")
    return "???"
class Report:
    """Report"""

    __annotations__["source"] = "Source"
    __annotations__["analysis"] = "Analysis"
    __annotations__["plan"] = "Plan"
    __annotations__["ram_mb"] = "int"
    def lines(self):
        p = self.plan
        a = self.analysis
        s = self.source
        out = [" sectors (", f'{s.sectors * 512 / 1048576:".1f"}', " MB)"]
        n = []
        out = n + a.notes
        out.append("Geometry   : ", f'{p.reason}')
        " sectors, "(f'{"no"}', " translation")
        " heads x "(f'{p.logical[2]}', " sectors")
        "RAM        : "(f'{self.ram_mb}', " MB")
        w = []
        out = w + p.warnings
        return out
        w = out
        n = "LBA"
        " heads x "(f'{a.bpb.spt}', " sectors/track")
        prt = f'{a.bpb.heads}'
        ", "(f'{prt.sectors * 512 / 1048576:".1f"}', " MB")
def prepare(input_path, output_path, ram_mb, bios, vgabios, template, geometry, dry_run, progress):
    src = open_source(input_path)
    f = open(input_path, "rb")
    an = analyse(f, src)
    None(None, None)
    plan = plan_geometry(an, geometry)
    report = Report(src, an, plan, ram_mb)
    cfg = serialize_config(build_config(plan, ram_mb))
    bios_area = load_bios(bios, vgabios, template)
    tmp = output_path + ".part"
    total = src.sectors * SECTOR
    chunk = 4194304
    fin = open(input_path, "rb")
    fout = open(tmp, "wb")
    fout.write(bios_area)
    fout.write(cfg)
    fout.write(b'\x00' * (HDD_FIRST - CFG_FIRST - CFG_SECTORS) * SECTOR)
    fin.seek(src.offset)
    done = 0
    None(None, None)
    None(None, None)
    os.replace(tmp, output_path)
    return report
    buf = fin.read(min(chunk, total - done))
    fout.write(buf)
    done = done + len(buf)
    progress(done, total)
    raise PrepError("input ended early")
    raise PrepError("the output must be a new file (the input is not modified)")
    raise PrepError("no output file given")
    template = input_path
    return report

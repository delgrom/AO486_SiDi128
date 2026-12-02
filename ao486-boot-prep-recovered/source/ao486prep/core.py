# Source Generated with Decompyle++
# Decompiled by MUHAMMAD SHAKIB
# GitHub: https://github.com/0xSHAK1B
# File: ao486prep.core.pyc (Python 3.12)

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
from __future__ import annotations
import datetime as _dt
import os
import struct
from dataclasses import dataclass, field
from typing import BinaryIO, Callable, List, Optional, Tuple
SECTOR = 512
BIOS_SECTORS = 128
(VGA_FIRST, VGA_SECTORS) = (128, 64)
(CFG_FIRST, CFG_SECTORS) = (192, 3)
HDD_FIRST = 256
MAX_RAM_MB = 32
MIN_RAM_MB = 2
FAT_TYPES = {
    1,
    4,
    6,
    11,
    12,
    14,
    17,
    20,
    22,
    27,
    28,
    30}
EXT_TYPES = {
    5,
    15,
    133}
(TRANSLATION_NONE, TRANSLATION_LBA) = (0, 1)

class PrepError(Exception):
    '''Problem that stops the image from being prepared.'''
    pass


def bochs_lba_heads(total_sectors = None):
    '''Logical heads the Bochs rombios reports with LBA translation (CMOS 0x39 = 1).'''
    q = total_sectors // 63 // 1024
    if q > 128:
        return 255
    if q > 64:
        return 128
    if q > 32:
        return 64
    if q > 16:
        return 32
    return 16

_LBA_HEADS_MIN_CAPACITY = {
    16: 0,
    32: 1096704,
    64: 2128896,
    128: 4193280,
    255: 8322048 }

def bochs_logical(translation, cyl = None, heads = None, spt = None, capacity = ('translation', 'int', 'cyl', 'int', 'heads', 'int', 'spt', 'int', 'capacity', 'int', 'return', 'Tuple[int, int, int]')):
    '''Logical (INT 13h) geometry the BIOS derives from the IDENTIFY data.'''
    if translation == TRANSLATION_LBA:
        h = bochs_lba_heads(capacity)
        return (min(1024, capacity // 63 // h), h, 63)
    return (None(1024, cyl), heads, spt)

Source = <NODE:12>()

def _looks_like_ao486(f = None, size = None):
    if size < (HDD_FIRST + 1) * SECTOR:
        return False
    f.seek(CFG_FIRST * SECTOR)
    cfg = f.read(CFG_SECTORS * SECTOR)
    pairs = parse_config(cfg)
    if not pairs or (lambda .0: for a, _ in .0:
a == 62512.0)(pairs()):
        return False
    f.seek(VGA_FIRST * SECTOR)
    return f.read(2) == b'U\xaa'


def open_source(path = None):
    size = os.path.getsize(path)
    if size < SECTOR:
        raise PrepError(f'''{path}: file is too small to be a disk image''')
    f = open(path, 'rb')
    head = f.read(8)
    f.seek(size - SECTOR)
    footer = f.read(SECTOR)
    if head == b'conectix':
        raise PrepError(f'''{path}: this is a dynamic/differencing Microsoft VHD. Convert it to a fixed-size (or raw) image first.''')
    data_bytes = size
    kind = 'raw'
    if footer[:8] == b'conectix':
        disk_type = struct.unpack('>I', footer[60:64])[0]
        if disk_type != 2:
            raise PrepError(f'''{path}: Microsoft VHD of type {disk_type} (only fixed VHDs are supported)''')
        data_bytes = size - SECTOR
        kind = 'raw+vhd-footer'
    if _looks_like_ao486(f, data_bytes):
        (None, None)
        return None, Source(path, HDD_FIRST * SECTOR, data_bytes // SECTOR - HDD_FIRST, 'ao486', True)
    None(None, None)
# WARNING: Decompyle incomplete

Partition = <NODE:12>()
Bpb = <NODE:12>()
Analysis = <NODE:12>()

def _decode_chs(b = dataclass):
    cyl_lo = b[2]
    sec_cyl = b[1]
    head = b[0]
    return ((sec_cyl & 192) << 2 | cyl_lo, head, sec_cyl & 63)


def parse_mbr(sector = None):
    if len(sector) < SECTOR or sector[510:512] != b'U\xaa':
        return []
    parts = None
    for i in range(4):
        e = sector[446 + 16 * i:446 + 16 * (i + 1)]
        ptype = e[4]
        (lba, n) = struct.unpack('<II', e[8:16])
        if ptype == 0 or n == 0:
            continue
        if e[0] not in (0, 128):
            
            return range(4), []
        range(4).append(Partition(i, e[0] == 128, ptype, lba, n, _decode_chs(e[1:4]), _decode_chs(e[5:8])))
    return parts


def parse_bpb(sector = None, lba = None):
    if len(sector) < SECTOR or sector[510:512] != b'U\xaa':
        return None
    if sector[0] not in (235, 233):
        return None
    (bps,) = struct.unpack('<H', sector[11:13])
    (spt, heads, hidden) = struct.unpack('<HHI', sector[24:32])
    if not bps != 512:
        if  <= 1, spt or 1, spt <= 63:
            pass
        else:
            return None
        if not  <= 1, heads or 1, heads <= 255:
            return None
            return None
    if sector[82:87] == b'FAT32':
        pass
    elif not sector[54:59].decode('ascii', 'replace').strip():
        sector[54:59].decode('ascii', 'replace').strip()
    return Bpb(lba, heads, spt, hidden, fs)


def analyse(f = None, src = None):
    a = Analysis(src.sectors)
    s0 = src.read(f, 0)
    a.partitions = parse_mbr(s0)
    if a.partitions:
        for None in cands,:
            if not p.ptype in FAT_TYPES:
                continue
        cands, = , []
        p = a.partitions, p
        cands.sort(key = (lambda p: (not (p.boot), p.index)))
        for p in cands:
            b = parse_bpb(src.read(f, p.lba), p.lba)
            if not b:
                continue
            a.bpb = b
            cands
    if not a.bpb is not None:
        a.notes.append("no FAT boot sector found: geometry can't be matched to the file system")
    return a
    

Plan = <NODE:12>()

def _lba_plan(total = None, capacity = None, reason = dataclass):
    cyl = max(1, min(16383, capacity // 1008))
    return Plan(TRANSLATION_LBA, cyl, 16, 63, capacity, total, bochs_logical(TRANSLATION_LBA, cyl, 16, 63, capacity), reason)


def plan_geometry(an = None, force = None):
    total = an.total
    if total < 2:
        raise PrepError('the disk image is empty')
    if force == 'lba':
        return _lba_plan(total, total, 'forced: LBA translation')
    if not None.bpb is not None:
        p = _lba_plan(total, total, "no file system to match: LBA translation, like MiSTer's ao486")
        if force == 'none':
            p.warnings.append('--geometry none needs a FAT boot sector to copy heads/sectors from; using LBA')
        return p
    S = an.bpb.spt
    H = None.bpb.heads
    lba_h = bochs_lba_heads(total)
    if H <= 16:
        H <= 16
        if S <= 63:
            S <= 63
    fits_chs = total // H * S <= 1024
    if force != 'lba' and fits_chs:
        cyl = max(1, total // H * S)
        plan = Plan(TRANSLATION_NONE, cyl, H, S, total, total, bochs_logical(TRANSLATION_NONE, cyl, H, S, total), f'''file system uses {H} heads x {S} sectors and the disk fits in 1024 cylinders: presented 1:1 (no translation, like tools/mksdcard.py)''')
    elif force != 'none' and S == 63 and H == lba_h:
        plan = _lba_plan(total, total, f'''file system uses {H} heads x 63 sectors = what the BIOS reports with LBA translation for this size (MiSTer ao486 images are like this)''')
    elif H <= 16 and S <= 63:
        cyl = max(1, min(65535, total // H * S))
        plan = Plan(TRANSLATION_NONE, cyl, H, S, total, total, bochs_logical(TRANSLATION_NONE, cyl, H, S, total), f'''file system uses {H} heads x {S} sectors: presented 1:1 (no translation)''')
        plan.warnings.append('the disk is larger than 1024 cylinders at this geometry; DOS (INT 13h) only reaches the first 1024 cylinders, as on a real PC')
    elif S == 63 and H in _LBA_HEADS_MIN_CAPACITY and H > lba_h:
        cap = _LBA_HEADS_MIN_CAPACITY[H]
        plan = _lba_plan(total, cap, f'''file system uses {H} heads x 63 sectors (Next186 always uses 255 heads); the drive is reported as {cap * 512 / 1073741824:.2f} GB so the BIOS picks {H} heads''')
        plan.warnings.append(f'''the drive is reported larger than the image so the BIOS uses the same geometry; don\'t create partitions or format space beyond the real image size ({total * 512 / 1048576:.0f} MB)''')
    else:
        plan = _lba_plan(total, total, 'fallback: LBA translation')
        plan.warnings.append(f'''the file system\'s geometry ({H} heads x {S} sectors) can\'t be reproduced by this BIOS (it would report {lba_h} heads x 63); DOS on this disk may not boot''')
    (lc, lh, ls) = plan.logical
    for p in an.partitions:
        if not p.lba == an.bpb.lba:
            continue
        (c, h, s) = p.chs_start
        if not s:
            continue
        if c == 1023 and h in (254, 255):
            continue
        if not (c * lh + h) * ls + s - 1 != p.lba:
            continue
        plan.warnings.append(f'''partition {p.index + 1}: its CHS start ({c}/{h}/{s}) doesn\'t match LBA {p.lba} at {lh} heads x {ls} sectors; an MBR loader that uses CHS may fail (most use the LBA value)''')
    if an.bpb.hidden != an.bpb.lba:
        plan.warnings.append(f'''boot sector says it starts at sector {an.bpb.hidden}, the partition is at {an.bpb.lba}''')
    return plan


def identify_words(plan = None):
    """486tang IDENTIFY template (tools/mksdcard.py) with this plan's geometry."""
    ident = [
        0] * 256
    cyl16 = min(16383, plan.cyl)
    cap = plan.capacity
    
    def text(first = None, words = None, s = None):
        s = s.ljust(words * 2)
        for i in range(words):
            ident[first + i] = ord(s[2 * i]) << 8 | ord(s[2 * i + 1])

    ident[0] = 64
    ident[1] = cyl16
    ident[3] = plan.heads
    ident[4] = 512 * plan.spt & 65535
    ident[5] = 512
    ident[6] = plan.spt
    text(10, 10, 'AOHD000')
    (ident[20], ident[21], ident[22]) = (3, 512, 4)
    text(27, 20, 'AO Harddrive')
    (ident[47], ident[48], ident[49]) = (16, 1, 512)
    (ident[51], ident[52], ident[53]) = (512, 512, 7)
    ident[54], ident[55], ident[56] = cyl16, plan.heads, plan.spt
    chs_cap = cyl16 * plan.heads * plan.spt
    ident[57], ident[58] = chs_cap & 65535, chs_cap >> 16 & 65535
    ident[60], ident[61] = cap & 65535, cap >> 16 & 65535
    ident[65:69] = [
        120,
        120,
        120,
        120]
    ident[80] = 126
    ident[82] = 16384
    ident[83] = 29696
    ident[84] = 16384
    ident[85] = 16384
    ident[86] = 29696
    ident[87] = 16384
    ident[93] = 24577
    ident[100], ident[101] = cap & 65535, cap >> 16 & 65535
    return ident


def _bcd(v = None):
    return v // 10 << 4 | v % 10


def build_config(plan = None, ram_mb = None, date = None):
    if not  <= MIN_RAM_MB, ram_mb or MIN_RAM_MB, ram_mb <= MAX_RAM_MB:
        pass
    
    raise PrepError(f'''RAM must be {MIN_RAM_MB}..{MAX_RAM_MB} MB (the core addresses 32 MB)''')
    if not date:
        date
    min((ram_mb - 1) * 1024, 65472) = _dt.date.today()
    hi_64k = max(0, (ram_mb - 16) * 16)
    cmos = [
        (21, 128),
        (22, 2),
        (23, ext_kb & 255),
        (24, ext_kb >> 8),
        (48, ext_kb & 255),
        (49, ext_kb >> 8),
        (52, hi_64k & 255),
        (53, hi_64k >> 8),
        (20, 37),
        (16, 32),
        (18, 240),
        (25, 47),
        (57, plan.translation & 3 | TRANSLATION_LBA << 4),
        (13, 128),
        (9, _bcd(date.year % 100)),
        (8, _bcd(date.month)),
        (7, _bcd(date.day)),
        (50, _bcd(date.year // 100))]
    for r, v in :
        pass
    pairs = , []
    r = cmos, r, v
    v = None
    pairs += [
        (61441, plan.cyl),
        (61442, plan.heads),
        (61443, plan.spt),
        (61444, plan.heads * plan.spt),
        (61445, plan.media_sectors),
        (61446, HDD_FIRST)]
    ident = identify_words(plan)
    for None in :
        pass
    , [],  += i, = range(128), i
    return pairs
    
    


def serialize_config(pairs = None):
    out = (lambda .0: for a, v in .0:
struct.pack('<II', a & 0xFFFFFFFF, v & 0xFFFFFFFF).0)(pairs()) + struct.pack('<I', 0)
    if len(out) > CFG_SECTORS * SECTOR:
        raise PrepError('config stream does not fit in 3 sectors')
    return out.ljust(CFG_SECTORS * SECTOR, b'\x00')


def parse_config(raw = None):
    pairs = []
    for i in range(0, len(raw) - 7, 8):
        (a, v) = struct.unpack('<II', raw[i:i + 8])
        if a == 0:
            
            return range(0, len(raw) - 7, 8), pairs
        if range(0, len(raw) - 7, 8) >> 16:
            
            return None, []
        None.append((a, v))
    return []


def load_bios(bios = None, vgabios = None, template = None):
    '''Return the 192 BIOS sectors (system BIOS + VGA BIOS).'''
    if template:
        f = open(template, 'rb')
        size = os.path.getsize(template)
        if not _looks_like_ao486(f, size):
            raise PrepError(f'''{template} is not an ao486 boot image (AO486.VHD)''')
        f.seek(0)
        area = f.read(CFG_FIRST * SECTOR)
        None(None, None)
        return area
    if not None or vgabios:
        raise PrepError('BIOS files needed: boot0.rom (system BIOS) and boot1.rom (VGA BIOS), or an existing AO486.VHD to copy them from')
    b0 = open(bios, 'rb').read()
    b1 = open(vgabios, 'rb').read()
    if b0 or len(b0) > BIOS_SECTORS * SECTOR:
        raise PrepError(f'''{bios}: system BIOS must be 1..64 KB (is {len(b0)} bytes)''')
    if len(b1) > VGA_SECTORS * SECTOR:
        raise PrepError(f'''{vgabios}: VGA BIOS must be at most 32 KB (is {len(b1)} bytes)''')
    if b1[:2] != b'U\xaa':
        raise PrepError(f'''{vgabios}: not a VGA BIOS (no 55 AA signature) - swapped with {os.path.basename(bios)}?''')
    return b0.ljust(BIOS_SECTORS * SECTOR, b'\x00') + b1.ljust(VGA_SECTORS * SECTOR, b'\x00')
    with None:
        if not None:
            pass
# WARNING: Decompyle incomplete


def find_bios_near(*dirs):
    for d in dirs:
        if not d:
            continue
        b1 = os.path.join(d, 'boot1.rom')
        b0 = os.path.join(d, 'boot0.rom')
        if not os.path.isfile(b0):
            continue
        if not os.path.isfile(b1):
            continue
        
        return dirs, (b0, b1)
    return (None, None)

Report = <NODE:12>()

def prepare(input_path, output_path, ram_mb, bios, vgabios = None, template = None, geometry = dataclass, dry_run = (MAX_RAM_MB, None, None, None, None, False, None), progress = ('input_path', 'str', 'output_path', 'Optional[str]', 'ram_mb', 'int', 'bios', 'Optional[str]', 'vgabios', 'Optional[str]', 'template', 'Optional[str]', 'geometry', 'Optional[str]', 'dry_run', 'bool', 'progress', 'Optional[Callable[[int, int], None]]', 'return', 'Report')):
    src = open_source(input_path)
    f = open(input_path, 'rb')
    an = analyse(f, src)
    None(None, None)
# WARNING: Decompyle incomplete


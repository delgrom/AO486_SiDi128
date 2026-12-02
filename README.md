# ao486 for SiDi128

**tdelage26** ported ao486 to the SiDi128 FPGA. The core implements a 486-class PC with MiST firmware integration for the on-screen menu, input devices, and disk images. It uses the 486tang boot-image layout to load the system BIOS, VGA BIOS, and machine configuration from the boot hard disk.

https://github.com/tdelage26/tdelage/tree/main/AO486_SiDi128

## Features

- **CPU and memory.** The Quartus project configures the 486 CPU at 40 MHz with a 64 KiB L2 cache. The primary SDRAM holds PC memory and the SVGA framebuffer. The second SDRAM is dedicated to Gravis Ultrasound samples.
- **Video.** VGA and SVGA graphics are available through the analog VGA and HDMI outputs.
- **Audio and MIDI.** Sound Blaster-compatible digital audio, AdLib/OPL FM synthesis, optional Gravis Ultrasound, CD audio, a PC speaker, and MPU-401 MIDI. The board build enables analog audio, HDMI audio, I²S, and S/PDIF.
- **Storage.** Two IDE hard drives, a floppy drive, and a virtual CD drive can be mounted from the on-screen menu.
- **Input.** PS/2 keyboard and mouse emulation, joystick swapping, and selectable two-button or four-button joystick modes.

## Prepare the boot disk with AO486 Boot Prep

[AO486 Boot Prep for Windows](../AO486%20Boot%20Prep/AO486-bootprep-windows.zip) takes an existing bootable `.vhd` or raw `.img` and writes an `AO486.VHD` ready for this core. You can start with a bootable MiSTer ao486 disk, a Next186 disk, a raw PC disk image, or an existing prepared `AO486.VHD`. The utility adds the BIOS images and writes the CMOS and IDE configuration for the disk. Your input image should already contain the operating system you want to boot.

1. Extract the ZIP into a folder. Keep `ao486prep-gui.exe`, `boot0.rom`, and `boot1.rom` together so the utility can find both BIOS files.
2. Run `ao486prep-gui.exe`. Under **Bootable disk image**, select your source `.vhd` or `.img`.
3. Under **Output (AO486.VHD)**, choose a separate path for the prepared image.
4. Set **RAM (MB)** to **32** for SiDi128, or select a smaller value if your software needs it. Leave **Geometry** on **auto** so the utility can match the disk layout.
5. Click **Make AO486.VHD**. Copy the generated file to the SiDi128 SD card.

If you have the command-line utility installed, the equivalent command is:

```sh
ao486prep source.vhd --output AO486.VHD --ram 32
```

## Boot and mount disks

Load the ao486 core on the SiDi128. Open the on-screen menu and select your prepared `AO486.VHD` under **Mount C: (boot)**. The core reads the BIOS and configuration from that image before starting the PC. Use **Reset** in the menu to restart the machine.

| Menu item | Image |
| --- | --- |
| **Mount C: (boot)** | Prepared `AO486.VHD` from AO486 Boot Prep |
| **Mount D: (VHD)** | Secondary hard disk, `.vhd` or `.img` |
| **Mount A: (floppy)** | Floppy image, `.img`, `.ima`, or `.vfd` |
| **Mount CD** | `.cue` or `.iso` CD image |

## Build the SiDi128 core

Open [the SiDi128 project](mist/ao486_SiDi128.qpf) in Quartus Prime Lite with Cyclone 10 LP device support, or compile from the `mist` directory:

```sh
quartus_sh --flow compile ao486_SiDi128
```

The build produces `mist/output_files/ao486_SiDi128.rbf`.

# ao486 for Poseidon 3

This port brings the ao486 486-class PC to the Poseidon board with the
**Cyclone IV GX EP4CGX150DF27I7** FPGA and MiST firmware. It is based on
**tdelage26**'s SiDi128 port and uses the same 486tang boot-image layout.
The `poseidon_test_gus` target adds a Gravis UltraSound Classic configuration
with 256 KiB of sample RAM in FPGA block memory.

## Features

- **CPU and memory.** 486 CPU at 25 MHz, 64 KiB of L2 cache, and one 32 MiB SDR SDRAM chip clocked at 50 MHz.
- **Video.** VGA and SVGA over analog VGA with 6 bits per RGB channel.
- **Audio and MIDI.** Sound Blaster 16-compatible digital audio, AdLib-compatible OPL3 FM synthesis, Gravis UltraSound GF1 sample synthesis, CD audio, and PC speaker over I²S. MPU-401 MIDI is routed through the board UART.
- **Storage.** Two IDE hard drives, a floppy drive, and a virtual CD drive.
- **Input.** PS/2 keyboard and mouse emulation through MiST firmware, plus two-button and four-button joystick modes.

## Memory map

The core divides the board's 32 MiB of SDRAM between the PC address space
and the SVGA framebuffer.

| Physical SDRAM range | Size | Use |
| --- | ---: | --- |
| `0x00000000`–`0x01BFFFFF` | 28 MiB | PC memory address space, including the conventional PC memory map |
| `0x01C00000`–`0x01FFFFFF` | 4 MiB | SVGA framebuffer |

Set **RAM (MB)** to **28 or less** when preparing the boot image. This
setting tells the BIOS how much memory to report to the guest.

The GUS has its own **256 KiB of sample RAM** in 256 FPGA M9K blocks.
This memory is separate from the PC SDRAM and the SVGA framebuffer. The
GF1 can access it in bytes or 16-bit words. Reads above the installed
sample RAM return `FFh` per byte, and writes above it are discarded.
The full core uses **682 of 720 M9K blocks** in the Quartus build.

## Prepare and install the boot disk

[AO486 Boot Prep for Windows](../AO486%20Boot%20Prep/AO486-bootprep-windows.zip)
takes an existing bootable `.vhd` or raw `.img` and creates a prepared
`AO486.VHD` with the system BIOS, VGA BIOS, and CMOS and IDE configuration.
The source disk should already contain the operating system you want to boot.

1. Extract the ZIP. Keep `ao486prep-gui.exe`, `boot0.rom`, and `boot1.rom` in the same folder.
2. Run `ao486prep-gui.exe`. Select the source disk under **Bootable disk image** and choose a separate output path under **Output (AO486.VHD)**.
3. Set **RAM (MB)** to **28** for the full amount available to the PC, or enter a smaller value. Leave **Geometry** on **auto**.
4. Click **Make AO486.VHD**. Name the resulting file **`AO486.VHD`** and put it **in the root of the Poseidon SD card**. The MiST firmware looks for `/AO486.VHD` when loading the core.
5. Load the Poseidon RBF. To select a boot image manually, open the MiST OSD and use **Mount C: (boot)**.

With the command-line utility, the equivalent command is

```sh
ao486prep source.vhd --output AO486.VHD --ram 28
```

| OSD entry | Image |
| --- | --- |
| **Mount C: (boot)** | Prepared `AO486.VHD` |
| **Mount D: (VHD)** | Secondary hard disk, `.vhd` or `.img` |
| **Mount A: (floppy)** | Floppy image, `.img`, `.ima`, or `.vfd` |
| **Mount CD** | CD image, `.cue` or `.iso` |

## Sound in MS-DOS

### Sound Blaster 16 and AdLib

Select **Sound Blaster 16** for digital sound in the game's setup program.
For FM music, select **AdLib** or **Sound Blaster** as offered by the game.

| Setting | Default |
| --- | --- |
| Sound Blaster base I/O | `220h` |
| Sound Blaster IRQ | `5` |
| 8-bit DMA | `1` |
| 16-bit DMA | `5` |
| AdLib / OPL3 I/O | `388h` |
| MPU-401 MIDI I/O | `330h` |

For software that reads the environment, add this line to `AUTOEXEC.BAT`

```bat
SET BLASTER=A220 I5 D1 H5 P330 T6
```

### Gravis UltraSound

The GF1 plays samples from its dedicated BRAM and mixes its stereo output
into the same I²S audio stream. In the MiST OSD, set **Gravis Ultrasound**
to **On**. Keep Sound Blaster on its default IRQ 5 to use the GUS settings
below. The core assigns the GUS to IRQ 5 if Sound Blaster is moved off IRQ 5.

| Setting | Value with Sound Blaster on IRQ 5 |
| --- | --- |
| GUS base I/O | `240h` |
| `ULTRASND` DMA fields | `7`, `7` |
| `ULTRASND` IRQ fields | `7`, `7` |
| Sample RAM | 256 KiB |

Add the following to `AUTOEXEC.BAT`

```bat
SET ULTRASND=240,7,7,7,7
```

If you installed the Gravis DOS utilities and instrument patches in
`C:\ULTRASND`, add these two lines after `SET ULTRASND`. Adjust the
path to match your installation. [Advanced Gravis UltraSound User's Guide](https://www.urr.ca/dosdrivers/gravis%20ultrasound%20classic/Ultrasound.pdf#page=57)

```bat
SET ULTRADIR=C:\ULTRASND
C:\ULTRASND\ULTRINIT.EXE
```

In the game's sound setup, select **Gravis UltraSound** for music,
digital sound, or both, depending on what the game supports. Enter
port `240h`, DMA `7`, and IRQ `7` if prompted. If the game lets you
select the devices separately, you can use the GUS for music and Sound
Blaster 16 for digital effects. Use Sound Blaster 16 or AdLib for games
that offer those options.

Quartus completed the build, and simulation verified sample RAM accesses,
a 16-bit DMA write, and the terminal-count interrupt. Audio playback on
the physical board still needs verification.

## FPGA pin assignments

The table lists the EP4CGX150DF27I7 package pins used by this target.
Bus pins follow the bit order shown. Quartus uses the assignments in
[`ao486_Poseidon.qsf`](ao486_Poseidon.qsf).

| Signal | Package pins | Function |
| --- | --- | --- |
| `CLOCK_50` | B14 | 50 MHz oscillator input |
| `VGA_R[5:0]` | AF21, AF23, AE23, AF20, AF19, AC19 | Analog VGA red |
| `VGA_G[5:0]` | AE21, AD21, AC21, AD20, AE19, AF18 | Analog VGA green |
| `VGA_B[5:0]` | AF22, AF25, AF24, AE22, AD19, AE18 | Analog VGA blue |
| `VGA_HS`, `VGA_VS` | AD18, AC18 | VGA sync |
| `CONF_DATA0` | D6 | FPGA configuration data and MiST user I/O select |
| `SPI_DI`, `SPI_DO`, `SPI_SCK` | B22, B23, C21 | MiST firmware SPI |
| `SPI_SS2`, `SPI_SS3`, `SPI_SS4` | C10, B9, B21 | Data I/O, OSD, and direct-upload selects |
| `SDRAM_A[0:12]` | L25, L26, M25, M26, N22, N23, N24, M22, M24, L23, K26, L24, K23 | SDRAM address |
| `SDRAM_DQ[0:15]` | B25, B26, C25, C26, D25, D26, E25, E26, H23, G24, G22, F24, F23, E24, D24, C24 | SDRAM data |
| `SDRAM_BA[0:1]` | J25, J26 | SDRAM bank address |
| `SDRAM_DQMH`, `SDRAM_DQML` | H24, F26 | SDRAM byte masks |
| `SDRAM_nRAS`, `SDRAM_nCAS`, `SDRAM_nWE`, `SDRAM_nCS` | H25, G26, G25, H26 | SDRAM commands |
| `SDRAM_CKE`, `SDRAM_CLK` | K24, J23 | SDRAM clock enable and clock |
| `I2S_LRCK`, `I2S_BCK`, `I2S_DATA` | AD17, AF17, AE17 | I²S audio |
| `UART_RX`, `UART_TX` | AE5, AF4 | UART for MPU-401 MIDI |
| `LED` | A23 | FPGA activity and boot status |

## Build the Poseidon core

Open the [Poseidon 3 Quartus project](ao486_Poseidon.qpf) in Quartus Prime Lite
21.1 with Cyclone IV support, or run this command from the `poseidon_test_gus` directory

```sh
quartus_sh --flow compile ao486_Poseidon
```

The build produces `output_files/ao486_Poseidon.rbf`.

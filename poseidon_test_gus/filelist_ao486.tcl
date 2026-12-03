# Use the common sources with Poseidon's SoC, adapter and GUS overrides.
set filelist [open ../mist/filelist_ao486.qsf r]
set assignments [read $filelist]
close $filelist

eval [string map {
    ../src_ao486/core/memory/main_memory.sv rtl/main_memory.sv
    ../src_ao486/core/soc/svga_fb.sv         rtl/svga_fb.sv
    ../src_ao486/core/ao486_core.v          rtl/ao486_core.v
    ../src_ao486/adapters/tang_sidi_top.v   rtl/tang_sidi_top.v
    ../src_ao486/core/soc/gus/gus_x2.v      rtl/gus_bram_x2.v
    ../src_ao486/core/soc/gus/gus.v         rtl/gus_bram.v
    {set_global_assignment -name SYSTEMVERILOG_FILE ../src_ao486/core/soc/gus/sdram.sv} {}
} $assignments]

create_clock -name CLOCK_50 -period 20.000 [get_ports {CLOCK_50}]
create_clock -name SPI_SCK -period 41.666 -waveform {20.8 41.666} [get_ports {SPI_SCK}]
derive_pll_clocks
derive_clock_uncertainty

set sdram_clk [get_clocks {clocks|system_pll|auto_generated|pll1|clk[0]}]
set cpu_clk   [get_clocks {clocks|system_pll|auto_generated|pll1|clk[2]}]
set audio_clk [get_clocks {clocks|audio_pll|auto_generated|pll1|clk[0]}]
set_clock_groups -asynchronous -group [get_clocks {SPI_SCK}] -group $audio_clk -group [get_clocks {clocks|system_pll|auto_generated|pll1|clk[*]}]

# Board I/O delays from the Poseidon 32X project.
set_input_delay -clock SPI_SCK -clock_fall 1.000 [get_ports {CONF_DATA0 SPI_DI SPI_SS2 SPI_SS3 SPI_SS4}]
set_output_delay -clock SPI_SCK 1.000 [get_ports {SPI_DO}]
set_input_delay -clock $sdram_clk -reference_pin [get_ports {SDRAM_CLK}] -max 6.4 [get_ports {SDRAM_DQ[*]}]
set_input_delay -clock $sdram_clk -reference_pin [get_ports {SDRAM_CLK}] -min 3.2 [get_ports {SDRAM_DQ[*]}]
set_output_delay -clock $sdram_clk -reference_pin [get_ports {SDRAM_CLK}] -max 1.5 [get_ports {SDRAM_DQ* SDRAM_A* SDRAM_BA* SDRAM_n* SDRAM_CKE}]
set_output_delay -clock $sdram_clk -reference_pin [get_ports {SDRAM_CLK}] -min -0.8 [get_ports {SDRAM_DQ* SDRAM_A* SDRAM_BA* SDRAM_n* SDRAM_CKE}]

set_output_delay -clock $cpu_clk -max 0 [get_ports {VGA_*}]
set_output_delay -clock $cpu_clk -min -5 [get_ports {VGA_*}]
set_false_path -to [get_ports {LED SDRAM_CLK}]

# The SDRAM starts driving after its rising edge. DQ is captured on the
# following controller cycle, after tAC has elapsed.
set mem_clk [get_clocks {clocks|system_pll|auto_generated|pll1|clk[1]}]
set_multicycle_path -from [get_ports {SDRAM_DQ[*]}] -to $mem_clk -setup -end 2
set_multicycle_path -from [get_ports {SDRAM_DQ[*]}] -to $mem_clk -hold -end 1

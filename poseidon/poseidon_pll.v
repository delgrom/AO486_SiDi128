// The CPU and SDRAM controller need phase-aligned 1x and 2x clocks.
module poseidon_pll (
    input  clock_50,
    output sdram_clk,
    output clk_sdr,
    output clk_cpu,
    output clk_audio,
    output locked
);

wire [4:0] system_clocks;
wire [4:0] audio_clocks;
assign {clk_cpu, clk_sdr, sdram_clk} = system_clocks[2:0];
assign clk_audio = audio_clocks[0];

wire system_locked, audio_locked;
assign locked = system_locked && audio_locked;

altpll #(
    .inclk0_input_frequency(20000),
    .intended_device_family("Cyclone IV GX"),
    .operation_mode("NORMAL"),
    .compensate_clock("CLK1"),
    .width_clock(5),
    .port_inclk0("PORT_USED"),
    .port_locked("PORT_USED"),
    .port_clk0("PORT_USED"),
    .port_clk1("PORT_USED"),
    .port_clk2("PORT_USED"),
    .clk0_multiply_by(1),
    .clk0_divide_by(1),
    .clk0_phase_shift("-2500"),
    .clk1_multiply_by(1),
    .clk1_divide_by(1),
    .clk2_multiply_by(1),
    .clk2_divide_by(2)
) system_pll (
    .inclk({1'b0, clock_50}),
    .clk(system_clocks),
    .locked(system_locked)
);

// 24.5833 MHz, within 0.03% of the 24.576 MHz expected by OPL3.
altpll #(
    .inclk0_input_frequency(20000),
    .intended_device_family("Cyclone IV GX"),
    .operation_mode("NORMAL"),
    .compensate_clock("CLK0"),
    .width_clock(5),
    .port_inclk0("PORT_USED"),
    .port_locked("PORT_USED"),
    .port_clk0("PORT_USED"),
    .clk0_multiply_by(59),
    .clk0_divide_by(120)
) audio_pll (
    .inclk({1'b0, clock_50}),
    .clk(audio_clocks),
    .locked(audio_locked)
);

endmodule

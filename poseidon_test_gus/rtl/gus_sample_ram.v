// 256 KiB of GF1 sample RAM. The GF1 supplies byte addresses and
// expects a complete word on read so it can select the desired byte.
module gus_sample_ram (
    input             clk,
    input             access,
    input             write,
    input             word,
    input      [19:0] addr,
    input      [15:0] din,
    output     [15:0] dout
);

wire present = addr[19:18] == 2'b00;
wire [16:0] index = addr[17:1];
wire read_word = access && !write;
wire write_word = access && write && present;

(* ramstyle = "M9K, no_rw_check" *) reg [7:0] low_bytes [0:131071];
(* ramstyle = "M9K, no_rw_check" *) reg [7:0] high_bytes [0:131071];
reg [7:0] low_q, high_q;
reg read_present;

always @(posedge clk) begin
    if (write_word && (word || !addr[0]))
        low_bytes[index] <= din[7:0];
    if (write_word && (word || addr[0]))
        high_bytes[index] <= din[15:8];
    if (read_word) begin
        low_q <= low_bytes[index];
        high_q <= high_bytes[index];
        read_present <= present;
    end
end

assign dout = read_present ? {high_q, low_q} : 16'hFFFF;

endmodule

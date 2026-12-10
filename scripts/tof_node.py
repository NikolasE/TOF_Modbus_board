"""ToF node board v1: VL53L0X -> STM32G030 -> RS485 Modbus RTU slave.
Daisy-chained on a 4-wire bus (5V, A, B, GND) via two JST-PH 4-pin connectors.
"""
from skidl import *
set_default_tool(KICAD7)

R0603 = "Resistor_SMD:R_0603_1608Metric"
C0603 = "Capacitor_SMD:C_0603_1608Metric"
C0805 = "Capacitor_SMD:C_0805_2012Metric"

def R(val, ref=None): return Part("Device", "R", value=val, footprint=R0603, **({"ref": ref} if ref else {}))
def C(val, fp=C0603): return Part("Device", "C", value=val, footprint=fp)

vbus, v5, v33, gnd = Net("VBUS"), Net("+5V"), Net("+3V3"), Net("GND")
a, b = Net("RS485_A"), Net("RS485_B")
sda, scl = Net("I2C_SDA"), Net("I2C_SCL")
xshut, tof_int = Net("TOF_XSHUT"), Net("TOF_INT")
tx, rx, de = Net("UART_TX"), Net("UART_RX"), Net("RS485_DE")
swdio, swclk, nrst = Net("SWDIO"), Net("SWCLK"), Net("NRST")
led_r, led_g, led_b, addr_rst = Net("LED_R"), Net("LED_G"), Net("LED_B"), Net("ADDR_RESET")

# --- Bus connectors (identical, pass-through): 1=5V 2=A 3=B 4=GND
for ref in ("J1", "J2"):
    j = Part("Connector_Generic", "Conn_01x04", ref=ref, value="BUS",
             footprint="Connector_JST:JST_PH_S4B-PH-SM4-TB_1x04-1MP_P2.00mm_Horizontal")
    j[1] += vbus; j[2] += a; j[3] += b; j[4] += gnd

# --- Local 5 V protection: resettable fuse in this node's branch only (VBUS passes J1->J2 unfused), TVS after the fuse
fuse = Part("Device", "Polyfuse", ref="F1", value="PTC 0.2A hold 6V", footprint="Fuse:Fuse_0805_2012Metric")
fuse[1] += vbus; fuse[2] += v5
tvs5 = Part("Device", "D_Zener", ref="D3", value="SMF5.0A", footprint="Diode_SMD:D_SOD-123F")
tvs5["K"] += v5; tvs5["A"] += gnd

# --- Bus protection + switchable 120R termination
tvs = Part("Power_Protection", "NUP2105L", ref="D1")
tvs[1] += a; tvs[2] += b; tvs[3] += gnd
rt = R("120", "R1")
jp_term = Part("Jumper", "SolderJumper_2_Open", ref="JP1", value="TERM",
               footprint="Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm")
a & rt & jp_term & b

# --- 5V -> 3V3 LDO
ldo = Part("Regulator_Linear", "XC6206PxxxMR", ref="U1", value="XC6206P332MR",
           footprint="Package_TO_SOT_SMD:SOT-23")
ldo["VI"] += v5; ldo["VO"] += v33; ldo["GND"] += gnd
cin, cout = C("10u", C0805), C("1u")
cin[1] += v5; cin[2] += gnd
cout[1] += v33; cout[2] += gnd

# --- MCU
mcu = Part("MCU_ST_STM32G0", "STM32G030F6Px", ref="U2", value="STM32G030F6P6")
mcu[4] += v33          # VDD
mcu[5] += gnd          # VSS
mcu[6] += nrst
mcu[8] += de           # PA1  USART2_DE
mcu[9] += tx           # PA2  USART2_TX
mcu[10] += rx          # PA3  USART2_RX
mcu[11] += xshut       # PA4
mcu[12] += tof_int     # PA5
mcu[15] += led_r       # PA8  TIM1_CH1 (RGB red, active low)
mcu[16] += led_g       # PA11/PA9 TIM1_CH4/CH2
mcu[17] += led_b       # PA12/PA10 TIM1_CH3
mcu[14] += addr_rst    # PA7  (internal pull-up, short JP2 at power-up -> address 247)
mcu[18] += swdio       # PA13
mcu[19] += swclk       # PA14
mcu[20] += scl         # PB6  I2C1_SCL
mcu[1] += sda          # PB7  I2C1_SDA
for n in (2, 3, 7, 13):
    mcu[n] += NC
for cval in ("100n", "4.7u"):
    c = C(cval); c[1] += v33; c[2] += gnd
c_rst = C("100n"); c_rst[1] += nrst; c_rst[2] += gnd

# --- RS485 transceiver (3.3 V)
xcvr = Part("Interface_UART", "MAX3485", ref="U3", value="SP3485EN",
            footprint="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm")
xcvr["RO"] += rx; xcvr["DI"] += tx
xcvr["~{RE}"] += de; xcvr["DE"] += de
xcvr["A"] += a; xcvr["B"] += b
xcvr["VCC"] += v33; xcvr["GND"] += gnd
c = C("100n"); c[1] += v33; c[2] += gnd
r = R("10k"); r[1] += de; r[2] += gnd        # transmitter off while MCU in reset

# --- VL53L4CD ToF sensor (same LGA12 4.4x2.4x1 package/pinout as VL53L0X/L1X)
tof = Part("Sensor_Distance", "VL53L0CXV0DH1", ref="U4", value="VL53L4CD")  # pin-to-pin compatible per ST DS13812
tof["AVDD"] += v33; tof["AVDDVCSEL"] += v33
tof["AVSSVCSEL"] += gnd
for p in tof.get_pins("GND"):
    p += gnd
tof["SDA"] += sda; tof["SCL"] += scl
tof["XSHUT"] += xshut; tof["GPIO1"] += tof_int
tof["DNC"] += NC
for cval in ("100n", "4.7u"):
    c = C(cval); c[1] += v33; c[2] += gnd
for net, val in ((sda, "3.6k"), (scl, "3.6k"), (xshut, "10k"), (tof_int, "10k")):
    r = R(val); r[1] += v33; r[2] += net

# --- Status RGB LED (common anode on +3V3, MCU sinks push-pull; G/B low R because of ~2.8-3.0 V Vf)
led = Part("Device", "LED_ARGB", ref="D2", value="RGB_CA_2020",
           footprint="LED_SMD:LED_Cree-PLCC4_2x2mm_CW")
led["A"] += v33
# XL-B2020RGBA-HF (C22461782) datasheet: footprint pad of symbol "RK" is really GREEN, "GK" is really RED.
# So R8 (on LED_R/PA8) drives green -> 100R, R9 (on LED_G/PA11) drives red -> 1k. Firmware: PA8=green, PA11=red, PA12=blue.
for k, net, val in (("RK", led_r, "100"), ("GK", led_g, "1k"), ("BK", led_b, "100")):
    r = R(val); r[1] += led[k]; r[2] += net

# --- Address reset pads
jp_addr = Part("Jumper", "SolderJumper_2_Open", ref="JP2", value="ADDR_RST",
               footprint="Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm")
jp_addr[1] += addr_rst; jp_addr[2] += gnd

# --- SWD via Tag-Connect TC2030-NL pogo footprint (no part fitted)
swd = Part("Connector", "Conn_ARM_SWD_TagConnect_TC2030-NL", ref="J3", value="TC2030-NL", footprint="Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical")
swd["VCC"] += v33; swd["SWDIO"] += swdio; swd["~{RESET}"] += nrst; swd["SWCLK"] += swclk; swd["GND"] += gnd; swd["SWO"] += NC

# --- Optional fail-safe bias (bridge JP3+JP4 on ONE node only): A pulled up, B pulled down
rb_up, rb_dn = R("330"), R("330")  # 330R: >200 mV idle even with 120R at both ends (Waveshare adapter has fixed 120R)
jp_bu = Part("Jumper", "SolderJumper_2_Open", ref="JP3", value="BIAS_A", footprint="Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm")
jp_bd = Part("Jumper", "SolderJumper_2_Open", ref="JP4", value="BIAS_B", footprint="Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm")
v33 & rb_up & jp_bu & a
b & jp_bd & rb_dn & gnd

# --- Test pads on the back
for i, (net, name) in enumerate(((vbus, "5V"), (v33, "3V3"), (gnd, "GND"), (a, "A"), (b, "B"), (tx, "TX"), (rx, "RX"), (de, "DE"), (sda, "SDA"), (scl, "SCL")), 1):
    tp = Part("Connector", "TestPoint", ref=f"TP{i}", value=name, footprint="TestPoint:TestPoint_Pad_D1.0mm")
    tp[1] += net

# --- M2 mounting holes
for ref in ("H1", "H2"):
    Part("Mechanical", "MountingHole", ref=ref, value="M2",
         footprint="MountingHole:MountingHole_2.2mm_M2")

ERC()
generate_netlist(file_="tof_node.net")

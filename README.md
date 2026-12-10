# ToF sensor node v1.0: VL53L4CD distance sensor on RS485 Modbus RTU

> [!WARNING]
> **This is a complete Claude project.** The circuit, layout, production files, scripts and this documentation were created by Claude (Anthropic's AI model) with only light human direction. Nothing here has been independently reviewed, and the boards have not been tested yet. Use it at your own risk: it is provided as is, with **absolutely no warranty** of any kind. See [LICENSE](LICENSE).

A small node board with a VL53L4CD time-of-flight distance sensor, read by an STM32G030 and reporting over RS485 Modbus RTU. Nodes are daisy-chained on a 5 V bus. v1.0 is the first production run: 10 assembled boards from JLCPCB.

![3D render, front left](renders/tof_node_v1.0_front_left.png)

| Size | Parts | DRC | JLCPCB DFM |
|---|---|---|---|
| **56 × 20 mm**, 2 layers, 1.6 mm | **29 parts**, all on top, back flat | **0 errors**, 0 unrouted | **0 red** |

<p>
<img src="renders/tof_node_v1.0_top.png" width="49%" alt="Top">
<img src="renders/tof_node_v1.0_bottom.png" width="49%" alt="Bottom">
</p>
<p>
<img src="renders/tof_node_v1.0_front_right.png" width="49%" alt="Front right">
<img src="renders/tof_node_v1.0_connector.png" width="49%" alt="Connector close-up">
</p>

*3D renders made from the KiCad file. All parts use KiCad 3D models, except the JST connectors and the RGB LED, which are drawn as simple shapes because KiCad has no model for them.*

## At a glance

| | |
|---|---|
| Sensor | `U4` VL53L4CD (I²C, XSHUT, INT) |
| MCU | `U2` STM32G030F6P6, TSSOP-20 |
| Bus | `U3` SP3485EN 3.3 V, `D1` NUP2105L ESD |
| Power | 5 V bus → `F1` PTC 0.2 A → `D3` SMF5.0A → `U1` XC6206 3.3 V |
| Connectors | `J1`/`J2` JST-PH 4-pin side entry (S4B-PH-SM4-TB): 1 5V, 2 A, 3 B, 4 GND |
| Jumpers | `JP1` 120 Ω term, `JP2` address reset, `JP3`/`JP4` 330 Ω bias (all open by default) |
| Debug | `J3` Tag-Connect TC2030-NL pads, `TP1–10` on the back |
| Fab rules | Track ≥ 0.25 mm (5 V 0.4 mm), clearance 0.15 mm, vias 0.3/0.7 mm, silk ≥ 0.18 mm from pads |
| Mounting | 2 × M2, 3 mm copper keep-out |
| Back side | Write-on fields "ID" (Modbus address) and "FW" (firmware version) |

## Example: 8 nodes on one bus

Nodes about 95 mm apart, neighbours joined J2 to J1 with 4-wire cables. Node 1 connects to the PC or Pi through a USB-RS485 dongle.

![System overview](docs/system.svg)

- **Bias and termination.** The Waveshare dongle has a fixed 120 Ω and no bias. Bridge JP3 + JP4 on node 1 only, and JP1 (120 Ω) on node 8 only. Leave every other jumper open.
- **5 V from a separate supply.** The dongle supplies A, B and GND only. 5 V is fed in at node 1 and passes through to all nodes. Expect roughly 30 mA per node, about 0.25 A for 8.
- **Addresses.** Every node ships at address 247. Plug them in one at a time and give each its own address before closing the chain. Bridging JP2 at power-up resets a node to 247.
- **Cables.** At 95 mm pitch, 100 mm cables leave a lot of slack. JST ASPHSPH24K51 (51 mm pre-crimped) with PHR-4 housings fits better, or crimp your own (SPH-002T-P0.5S).

## Requirements and how the board meets them

| Requirement | Design answer |
|---|---|
| Detect presence and approach of objects up to 30–40 cm at 1 cm resolution, about 2 mm accuracy near 5 cm | VL53L4CD time-of-flight sensor (up to ~1.3 m). 2 mm needs per-board offset calibration at 5 cm and averaging in firmware |
| Many nodes about 10 cm apart, daisy-chained | Two identical pass-through bus connectors J1/J2 on the short ends, board 56 mm long |
| Modbus RTU slave over RS485 | STM32G030 USART2 with hardware DE on PA1, SP3485EN at 3.3 V, NUP2105L bus ESD. RE tied to DE, 10 k pull-down keeps the driver off during reset |
| Whole chain runs on 5 V | 5 V passes J1→J2 on a 0.4 mm track, unfused. Each node takes its own branch through F1 (0.2 A hold PTC) and D3 (5 V TVS) into a 3.3 V LDO |
| Robust, keyed bus cable | JST-PH 4-pin side-entry SMD: 1 5V, 2 A, 3 B, 4 GND, labelled on both sides |
| Address without DIP switches | Modbus address stored in MCU flash, default 247. Bridging JP2 (PA7 to GND) at power-up resets it |
| Correct termination and fail-safe bias with the Waveshare USB-RS485 dongle as master | Dongle has a fixed 120 Ω and no bias. JP1 adds 120 Ω on the last node only. JP3/JP4 add 330 Ω bias, bridged on one node nearest the dongle |
| Status indication | RGB LED XL-B2020RGBA-HF, common anode on 3.3 V, sunk by TIM1 PWM on PA8/PA11/PA12 |
| Flat back for mounting | All parts on the top. Two M2 holes with 3 mm copper keep-out |
| Programmable and testable without a header | Tag-Connect TC2030-NL pads (SWDIO, SWCLK, NRST, 3V3, GND), test pads for 5V, 3V3, GND, A, B, TX, RX, DE, SDA, SCL on the back |
| Cheap assembled run at JLCPCB | Basic parts where possible. Vias 0.3/0.7 mm (0.2 mm ring), silk ≥ 0.18 mm from pads: JLC DFM shows no red items |

## Circuit

There is no drawn schematic. The circuit is defined in code ([`scripts/tof_node.py`](scripts/tof_node.py), SKiDL) and exported as the KiCad netlist [`kicad/tof_node.net`](kicad/tof_node.net).

```mermaid
flowchart LR
  J1["J1 bus in"] -- "5V, A, B, GND" --> J2["J2 bus out"]
  J1 -- 5V --> F1["F1 PTC 0.2 A + D3 TVS"] --> U1["U1 LDO 3.3 V"]
  J1 -- "A/B" --> D1["D1 ESD"] --> U3["U3 SP3485"]
  U3 -- "TX RX DE" --> U2["U2 STM32G030"]
  U2 -- "I2C, XSHUT, INT" --> U4["U4 VL53L4CD"]
  U2 --> D2["D2 RGB LED"]
```

## MCU pin map

| Pin | Net | Notes |
|---|---|---|
| PA1 | RS485_DE | USART2 DE, 10 k pull-down |
| PA2 | UART_TX | USART2 TX → DI |
| PA3 | UART_RX | USART2 RX ← RO |
| PA4 | TOF_XSHUT | 10 k pull-up |
| PA5 | TOF_INT | 10 k pull-up |
| PA7 | ADDR_RESET | JP2 to GND, internal pull-up |
| PA8 | LED_R | TIM1_CH1 via R8 100 Ω. **Drives the green die** (see below) |
| PA11 | LED_G | TIM1_CH4 via R9 1 k. **Drives the red die** |
| PA12 | LED_B | TIM1 via R10 100 Ω, blue |
| PA13 | SWDIO | J3 |
| PA14 | SWCLK | J3 |
| PB6 | I2C_SCL | 3.6 k pull-up |
| PB7 | I2C_SDA | 3.6 k pull-up |
| NRST | NRST | 100 nF to GND, J3 |

## Files

| Path | Contents |
|---|---|
| [`kicad/`](kicad) | KiCad 7 board, project settings and rules, netlist |
| [`production/`](production) | Gerbers + drill (zip as uploaded to JLCPCB, and single layers), BOM with LCSC part numbers, pick-and-place (CPL) with JLC rotations |
| [`renders/`](renders) | 3D renders of v1.0 |
| [`docs/`](docs) | System drawing, copper plots, LCSC part notes, own DFM check |
| [`scripts/`](scripts) | SKiDL circuit, placement, routing import, silkscreen fixes, DRC/DFM checks, 2D and 3D render scripts, toolchain setup |

## v1.0 build and lessons for the next revision

- JLCPCB build: 2 layers, 1.6 mm, green, lead-free HASL, tented vias. Standard PCBA on the top, with Confirm Parts Placement and Depanel. JLC's placement review changed only J2 (a small shift inward).
- **CPL rotations need JLC offsets.** KiCad's 0° differs from JLC's part library: J1/J2 +180°, SOT-23 (U1, D1) +180°, TSSOP/SOIC (U2, U3) −90°, VL53L4CD (U4) +180°. D2 and D3 need none. The CPL in `production/` already has them; the export script does not apply them yet.
- **RGB LED red and green swapped.** On the KiCad `LED_Cree-PLCC4_2x2mm_CW` footprint, the XL-B2020RGBA-HF's green die sits on the pad named red and vice versa. v1.0 fixes this without a board change: R8 = 100 Ω, R9 = 1 k, and the firmware maps PA8 = green, PA11 = red.
- **Connector.** The black JST C265332 sold out; v1.0 uses C265102 (genuine S4B-PH-SM4-TB, natural colour).
- **On arrival:** check U4's pin-1 mark and the LED colours on each board, then flash (STLINK-V3MINIE + TC2030-CTX-NL-STDC14; the board needs 5 V while flashing).
- **Accuracy needs calibration.** The VL53L4CD is specified at about ±7 mm; 2 mm near 5 cm assumes per-board offset calibration plus averaging.

## License

MIT, see [LICENSE](LICENSE). Hardware design files, production data, scripts and documentation are all covered.

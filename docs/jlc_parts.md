# JLCPCB parts check (JLCPCB parts API, small-qty USD; stock is a snapshot)

| Ref | Item | LCSC | MPN | Package | Type | Stock | Price | Note |
|---|---|---|---|---|---|---:|---:|---|
| F1 | PTC fuse 0.2 A | C516070 | JK-SMD0805-020-30V | 0805 | Extended | 439,892 | 0.031 | no Basic/Preferred PTC exists |
| D3 | TVS 5 V | C2857263 | SMF5.0A | SOD-123FL | Extended | 276,281 | 0.019 | Preferred alt: C2925443 SMAJ5.0A (SMA, needs footprint change) |
| U4 | ToF sensor | C3178291 | VL53L4CDV0DH/1 | LGA-12 | Extended | 11,279 | 3.19 | |
| U2 | MCU | C529330 | STM32G030F6P6TR | TSSOP-20 | Extended | 11,401 | 1.45 | |
| U3 | RS485 | C8963 | SP3485EN-L/TR | SOIC-8 | Basic | 320,571 | 0.24 | replaces MAX3485, same pinout |
| D1 | Bus ESD | C2890118 | NUP2105LT1G | SOT-23 | Extended | 181,133 | 0.054 | onsemi original C14486 |
| U1 | LDO 3.3 V | C5446 | XC6206P332MR-G | SOT-23 | Basic | 478,248 | 0.126 | |
| J1,J2 | JST PH 4p side entry | C265102 | S4B-PH-SM4-TB(LF)(SN) | SMD | Extended | 1 | 0.31 | OUT OF STOCK. Alts: C265332 (JST, black, 10k, 0.41) or C7429691 ZX-PH2.0-WT4P clone (47.7k, 0.06); verify footprint |
| D2 | RGB LED common anode | C22461782 | XL-B2020RGBA-HF | 2.1x2.1 mm | Extended | 87,126 | 0.008 | verified: anode and blue match the footprint, red and green pads are swapped (fixed via R8/R9 values and firmware); alt C2874116 |

Passives (0603/0805 R/C) are Basic. Expect ~7 Extended parts, each with a feeder-loading fee.

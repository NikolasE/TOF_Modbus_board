from collections import defaultdict
from skidl import Pin, Part, Alias, SchLib, SKIDL, TEMPLATE

from skidl.pin import pin_types

SKIDL_lib_version = '0.0.1'

tof_node = SchLib(tool=SKIDL).add_parts(*[
        Part(**{ 'name':'Conn_01x04', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Conn_01x04'}), 'ref_prefix':'J', 'fplist':[''], 'footprint':'Connector_JST:JST_PH_S4B-PH-SM4-TB_1x04-1MP_P2.00mm_Horizontal', 'keywords':'connector', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='Pin_1',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='Pin_2',func=pin_types.PASSIVE,unit=1),
            Pin(num='3',name='Pin_3',func=pin_types.PASSIVE,unit=1),
            Pin(num='4',name='Pin_4',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'Polyfuse', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Polyfuse'}), 'ref_prefix':'F', 'fplist':[''], 'footprint':'Fuse:Fuse_0805_2012Metric', 'keywords':'resettable fuse PTC PPTC polyfuse polyswitch', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='~',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='~',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'D_Zener', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'D_Zener'}), 'ref_prefix':'D', 'fplist':[''], 'footprint':'Diode_SMD:D_SOD-123F', 'keywords':'diode', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='K',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='A',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'NUP2105L', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'NUP2105L'}), 'ref_prefix':'D', 'fplist':['Package_TO_SOT_SMD:SOT-23'], 'footprint':'Package_TO_SOT_SMD:SOT-23', 'keywords':'can esd protection suppression transient', 'description':'', 'datasheet':'http://www.onsemi.com/pub_link/Collateral/NUP2105L-D.PDF', 'pins':[
            Pin(num='3',name='A',func=pin_types.PASSIVE),
            Pin(num='1',name='K',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='K',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'R', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'R'}), 'ref_prefix':'R', 'fplist':[''], 'footprint':'Resistor_SMD:R_0603_1608Metric', 'keywords':'R res resistor', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='~',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='~',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'SolderJumper_2_Open', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'SolderJumper_2_Open'}), 'ref_prefix':'JP', 'fplist':[''], 'footprint':'Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm', 'keywords':'solder jumper SPST', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='A',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='B',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'XC6206PxxxMR', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'XC6206PxxxMR'}), 'ref_prefix':'U', 'fplist':['Package_TO_SOT_SMD:SOT-23', 'Package_TO_SOT_SMD:SOT-23-3'], 'footprint':'Package_TO_SOT_SMD:SOT-23', 'keywords':'Torex LDO Voltage Regulator Fixed Positive', 'description':'', 'datasheet':'https://www.torexsemi.com/file/xc6206/XC6206.pdf', 'pins':[
            Pin(num='1',name='GND',func=pin_types.PWRIN,unit=1),
            Pin(num='2',name='VO',func=pin_types.PWROUT,unit=1),
            Pin(num='3',name='VI',func=pin_types.PWRIN,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'C', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'C'}), 'ref_prefix':'C', 'fplist':[''], 'footprint':'Capacitor_SMD:C_0805_2012Metric', 'keywords':'cap capacitor', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='~',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='~',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'STM32G030F6Px', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'STM32G030F6Px'}), 'ref_prefix':'U', 'fplist':['Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm'], 'footprint':'Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm', 'keywords':'Arm Cortex-M0+ STM32G0 STM32G0x0 Value line', 'description':'', 'datasheet':'https://www.st.com/resource/en/datasheet/stm32g030f6.pdf', 'pins':[
            Pin(num='1',name='PB7/PB8',func=pin_types.BIDIR,unit=1),
            Pin(num='10',name='PA3',func=pin_types.BIDIR,unit=1),
            Pin(num='11',name='PA4',func=pin_types.BIDIR,unit=1),
            Pin(num='12',name='PA5',func=pin_types.BIDIR,unit=1),
            Pin(num='13',name='PA6',func=pin_types.BIDIR,unit=1),
            Pin(num='14',name='PA7',func=pin_types.BIDIR,unit=1),
            Pin(num='15',name='PB0/PB1/PB2/PA8',func=pin_types.BIDIR,unit=1),
            Pin(num='16',name='PA11/PA9',func=pin_types.BIDIR,unit=1),
            Pin(num='17',name='PA12/PA10',func=pin_types.BIDIR,unit=1),
            Pin(num='18',name='PA13',func=pin_types.BIDIR,unit=1),
            Pin(num='19',name='PA14/PA15',func=pin_types.BIDIR,unit=1),
            Pin(num='2',name='PC14/PB9',func=pin_types.BIDIR,unit=1),
            Pin(num='20',name='PB3/PB4/PB5/PB6',func=pin_types.BIDIR,unit=1),
            Pin(num='3',name='PC15',func=pin_types.BIDIR,unit=1),
            Pin(num='4',name='VDD',func=pin_types.PWRIN,unit=1),
            Pin(num='5',name='VSS',func=pin_types.PWRIN,unit=1),
            Pin(num='6',name='NRST',func=pin_types.INPUT,unit=1),
            Pin(num='7',name='PA0',func=pin_types.BIDIR,unit=1),
            Pin(num='8',name='PA1',func=pin_types.BIDIR,unit=1),
            Pin(num='9',name='PA2',func=pin_types.BIDIR,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'MAX3485', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'MAX3485'}), 'ref_prefix':'U', 'fplist':['', ''], 'footprint':'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', 'keywords':'RS-485 RS-422 UART line-driver transceiver', 'description':'', 'datasheet':'https://datasheets.maximintegrated.com/en/ds/MAX3483-MAX3491.pdf', 'pins':[
            Pin(num='1',name='RO',func=pin_types.OUTPUT,unit=1),
            Pin(num='2',name='~{RE}',func=pin_types.INPUT,unit=1),
            Pin(num='3',name='DE',func=pin_types.INPUT,unit=1),
            Pin(num='4',name='DI',func=pin_types.INPUT,unit=1),
            Pin(num='5',name='GND',func=pin_types.PWRIN,unit=1),
            Pin(num='6',name='A',func=pin_types.BIDIR,unit=1),
            Pin(num='7',name='B',func=pin_types.BIDIR,unit=1),
            Pin(num='8',name='VCC',func=pin_types.PWRIN,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'VL53L0CXV0DH1', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'VL53L0CXV0DH1'}), 'ref_prefix':'U', 'fplist':['Sensor_Distance:ST_VL53L1x', 'Sensor_Distance:ST_VL53L1x'], 'footprint':'Sensor_Distance:ST_VL53L1x', 'keywords':'VL53L0x ToF', 'description':'', 'datasheet':'https://www.st.com/resource/en/datasheet/vl53l0x.pdf', 'pins':[
            Pin(num='1',name='AVDDVCSEL',func=pin_types.PWRIN,unit=1),
            Pin(num='10',name='SCL',func=pin_types.INPUT,unit=1),
            Pin(num='11',name='AVDD',func=pin_types.PWRIN,unit=1),
            Pin(num='12',name='GND',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='AVSSVCSEL',func=pin_types.PWRIN,unit=1),
            Pin(num='3',name='GND',func=pin_types.PWRIN,unit=1),
            Pin(num='4',name='GND',func=pin_types.PASSIVE,unit=1),
            Pin(num='5',name='XSHUT',func=pin_types.INPUT,unit=1),
            Pin(num='6',name='GND',func=pin_types.PASSIVE,unit=1),
            Pin(num='7',name='GPIO1',func=pin_types.OPENCOLL,unit=1),
            Pin(num='8',name='DNC',func=pin_types.NOCONNECT,unit=1),
            Pin(num='9',name='SDA',func=pin_types.BIDIR,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'LED_ARGB', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'LED_ARGB'}), 'ref_prefix':'D', 'fplist':[''], 'footprint':'LED_SMD:LED_Cree-PLCC4_2x2mm_CW', 'keywords':'LED RGB diode', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='A',func=pin_types.PASSIVE,unit=1),
            Pin(num='2',name='RK',func=pin_types.PASSIVE,unit=1),
            Pin(num='3',name='GK',func=pin_types.PASSIVE,unit=1),
            Pin(num='4',name='BK',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'Conn_ARM_SWD_TagConnect_TC2030-NL', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'Conn_ARM_SWD_TagConnect_TC2030-NL'}), 'ref_prefix':'J', 'fplist':['Connector:Tag-Connect_TC2030-IDC-FP_2x03_P1.27mm_Vertical', 'Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical'], 'footprint':'Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical', 'keywords':'Cortex Debug Connector ARM SWD JTAG', 'description':'', 'datasheet':'https://www.tag-connect.com/wp-content/uploads/bsk-pdf-manager/TC2030-CTX_1.pdf', 'pins':[
            Pin(num='1',name='VCC',func=pin_types.PWRIN),
            Pin(num='2',name='SWDIO',func=pin_types.BIDIR),
            Pin(num='3',name='~{RESET}',func=pin_types.OPENCOLL),
            Pin(num='4',name='SWCLK',func=pin_types.OUTPUT),
            Pin(num='5',name='GND',func=pin_types.PWRIN),
            Pin(num='6',name='SWO',func=pin_types.INPUT)], 'unit_defs':[] }),
        Part(**{ 'name':'TestPoint', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'TestPoint'}), 'ref_prefix':'TP', 'fplist':[''], 'footprint':'TestPoint:TestPoint_Pad_D1.0mm', 'keywords':'test point tp', 'description':'', 'datasheet':'~', 'pins':[
            Pin(num='1',name='1',func=pin_types.PASSIVE,unit=1)], 'unit_defs':[] }),
        Part(**{ 'name':'MountingHole', 'dest':TEMPLATE, 'tool':SKIDL, 'aliases':Alias({'MountingHole'}), 'ref_prefix':'H', 'fplist':[''], 'footprint':'MountingHole:MountingHole_2.2mm_M2', 'keywords':'mounting hole', 'description':'', 'datasheet':'~' })])
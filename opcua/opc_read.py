"""
OPC UA client for the ProductionLine_OEE demo.

Connects to the S7-1500 OPC UA server and reads the DB_ProductionData tags.

Requirements:
    pip install asyncua

PLCSIM Advanced note:
    The OPC UA server is reachable only when the PLCSIM Advanced instance uses
    the "TCP/IP Single Adapter" online access mode. In "PLCSIM" (local) mode the
    server is not exposed on the network.
"""

import asyncio
from asyncua import Client


async def main():
    url = "opc.tcp://192.168.0.1:4840"
    client = Client(url)
    client.set_user("OpcUaUser")
    client.set_password("OpcUa1234")

    await client.connect()
    print("Connected to PLC.\n")

    # DB_ProductionData tags
    tags = {
        "Conveyor_Running":  'ns=3;s="DB_ProductionData"."Conveyor_Running"',
        "Conveyor_Speed":    'ns=3;s="DB_ProductionData"."Conveyor_Speed"',
        "Production_Count":  'ns=3;s="DB_ProductionData"."Production_Count"',
        "Reject_Count":      'ns=3;s="DB_ProductionData"."Reject_Count"',
        "Planned_Count":     'ns=3;s="DB_ProductionData"."Planned_Count"',
        "Run_Time":          'ns=3;s="DB_ProductionData"."Run_Time"',
        "Stop_Time":         'ns=3;s="DB_ProductionData"."Stop_Time"',
        "Planned_Time":      'ns=3;s="DB_ProductionData"."Planned_Time"',
        "Energy_kWh":        'ns=3;s="DB_ProductionData"."Energy_kWh"',
        "OEE_Availability":  'ns=3;s="DB_ProductionData"."OEE_Availability"',
        "OEE_Performance":   'ns=3;s="DB_ProductionData"."OEE_Performance"',
        "OEE_Quality":       'ns=3;s="DB_ProductionData"."OEE_Quality"',
        "OEE_Overall":       'ns=3;s="DB_ProductionData"."OEE_Overall"',
        "Cycle_Time":        'ns=3;s="DB_ProductionData"."Cycle_Time"',
        "Machine_Fault":     'ns=3;s="DB_ProductionData"."Machine_Fault"',
        "Instant_Power_kW":  'ns=3;s="DB_ProductionData"."Instant_Power_kW"',
        "Sealing_Temp":      'ns=3;s="DB_ProductionData"."Sealing_Temp"',
    }

    print("=" * 50)
    print("  ProductionLine_OEE - Live Data")
    print("=" * 50)
    for name, node_id in tags.items():
        try:
            node = client.get_node(node_id)
            value = await node.read_value()
            if isinstance(value, float):
                print(f"  {name:25s}: {value:.3f}")
            else:
                print(f"  {name:25s}: {value}")
        except Exception as e:
            print(f"  {name:25s}: ERROR - {e}")
    print("=" * 50)

    await client.disconnect()
    print("\nConnection closed.")


asyncio.run(main())

"""
Live OPC UA client for the ProductionLine_OEE demo.

Same connection as opc_read.py, but refreshes the key production / OEE tags
once per second in place, so the terminal shows the values updating live.

Requirements:
    pip install asyncua

Stop with Ctrl+C.
"""

import asyncio
import os
from asyncua import Client


async def main():
    url = "opc.tcp://192.168.0.1:4840"
    client = Client(url)
    client.set_user("OpcUaUser")
    client.set_password("OpcUa1234")

    await client.connect()

    tags = {
        "Conveyor_Running":  'ns=3;s="DB_ProductionData"."Conveyor_Running"',
        "Production_Count":  'ns=3;s="DB_ProductionData"."Production_Count"',
        "Reject_Count":      'ns=3;s="DB_ProductionData"."Reject_Count"',
        "Planned_Count":     'ns=3;s="DB_ProductionData"."Planned_Count"',
        "Run_Time":          'ns=3;s="DB_ProductionData"."Run_Time"',
        "OEE_Availability":  'ns=3;s="DB_ProductionData"."OEE_Availability"',
        "OEE_Performance":   'ns=3;s="DB_ProductionData"."OEE_Performance"',
        "OEE_Quality":       'ns=3;s="DB_ProductionData"."OEE_Quality"',
        "OEE_Overall":       'ns=3;s="DB_ProductionData"."OEE_Overall"',
        "Instant_Power_kW":  'ns=3;s="DB_ProductionData"."Instant_Power_kW"',
        "Sealing_Temp":      'ns=3;s="DB_ProductionData"."Sealing_Temp"',
    }
    nodes = {name: client.get_node(nid) for name, nid in tags.items()}

    try:
        while True:
            os.system("cls" if os.name == "nt" else "clear")
            print("=" * 50)
            print("  ProductionLine_OEE - Live Data")
            print("=" * 50)
            for name, node in nodes.items():
                value = await node.read_value()
                if isinstance(value, float):
                    print(f"  {name:25s}: {value:.3f}")
                else:
                    print(f"  {name:25s}: {value}")
            print("=" * 50)
            print("  (Ctrl+C to stop)")
            await asyncio.sleep(1.0)
    except KeyboardInterrupt:
        pass
    finally:
        await client.disconnect()
        print("\nConnection closed.")


asyncio.run(main())

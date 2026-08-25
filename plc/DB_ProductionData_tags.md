# DB_ProductionData [DB1] — Tag Reference

Central data block holding all process, production and OEE values.
All HMI objects, the OPC UA server and the Node-RED dashboard read from
these tags.

## Boolean

| Tag | Description |
|---|---|
| Conveyor_Running | Line running / stopped (START/STOP) |
| Filling_Active | Filling station active pulse |
| Labeling_Active | Labeling station active pulse |
| Machine_Fault | Machine fault active |
| Fault_Triggered | One-shot flag so a fault fires only once per boundary |

## Integer

| Tag | Description |
|---|---|
| Production_Count | Total products produced in the current batch |
| Reject_Count | Rejected products in the current batch |
| Planned_Count | Target quantity (operator input) |

## Real

| Tag | Description | Unit |
|---|---|---|
| Conveyor_Speed | Conveyor speed | m/s |
| Run_Time | Accumulated running time | s |
| Stop_Time | Accumulated stopped time | s |
| Planned_Time | Planned production time (Planned_Count * Cycle_Time) | s |
| Timer_Acc | Cycle timer accumulator | s |
| Cycle_Time | Time per product (from recipe) | s |
| Energy_kWh | Accumulated energy consumption | kWh |
| OEE_Availability | Availability factor | % |
| OEE_Performance | Performance factor | % |
| OEE_Quality | Quality factor | % |
| OEE_Overall | Overall OEE (A x P x Q) | % |
| Instant_Power_kW | Instantaneous power (trend) | kW |
| Sealing_Temp | Sealing temperature (trend) | °C |

## Word

| Tag | Description |
|---|---|
| Alarm_Word | Alarm bitfield. Bit 0 = Machine fault (WinCC discrete alarm trigger) |

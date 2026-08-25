# ProductionLine_OEE

A packaging-line automation project that calculates **OEE (Overall Equipment
Effectiveness)** on a Siemens S7-1500 PLC and exposes the live data to a
digitalization layer over **OPC UA** — consumed by a Python client and a
Node-RED web dashboard. A TP900 Comfort HMI provides the operator interface.

The project runs fully in simulation (PLCSIM Advanced), so no physical
hardware is required to reproduce it.

![System architecture](docs/architecture.svg)

## Demo — role-based access control

![Role-based access control demo](docs/demo_security.gif)

The operator logs in and runs the line, but resetting a machine fault is
restricted to the administrator role. When the operator presses **Fault Reset**
the HMI asks for credentials again; only after logging in as the administrator
does the fault clear.

## Demo — recipe-driven cycle time

![Recipe demo](docs/demo_recipe.gif)

Each product recipe (juice 330 ml, water 500 ml, milk 1000 ml) defines its own
cycle time. The operator selects a recipe, downloads it to the PLC, and the
production rate on the root screen changes accordingly.

## Demo — OEE detail & trends

![OEE detail and trend demo](docs/demo_oee_trend.gif)

The OEE detail screen breaks the overall figure into its Availability,
Performance and Quality factors, and the trend screen plots OEE, instantaneous
power and sealing temperature over time.

## Demo — Python OPC UA client (digitalization layer)

![Python OPC UA client demo](docs/demo_python.gif)

A standalone Python client connects to the S7-1500 OPC UA server and reads the
live production and OEE tags — no Siemens software involved on the client side.
This is the core of the digitalization layer: shop-floor data made available to
any external system.

## Demo — Node-RED dashboard (digitalization layer)

![Node-RED dashboard demo](docs/demo_nodered.gif)

A Node-RED flow reads the same OPC UA tags and renders a live web dashboard:
an OEE gauge, a production counter and charts for sealing temperature and
power. The flow layout is shown in
[`docs/screenshots/nodered_flow.png`](docs/screenshots/nodered_flow.png).

---

## Overview

A bottling / packaging line is simulated inside the PLC: products are produced
on a cycle, rejects and machine faults occur at fixed intervals, and energy and
process values (power, sealing temperature) are generated for trending. From
this live data the PLC continuously computes the three OEE factors and the
overall OEE.

The same data block is published through the S7-1500 built-in OPC UA server,
which lets external, non-Siemens tools read the shop-floor data — the core idea
behind industrial digitalization.

## Tech stack

| Layer | Technology |
|---|---|
| PLC | Siemens S7-1516-3 PN/DP, TIA Portal V19, SCL |
| Simulation | PLCSIM Advanced V6.0 |
| HMI | TP900 Comfort, WinCC Comfort |
| Connectivity | OPC UA (S7-1500 built-in server, port 4840) |
| Client | Python 3, asyncua |
| Dashboard | Node.js, Node-RED, node-red-contrib-opcua, node-red-dashboard |

## OEE logic

OEE is the product of three factors:

```
Availability = Run_Time / Planned_Time
Performance  = (Production_Count * Cycle_Time) / Run_Time
Quality      = (Production_Count - Reject_Count) / Production_Count
OEE          = Availability * Performance * Quality
```

Planned time is derived automatically from the operator's target quantity
(`Planned_Count * Cycle_Time`), so the operator only enters the target. Each
factor is capped at 100%. The full logic is in
[`plc/FC_OEE_Calc.scl`](plc/FC_OEE_Calc.scl).

## PLC program

Two SCL functions called cyclically from `Main [OB1]`:

- **[`FC_Simulation`](plc/FC_Simulation.scl)** — simulates the line: one
  product per cycle time, one reject every 50 products, one fault every 200
  products (one-shot), automatic batch reset on restart, a fault interlock that
  stops the conveyor, and energy / power / temperature signals for trends.
- **[`FC_OEE_Calc`](plc/FC_OEE_Calc.scl)** — computes Availability,
  Performance, Quality and Overall OEE.

All data lives in a single data block, `DB_ProductionData` — see the
[tag reference](plc/DB_ProductionData_tags.md).

Selected design decisions worth noting:

- **Floating-point cycle accumulator** keeps timing accurate and prevents OEE
  from exceeding 100%.
- **One-shot fault flag** so a fault triggers once per boundary instead of
  every scan.
- **Word-type alarm tag** (`Alarm_Word`, bit 0) because WinCC Comfort discrete
  alarms require a Word/Int trigger, not a Bool.

## HMI (TP900 Comfort)

- **Root screen** — START/STOP with status animation, fault reset, target
  quantity input, and live OEE / production / energy output fields.
- **OEE detail** — bar view of Overall, Availability, Performance, Quality.
- **Trend** — OEE, instantaneous power and sealing temperature curves.
- **Alarms** — discrete alarm driven by the PLC alarm word.
- **Recipes** — three products (juice 330 ml, water 500 ml, milk 1000 ml),
  each defining a cycle time; the operator selects a recipe, downloads it to the
  PLC, then starts production.
- **User management** — two roles. Operators can run the line (start/stop,
  target, recipes); resetting faults and managing users are restricted to the
  administrator role.

## Digitalization layer

### Python OPC UA client
[`opcua/opc_read.py`](opcua/opc_read.py) connects to the server with `asyncua`
and reads the OEE and production tags once. [`opcua/opc_read_live.py`](opcua/opc_read_live.py)
does the same but refreshes in place once per second for a live view. Node IDs
follow the S7-1500 optimized-DB format: `ns=3;s="DB_ProductionData"."OEE_Overall"`.

### Node-RED dashboard
[`nodered/flow.json`](nodered/flow.json) polls the server every few seconds and
renders a live web dashboard: an OEE gauge, a production counter and charts for
sealing temperature and power.

## How to run (simulation)

1. Start **PLCSIM Advanced**, create an S7-1500 instance and set it to RUN.
2. Open the project in **TIA Portal V19** and download to PLC_1.
3. **HMI:** right-click HMI_1 → Start simulation.
4. **OPC UA tools:** set the PLCSIM online access to *TCP/IP Single Adapter*,
   then run `python opcua/opc_read.py` or import `nodered/flow.json` into
   Node-RED (`http://localhost:1880`, dashboard at `/ui`).

> The HMI simulation and the OPC UA tools use different PLCSIM online-access
> modes and cannot run at the same time in simulation. This is a PLCSIM
> constraint only; on real hardware both run concurrently.

## Screenshots

See [`docs/screenshots/`](docs/screenshots/).

<!--
Add: HMI root screen, OEE detail, trend, alarm view,
Node-RED dashboard, Python client output.
-->

## Author

**Yusuf Özeser** — Electrical & Electronics Engineer

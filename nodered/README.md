# Node-RED flow

[`flow.json`](flow.json) is the dashboard flow: an inject node polls the OPC UA
tags on a timer, one OPC UA client per tag reads a value, and the values feed
the gauges, text fields and charts of the OEE Monitor dashboard.

> The OPC UA password has been removed from `flow.json`. After importing, open
> the OPC UA endpoint node and set the password (`OpcUa1234` in this project).

## Import

1. Menu → **Import** → paste the contents of `flow.json` (or upload it).
2. Deploy.

## Endpoint configuration

- Endpoint: `opc.tcp://192.168.0.1:4840`
- Security policy: `None`, Security mode: `None`
- Credentials: `OpcUaUser` / `OpcUa1234`

> Use a separate OPC UA **Client** node per item. Sharing one client across all
> items triggers `BadTooManySessions`.

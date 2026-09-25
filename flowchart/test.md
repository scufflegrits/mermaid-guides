# Sample Topology: Site A / Site B via L2TPv3 over WAN

A simple UTF-8 box-drawing network diagram showing two Cisco access-layer
sites connected across a WAN by a triple L2TPv3 pseudowire, protected by
IPSec (ESP) in transport mode.

## Topology

```text
┌───────────────────┐
│  SiteA_Cisco9300  │
└─────────┬─────────┘
          │ TRUNK
          ▼
┌───────────────────┐
│  SiteA_Cisco4321  │
└─────────┬─────────┘
          │ L2TPv3 pseudowire x3
          │ IPSec (ESP) transport
          ▼
      ┌───────┐
      │  WAN  │
      └───┬───┘
          │ L2TPv3 pseudowire x3
          │ IPSec (ESP) transport
          ▼
┌───────────────────┐
│    SiteB_Router   │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│    SiteB_Switch   │
└───────────────────┘
```

- `SiteA_Cisco9300` trunks to `SiteA_Cisco4321`, which originates three
  L2TPv3 pseudowires across the WAN, each protected by an IPSec (ESP)
  transport-mode tunnel.
- `SiteB_Router` terminates the three pseudowires and connects down to
  `SiteB_Switch`.

# DHCP lease through a relay (new diagram)

Tests a sequence diagram with an acquisition `loop` holding an `alt` (ACK or NAK), a renewal `loop` after it that bypasses the relay, and a white text halo where the relay lifeline passes behind messages. From outside review 03. Exercises MMD-TYPE-03, MMD-LAYOUT-02, and MMD-STY-05.

```mermaid
---
config:
  # The only built-in theme meant to be customized.
  theme: base
  # Stabilize the shape contract; Mermaid 12 defaults to neo.
  look: classic
  # No layout key: sequence diagrams do not use the layout engines.
  # Keep the renewal labels legible where the unused relay lifeline passes behind them.
  themeCSS: ".messageText, .loopText { paint-order: stroke; stroke: #ffffff; stroke-width: 4px; stroke-linejoin: round; }"
  # Full light set for actors, lifelines, messages, boxes, and notes.
  themeVariables:
    darkMode: false
    background: "#ffffff"
    primaryTextColor: "#0f172a"
    textColor: "#0f172a"
    actorBkg: "#eff6ff"
    actorTextColor: "#0f172a"
    actorBorder: "#2563eb"
    actorLineColor: "#64748b"
    signalColor: "#64748b"
    signalTextColor: "#0f172a"
    labelBoxBkgColor: "#f8fafc"
    labelBoxBorderColor: "#64748b"
    labelTextColor: "#0f172a"
    loopTextColor: "#0f172a"
    noteBkgColor: "#fefce8"
    noteTextColor: "#0f172a"
    noteBorderColor: "#a16207"
---
%% Initial acquisition is relayed. Renewal starts only after acquisition succeeds.
sequenceDiagram
  %% The participant box paints the lifelines on both page backgrounds.
  box rgb(255,255,255)
    participant CLIENT as client
    participant RELAY as relay
    participant DHCP as dhcp
    participant DNS as dns
  end

  %% A NAK repeats the whole acquisition attempt, starting with DISCOVER.
  rect rgb(255,255,255)
    loop Until ACK
      CLIENT->>RELAY: Broadcast DISCOVER
      RELAY->>DHCP: Forward DISCOVER
      DHCP-->>RELAY: OFFER
      RELAY-->>CLIENT: Forward OFFER
      CLIENT->>RELAY: Broadcast REQUEST
      RELAY->>DHCP: Forward REQUEST
      alt Address still free
        DHCP-->>RELAY: ACK
        RELAY-->>CLIENT: Forward ACK
        DHCP->>DNS: Register host name
      else Address unavailable
        DHCP-->>RELAY: NAK
        RELAY-->>CLIENT: Forward NAK
      end
    end

    %% The relay is bypassed during repeated renewal.
    loop At half the lease time while host stays up
      CLIENT->>DHCP: REQUEST to renew
      DHCP-->>CLIENT: ACK
    end
  end
```

**Legend.** Solid arrows show requests or registration, and dashed arrows show replies. A NAK returns to the start of the acquisition loop, which begins with DISCOVER.

## Facts

The source of truth this diagram was drawn from, as outside review 03 was given it
(the system is fictitious). Check any edit to the diagram against these facts, not
only against the render check.

A host gets and keeps a DHCP lease through a relay.

- Participants: the host's DHCP client (`client`), the router's DHCP relay
  (`relay`), the DHCP server (`dhcp`), and the DNS server (`dns`).
- `client` broadcasts DISCOVER; `relay` forwards it to `dhcp`. `dhcp` sends
  OFFER to `relay`, which forwards it to `client`.
- `client` broadcasts REQUEST, forwarded the same way.
- If the address is still free, `dhcp` sends ACK (through `relay`) and then
  registers the host's name with `dns`. If not, `dhcp` sends NAK (through
  `relay`), and `client` starts again from DISCOVER; nothing goes to `dns`.
- After an ACK, while the host stays up, at half the lease time `client` sends
  REQUEST to renew, directly to `dhcp` (not through `relay`), and `dhcp`
  answers ACK directly. This repeats.
- `dns` never sends anything to `client` or `relay`.

Meaning checks:

- Every message above is drawn, in order, between the right participants.
- ACK and NAK are alternatives; the DNS registration happens only after
  ACK.
- The renewal is shown as repeating, goes directly between `client` and
  `dhcp`, and comes only after an ACK.
- `dns` sends nothing to `client` or `relay`.

Rendering checks (as prompt 03 gave them):

- The white participant box and the white message region line up, with no
  dark notch on either side, in the dark screenshot.
- No message text overlaps a fragment label.

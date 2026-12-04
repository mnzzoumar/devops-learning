Routing & NAT

## Routing

Routing determines how IP packets travel between networks. Routers use routing tables to select the next hop towards a destination.

### Routing Table

| Field | Description |
| Destination | Target network/prefix |
| Gateway | Next-hop router |
| Interface | Outgoing network interface |
| Metric | Route preference/cost |

Default IPv4 route: `0.0.0.0/0`

Routers generally prefer the most specific matching prefix.

---

## Static vs Dynamic Routing

| Static | Dynamic |
| Manually configured | Learns routes using protocols |
| Predictable | Adapts to network changes |
| Suitable for simple networks | Useful in complex networks |

### Routing Protocols

- **OSPF:** Link-state routing, commonly used within organisations.
- **BGP:** Path-vector routing, used extensively between autonomous systems on the internet.

---

## NAT — Network Address Translation

NAT translates IP addressing information between networks. Commonly used to enable private IPv4 devices to communicate with public networks.

### NAT Types

| Type | Description |
| Static NAT | Fixed one-to-one mapping |
| Dynamic NAT | Addresses mapped from a pool |
| PAT | Multiple private devices share a public IP using port translations |

### PAT Example

```text
192.168.1.10:5001 → 203.0.113.5:4001
192.168.1.11:5002 → 203.0.113.5:4002
```

Different port mappings allow multiple devices to share one public address. NAT is not a replacement for a firewall.

---

## Useful Commands

```bash
ip route               # View routing table
ip addr                # View interface IPs
traceroute example.com # Trace network path
curl ifconfig.me       # Check public-facing IP
```

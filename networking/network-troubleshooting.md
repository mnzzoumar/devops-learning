Network Troubleshooting

## Useful Linux Commands

| Command | Purpose |
| `ping` | Test ICMP reachability and latency |
| `nslookup` | Basic DNS queries |
| `dig` | Detailed DNS inspection |
| `traceroute` | Investigate network hops |
| `ip addr` | View IP addresses and interfaces |
| `ip route` | View routing table |
| `ss` | Inspect sockets and listening ports |
| `curl` | Test HTTP(S) requests |

---

## Command Examples

```bash
ping -c 4 example.com       # Send 4 ICMP probes
nslookup example.com        # Query DNS
dig example.com             # Inspect DNS response
traceroute example.com      # Trace network path
ip addr                     # Display interface addresses
ip route                    # Display routing table
ss -tuln                    # Show listening TCP/UDP sockets
curl -I https://example.com # Request HTTP headers
```

---

## Troubleshooting Workflow

| Step | Check | Question |
| 1 | IP Configuration | Does the device have the correct IP? |
| 2 | Connectivity | Can the destination be reached? |
| 3 | DNS | Does the hostname resolve correctly? |
| 4 | Routing | Is traffic following the expected route? |
| 5 | Ports & Firewall | Is the required traffic permitted and service listening? |
| 6 | Application | Is the service responding correctly? |

---

## Common Scenarios

**Hostname fails, IP works**
- Investigate DNS resolution and local hostname configuration.

**Host responds, application fails**
- Check service ports, firewall rules and application logs.

**Connection times out**
- Investigate routing, filtering and destination availability.

**Ping fails**
- Does not automatically mean the host is down; ICMP may be blocked.

### Troubleshooting Principle

Identify the failing layer before changing configurations. Avoid assuming every connectivity problem is an application problem.

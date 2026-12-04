IP Addressing & Subnetting

## IPv4 vs IPv6

| Feature | IPv4 | IPv6 |
| Address Size | 32 bits | 128 bits |
| Format | 192.168.1.10 | 2001:db8::1 |
| Address Space | ~4.3 billion | Vastly larger |
| Notation | Decimal octets | Hexadecimal groups |

### Private IPv4 Ranges

- `10.0.0.0/8`
- `172.16.0.0/12`
- `192.168.0.0/16`

Private IP addresses are not directly routable across the public internet.

---

## Subnetting

Subnetting divides an IP network into smaller networks.

Benefits:
- Organised IP allocation.
- Smaller broadcast domains.
- Easier routing and network segmentation.

### CIDR Notation

Example: `192.168.1.0/24`

- `/24` = 24 network bits.
- Remaining 8 bits = host portion.
- Subnet mask = `255.255.255.0`.

### Common Subnet Sizes

| CIDR | Subnet Mask | Total IPs | Usable Hosts* |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |

## Binary Fundamentals

Each IPv4 octet contains 8 bits.

| Bit Value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

Example:

`192` = `11000000`

Because 128 + 64 = 192.

Binary conversion helps calculate subnet boundaries, network addresses and broadcast addresses.

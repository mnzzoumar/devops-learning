Models & Protocols

## OSI Model

The OSI model divides network communication into seven conceptual layers.

| Layer | Name | Purpose |
| 7 | Application | Network services: HTTP, DNS |
| 6 | Presentation | Data formatting, encoding, encryption |
| 5 | Session | Session management |
| 4 | Transport | TCP, UDP and ports |
| 3 | Network | IP addressing and routing |
| 2 | Data Link | Frames, MAC addresses |
| 1 | Physical | Cables, signals and bits |

---

## TCP/IP Model

A simplified four-layer model used to describe internet communication.

| Layer | Examples |
| Application | HTTP, DNS, SMTP |
| Transport | TCP, UDP |
| Internet | IPv4, IPv6 |
| Network Access | Ethernet, Wi-Fi |

---

## TCP vs UDP

| Feature | TCP | UDP |
| Connection | Connection-oriented | Connectionless |
| Reliability | Reliable, ordered delivery | No delivery guarantee |
| Handshake | Three-way handshake | No transport handshake |
| Overhead | Higher | Lower |
| Common Uses | Web, SSH, email | DNS, gaming, real-time traffic |

---

## Common Ports

| Port | Service |
| 22/TCP | SSH |
| 53/TCP, UDP | DNS |
| 80/TCP | HTTP |
| 443/TCP | HTTPS |
| 443/UDP | HTTP/3 (QUIC) |
| 25/TCP | SMTP |

Ports identify services communicating over TCP or UDP.

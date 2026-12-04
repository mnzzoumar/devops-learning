Domain Name System (DNS)

## What Is DNS?

DNS translates domain names into information such as IP addresses.

Example: `example.com` → IP address

It allows users to access services without memorising numerical addresses.

---

## DNS Resolution

Simplified process:

1. Client queries a recursive resolver.
2. Resolver checks its cache.
3. Root server directs it towards the TLD.
4. TLD server identifies authoritative name servers.
5. Authoritative server supplies DNS records.
6. Resolver returns the answer to the client.

Cached answers can skip several steps.

---

## DNS Components

| Component | Purpose |
| Recursive Resolver | Performs DNS lookups for clients |
| Root Server | Directs queries towards TLD servers |
| TLD Server | Identifies authoritative name servers |
| Authoritative Server | Provides DNS records for a zone |
| Zone File | Stores DNS records |
| Registrar | Manages domain registration |
| DNS Host | Manages authoritative DNS records |

---

## DNS Record Types

| Record | Purpose |
| A | Domain → IPv4 |
| AAAA | Domain → IPv6 |
| CNAME | Domain alias |
| MX | Mail servers |
| TXT | Verification and metadata |
| NS | Authoritative name servers |

---

## Useful Commands

```bash
nslookup example.com       # Basic DNS lookup
dig example.com            # Detailed DNS query
dig +short example.com     # Concise answer
dig +short NS example.com  # Name servers
```

### Local DNS Overrides

Linux uses `/etc/hosts` for local hostname mappings.

Example:

```text
127.0.0.1 example.com
```

Applications using system hostname resolution may consult this file before DNS, depending on configuration.

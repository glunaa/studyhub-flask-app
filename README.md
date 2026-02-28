# 📡 StudyHub — Network+ & AWS CCP Study App

A Flask-based study platform for:
- **CompTIA Network+** (N10-009)
- **AWS Cloud Practitioner** (CLF-C02)

## Features

| Section | Description |
|---|---|
| Network+ Study Guide | OSI model, TCP/IP, routing, VLANs, wireless, security, ports |
| Network+ Practice Tests | 30 randomized questions per session with explanations |
| VLSM Practice | Interactive subnet calculator with address-space visualization |
| CLI Simulator | Cisco IOS-style terminal (router/switch commands) |
| AWS CCP Study Guide | All exam domains: compute, storage, security, billing, etc. |
| AWS Practice Tests | 30 randomized CLF-C02 questions |
| VPC Builder | Drag-and-drop AWS architecture diagram tool |

---

## Quick Start

### 1. Install Python (if not installed)
- Download from https://python.org (Python 3.10+)

### 2. Set up the project

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the app

```bash
python app.py
```

### 4. Open your browser

Navigate to: **http://localhost:5000**

---

## Project Structure

```
studyapp/
├── app.py              # Flask app + question banks
├── requirements.txt    # Dependencies
└── templates/
    ├── base.html       # Nav + shared styles
    ├── index.html      # Home page
    ├── netplus.html    # Network+ study guide
    ├── test.html       # Shared test engine (Net+ and AWS)
    ├── vlsm.html       # VLSM practice tool
    ├── cli.html        # Cisco CLI simulator
    ├── aws.html        # AWS CCP study guide
    └── vpc_builder.html# VPC drag-and-drop builder
```

---

## CLI Simulator Commands

The CLI simulator supports:
- Mode navigation: `enable`, `configure terminal`, `interface`, `router ospf`, `vlan`
- Interface config: `ip address`, `no shutdown`, `description`, `encapsulation dot1Q`
- Show commands: `show ip route`, `show ip interface brief`, `show interfaces`, `show vlan`, `show running-config`, `show version`
- Routing: `ip route`, `router ospf`, `network`, `router-id`, `passive-interface`
- VLANs: `vlan <id>`, `name`, `switchport mode`, `switchport access vlan`
- Security: `access-list`, `ip access-group`, `enable secret`
- Utility: `ping`, `traceroute`, `copy running-config startup-config`, `write`
- Type `help` or `?` for context-sensitive help

## VLSM Tool

1. Enter a parent network (e.g., `192.168.10.0`, prefix `/24`)
2. Add subnet requirements by number of hosts needed
3. Click **Calculate** — subnets are allocated largest to smallest
4. Visual bar chart shows address space allocation
5. Try **Load: Small Office** or **Load: Large Network** for examples

## VPC Builder

1. Click **+ VPC Region**, **+ Public Subnet**, **+ Private Subnet** to add containers
2. Drag services from the left palette onto the canvas
3. Click **Connect Mode**, then click two services to draw an arrow between them
4. Click any service to see exam tips in the right panel
5. Click **Load Example** to see a complete 3-tier architecture

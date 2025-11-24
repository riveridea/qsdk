# QSDK vs Standard OpenWRT - Comprehensive Summary

This QSDK repository (version 12.5) is a **heavily customized OpenWRT** tailored for Qualcomm's IPQ networking SoC platforms.

---

## Key Customization Areas

### 1. NSS (Network Subsystem System) - The Biggest Addition

Extensive hardware offload framework unique to Qualcomm:
- **ECM** (Enhanced Connection Manager) - Fast path connection tracking
- **PPE** (Packet Processing Engine) - Hardware QoS/traffic shaping
- **SFE** (Shortcut Forwarding Engine) - Packet forwarding acceleration
- **Crypto acceleration** - Hardware crypto offload
- **2,165 lines** of iproute2 patches just for NSS qdisc support

### 2. QCA Directory Structure (The Heart of QSDK)

Completely new `/qca` directory with:
- **configs/** - 40+ pre-configured build profiles for different IPQ platforms
- **feeds/** - 19 Qualcomm-specific package feeds (60+ total feed sources)
- **src/** - 47 source directories with proprietary Qualcomm code

### 3. IPQ Platform Support (8 SoC Families)

- ipq40xx (Dakko) - ARM Cortex-A7
- ipq806x (Storm) - Krait
- ipq807x (Hawkeye) - Cortex-A53
- ipq50xx (Maple) - New in QSDK
- ipq53xx (Miami) - New in QSDK
- ipq54xx (Marina) - New in QSDK
- ipq60xx (Cypress) - New in QSDK
- ipq95xx (Alder) - Cortex-A73, latest platform

Each with both 32-bit and 64-bit variant support.

### 4. OpenWRT Patches Applied (104 Total)

Major patched subsystems:

**Network stack (55 patches):**
- iproute2: NSS/PPE qdisc support
- netifd: WiFi security (SAE-EXT), 802.1x fixes, bridge hairpin
- iw: MLO, EHT, 320MHz bandwidth, WiFi 7 features
- wireless-tools: Extended ciphers (GCMP-256, CCMP-256, BIP-GMAC)

**Other areas:**
- Kernel modules: cryptodev, nat46, GPIO handling
- System: base-files, fstools, procd, busybox
- Libraries: libnl, openssl customizations

### 5. WiFi Enhancements

Both proprietary and open-source options:
- **qca-wifi/** - Proprietary Qualcomm WiFi driver
- **wlan-open/** - Mac80211 open-source support
- **ath11k** firmware and board data files
- **Advanced features:** MLO (Multi-Link Operation), EHT, WiFi 7, 320MHz channels
- **Mesh:** EasyMesh, HyFi (Hybrid-Fiber)
- **Testing:** Sigma DUT for WiFi Alliance certification

### 6. Switch SDK Integration

Complete switch control framework:
- **qca-ssdk** - Switch driver and shell
- **qca-psdk** - Platform SDK
- Support for QCA8K and other Qualcomm switches

### 7. LTE/5G Cellular Support

Full cellular modem data path:
- **data-kernel**, **datarmnet** - Kernel data path
- **rmnet-nss** - NSS-accelerated cellular data
- QMI interface support

### 8. Bootloader Diversity

Multiple bootloader options vs. standard U-Boot:
- U-Boot variants (ipq40xx, ipq806x, legacy)
- LK (Little Kernel) for Android Foundation
- ROM bootloader
- Custom boot scripts for IPQ platforms

### 9. Enterprise Features

- **DPDK support** - High-performance packet processing
- **OpenVSwitch** integration
- **Industrial protocols:** MODBUS, OPC-UA (obuspa)
- **Container support:** LXC patches
- **Optical/PON:** OMCI/ONU for fiber deployments

### 10. Feeds Configuration Replacement

**Standard OpenWRT (4 feeds):**
```
packages, luci, routing, telephony (all from openwrt.org)
```

**QSDK (62 feeds):**
- Replaces nearly ALL standard feeds with local Qualcomm versions
- 60+ proprietary/internal feeds from `/qca` directory
- Only LuCI remains as git feed (from codelinaro.org mirror)

---

## Scale of Modifications

| Category | Count |
|----------|-------|
| Qualcomm-specific feeds | 19 major feeds |
| Total feed sources | 60+ |
| Source code directories | 47 in qca/src/ |
| OpenWRT patches | 104 patches |
| IPQ platforms supported | 8 SoC families |
| Build profiles | 40+ configurations |
| Bootloader variants | 6+ options |

---

## Detailed Component Analysis

### QCA Directory Structure

#### qca/configs/qsdk/ - Build Configuration Profiles

Contains pre-configured build profiles for different IPQ platforms and use cases:
- **Target platforms:** ipq807x, ipq60xx, ipq50xx, ipq95xx, ipq53xx, ipq54xx
- **Profile types:** Memory-constrained (256MB, 512MB, 16MB), enterprise, open, premium, bigendian
- **Debug options:** Debug, Debug+Kasan
- **Setup script:** `setup-environment` - interactive configuration tool

#### qca/feeds/ - Qualcomm Package Feeds (19 feeds)

**Networking & NSS (Network Subsystem):**
- `nss/` - NSS firmware packages
- `nss-host/` - NSS host drivers (34 packages):
  - qca-nss-drv, qca-nss-ecm, qca-nss-clients, qca-nss-crypto
  - qca-nss-ppe (Packet Processing Engine) components
  - qca-nss-macsec, qca-nss-gmac, qca-nss-dp (dataplane)
  - qca-ovsmgr, qca-rfs, qca-edma
- `nss-dpdk/` - NSS DPDK support
- `ssdk/` - Switch SDK (qca-ssdk, qca-ssdk-shell, qca-psdk, qca8k)
- `networking/` - Network protocols (openswan, rstp, accel_pptpd, lacpd)

**WiFi & Wireless:**
- `wlan-open/` - Open-source MAC80211 support
- `wlan-hostapd/` - Hostapd packages
- `wlan_utils/` - WiFi utilities
- `sigma-dut-open/` - WiFi Alliance Sigma DUT testing tool

**Bootloaders:**
- `bootloader/` - Multiple bootloader variants

**Mesh & Multi-AP:**
- `owrt-ezmesh-oss/` - EasyMesh implementation

**Platform Utilities:**
- `platform_utils/` - 29 packages including alexa, alsa, breakpad, gpsclient, qdl

**LTE/Cellular:**
- `lte-data-oss/` - LTE data support

**Optical/PON:**
- `optic-apps-oss/` - Optical applications
- `optic-drivers-oss/` - Optical drivers

**Other Feeds:**
- `packages/`, `routing/`, `qca-rsrcmgr/`, `weave/`

#### qca/src/ - Qualcomm Source Code (47 directories)

**Kernel Sources:**
- `linux-5.4/` - Custom Linux 5.4 kernel tree
- `ath11k-bdf/` - Atheros 11k board data files

**NSS Components:**
- qca-nss-drv, qca-nss-ecm, qca-nss-clients
- qca-nss-crypto, qca-nss-macsec
- qca-nss-ppe, qca-nss-dp
- qca-nss-sfe (Shortcut Forwarding Engine)

**Switch/Ethernet:**
- qca-ssdk, qca-ssdk-shell, qca-edma, qca-psdk

**WiFi:**
- qca-wifi (with cmn_dev, component_dev, telemetry_agent)
- qca-cnss (Connectivity subsystem)

**LTE/Cellular:**
- data-kernel, data-oss, datarmnet

**Mesh/HyFi:**
- qca-hyfi-bridge, qca-hyfi-qdisc
- qca-mcs (Multicast snooping)
- emesh-sp (EasyMesh service platform)

**Bootloaders:**
- u-boot-2016, lk-af, qca-romboot

**Other Components:**
- qca-ramparser, qca-lacpd, qca-net-standby
- qca-ieee19051-dissector, owrt-qti-ipq

---

## OpenWRT Patches Detail

### Network Stack Patches (55 patches)

**iproute2 (3 patches, 3,572 lines):**
- `600-add-ppe-qdisc.patch` (1,149 lines) - PPE QoS disciplines
- `601-add-nss-qdisc.patch` (2,165 lines) - NSS QoS disciplines
- `602-add-nss-qdisc.patch` (258 lines) - Additional NSS qdisc

**netifd (24 patches):**
- WiFi security enhancements: AKM24/AKM25 support (SAE-EXT-KEY)
- WEP/WPA configuration fixes
- 802.1x authentication fixes
- Bridge hairpin support
- VLAN MTU handling
- IPv4 address validation
- Device presence handling for WiFi interfaces

**iw (10 patches):**
- Multi-Link Operation (MLO) support
- EHT (Extremely High Throughput) operation information
- 320 MHz bandwidth support
- MLD (Multi-Link Device) interface creation
- EAPOL data frame dumping

**wireless-tools (9 patches):**
- Extended cipher support (GCMP, GCMP-256, CCMP-256, BIP-GMAC, BIP-CMAC)
- Extended key management display
- 32-octet SSID fixes
- TX power display improvements

---

## IPQ-Specific Scripts

### /ipq-scripts/setup_qsdk.sh
- System setup and dependency installation script
- Installs required packages: ocaml, autoconf, gcc, device-tree-compiler, coccinelle, lzop
- Handles Ubuntu 18.04, 20.04, 22.04 specific requirements
- Manages coccinelle 1.1.1 installation from source
- Downgrades make to 4.1 for Ubuntu 20.04/22.04 compatibility

### /ipq-scripts/gen-relreport.pl
- Perl script for generating release reports
- Uses Excel::Writer::XLSX to create release documentation
- Parses QSDK package metadata
- Creates release comparison reports

---

## Target Platforms

### Main OpenWRT Targets:
- `/target/linux/ipq40xx/` - IPQ4019 (ARM Cortex-A7)
- `/target/linux/ipq806x/` - IPQ8064/8065 (Krait)
- `/target/linux/ipq807x/` - IPQ8074 (Cortex-A53, kernel 5.15)

### Extended IPQ Targets in feeds:
- ipq50xx (Maple) - with ipq50xx_32 subtarget
- ipq53xx (Miami) - with ipq53xx_32 subtarget
- ipq54xx (Marina) - with ipq54xx_32 subtarget
- ipq60xx (Cypress) - with ipq60xx_32 subtarget
- ipq95xx (Alder, Cortex-A73) - with ipq95xx_32 subtarget

**IPQ-Specific Features:**
- Custom board detection scripts
- Board-specific firmware selection logic
- Device tree definitions for various reference designs
- Custom drivers (ipqess Ethernet, qca8k DSA switches)

---

## Bottom Line

**QSDK is NOT a fork of OpenWRT** - it's a **complete platform overlay** that:

1. Keeps OpenWRT build system and core structure
2. Adds massive Qualcomm-specific hardware acceleration (NSS/PPE/SFE)
3. Replaces standard packages with Qualcomm versions
4. Adds 8 IPQ SoC platform targets
5. Integrates proprietary WiFi, switch, and cellular components
6. Provides enterprise/industrial features not in standard OpenWRT

This makes QSDK suitable for **high-performance networking products** (routers, access points, gateways) using Qualcomm IPQ processors, but with significantly different architecture from vanilla OpenWRT.

---

**Document Generated:** 2025-11-24
**QSDK Version:** AU_LINUX_QSDK_NHSS.QSDK.12.5_TARGET_ALL.12.5.2783.2994

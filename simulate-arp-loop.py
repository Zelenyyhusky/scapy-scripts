#! /usr/bin/env python
# arping2tex : arpings a network and outputs a LaTeX table as a result

import sys
if len(sys.argv) != 2:
    print("Usage: python3 simulate-arp-loop.py <interface>")
    sys.exit(1)

from scapy.all import sendp, Ether, ARP, conf, sendpfast

conf.verb = 0
print("Starting storm")

arp = (Ether(dst="ff:ff:ff:ff:ff:ff") / ARP())

sendpfast(arp, loop=1, iface=sys.argv[1])

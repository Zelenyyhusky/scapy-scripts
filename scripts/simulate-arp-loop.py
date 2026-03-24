#! /usr/bin/env python
# arping2tex : arpings a network and outputs a LaTeX table as a result

import sys
if len(sys.argv) != 2:
    print("Usage: python3 simulate-arp-loop.py <interface>")
    sys.exit(1)

from scapy.all import sendp, Ether, ARP, conf, sendpfast
import utils.utils as utils

conf.verb = 0

####
#EDIT ME!!!
####

srcMac = utils.genRandMac()

print("Starting storm")

arp = (Ether(src=srcMac, dst="ff:ff:ff:ff:ff:ff") / ARP())

sendpfast(arp, loop=1, iface=sys.argv[1])

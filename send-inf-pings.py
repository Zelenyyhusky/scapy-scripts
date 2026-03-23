#! /usr/bin/env python
# arping2tex : arpings a network and outputs a LaTeX table as a result

import sys, time
if len(sys.argv) <= 2:
    print("Usage: send-inf-pings <DST> <interval (seconds)> <interface>")
    sys.exit(1)

from scapy.all import send,IP,ICMP, sendpfast

interface = sys.argv[3]

ping=IP(dst=sys.argv[1])/ICMP()

interval = float(sys.argv[2])


if ping:
    while True:
        if interface:
            send(ping, iface=interface)
        else:
            send(ping)

        print(f'Ping sent! src: {ping.src}, dst: {ping.dst}')
        time.sleep(interval)

#! /usr/bin/env python

import sys
from scapy.all import sr1,IP,ICMP, send

p=IP(dst=sys.argv[1])/ICMP()
if p:
    for i in range(11):
        send(p)
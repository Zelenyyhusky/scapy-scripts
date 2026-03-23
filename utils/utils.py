import random

def genRandMac(**kwargs):

    oui = kwargs.get('oui', None)

    if oui == None:
        oui = "e8:0a:b9" # default to Cisco oui

    hex_length = 16**2 - 1

    rand_mac = oui + ":" +":".join("%x" % random.randint(0, hex_length) for i in range(3))
    return rand_mac


def genRandv6Addr(**kwargs):
    
    prefix = kwargs.get('prefix', "fe80:")
    prefix_len = kwargs.get('prefix_len', 16) # Only deals in blocks of 16 for now, may provide more flexability later

    hex_length = 16**4 - 1
    subnet_to_gen = int(8-prefix_len/16)

    rand_v6_addr = prefix + ":".join("%x" % random.randint(0, hex_length) for i in range(subnet_to_gen))
    return rand_v6_addr

    
    

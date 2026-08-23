from scapy.all import sniff
from scapy.layers.inet import IP

packet_count = 0

def get_protocol_name(protocol):
    if protocol == 6:
        return "TCP"
    elif protocol == 17:
        return "UDP"
    elif protocol == 1:
        return "ICMP"
    else:
        return f"Other ({protocol})"

def packet_callback(packet):
    global packet_count

    if packet.haslayer(IP):
        packet_count += 1
        protocol = packet[IP].proto

        print("=" * 50)
        print(f"Packet Number : {packet_count}")
        print(f"Source IP     : {packet[IP].src}")
        print(f"Destination IP: {packet[IP].dst}")
        print(f"Protocol      : {get_protocol_name(protocol)}")

print("Network Sniffer Started...")
print("Capturing 10 packets...\n")

sniff(prn=packet_callback, count=10)
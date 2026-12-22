from scapy.all import sniff

n = sniff(count=10)

n.show()


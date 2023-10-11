import ipaddress

def compress_ipv6(ipv6_address):
    return str(ipaddress.IPv6Address(ipv6_address).compressed)

def expand_ipv6(ipv6_address):
    return str(ipaddress.IPv6Address(ipv6_address).exploded)

while True:
    ipv6_address = input("Enter an IPv6 address (or 'q' to quit): ")
    if ipv6_address.lower() == 'q':
        break
    print("Compressed IPv6 address:", compress_ipv6(ipv6_address))
    print("Expanded IPv6 address:", expand_ipv6(ipv6_address))


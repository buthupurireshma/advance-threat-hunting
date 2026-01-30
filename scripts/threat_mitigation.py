import os

def block_ip(ip_address):
    """
    Blocks a given IP address using iptables.
    """
    os.system(f"iptables -A INPUT -s {ip_address} -j DROP")
    print(f"Blocked IP: {ip_address}")

# Example usage
malicious_ip = "192.168.1.100"
block_ip(malicious_ip)

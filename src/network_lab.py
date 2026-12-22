import ipaddress, re
def subnet_info(cidr):
 n=ipaddress.ip_network(cidr,strict=False)
 return {"network":str(n.network_address),"broadcast":str(n.broadcast_address),"hosts":max(n.num_addresses-2,0),"prefix":n.prefixlen}
def parse_interfaces(text):
 return re.findall(r"interface\s+(\S+).*?ip address\s+(\d+\.\d+\.\d+\.\d+)",text,re.S)
if __name__=="__main__": print(subnet_info("10.0.0.0/24"))

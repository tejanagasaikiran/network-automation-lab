import sys,unittest;sys.path.insert(0,"src")
from network_lab import subnet_info,parse_interfaces
class T(unittest.TestCase):
 def test_subnet(self):self.assertEqual(subnet_info("10.0.0.0/24")["hosts"],254)
 def test_parse(self):self.assertEqual(parse_interfaces("interface Gi0/1\n ip address 10.0.0.1 255.255.255.0")[0][0],"Gi0/1")

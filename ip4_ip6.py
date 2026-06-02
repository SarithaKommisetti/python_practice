ip4=input("Enter input address:")
parts=ip4.split(".")
ip6="0000:0000:0000:0000:0000:FFFF"
ip6+=format(int(parts[0]),'02x')+format(int(parts[1]),'02x')
ip6+=format(int(parts[2]),'02x')+format(int(parts[3]),'02x')
print(ip6)
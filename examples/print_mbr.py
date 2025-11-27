from libaff4 import AFF4

img = AFF4.open("images\\Base-Linear-AllHashes.aff4")
mbr = img.read(512)
for i in range(0, 512, 16):
    print(f"0x{i:08x}:", mbr[i:i+16].hex(" "))
img.close()

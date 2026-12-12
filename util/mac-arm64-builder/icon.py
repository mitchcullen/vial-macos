from pathlib import Path
from struct import pack
def chunk(tag,data):
    return tag.encode()+pack(">I",len(data)+8)+data
icons=Path('src/main/icons')
Path('build').mkdir(exist_ok=True)
Path('build/icon.icns').write_bytes(chunk('icns',b''.join(chunk(tag,(icons/('base' if n<128 else 'mac')/f'{n}.png').read_bytes()) for tag,n in zip('icp4 icp5 icp6 ic07 ic08 ic09 ic10'.split(),[16,32,64,128,256,512,1024]))))

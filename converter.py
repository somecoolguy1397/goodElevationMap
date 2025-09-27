from PIL import Image
import numpy
import struct
name = input("ENTER IMAGE NAME: ")
data = []
with open(name+".hgt", "rb") as dfile:
    for i in range(3601*3601):
        p = struct.unpack(">h", dfile.read(2))
        if p[0]//256%2:
            data.append([p[0]%256,max(0,p[0]//32),0])
        else:
            data.append([255-p[0]%256,max(0,p[0]//32),0])
    data = numpy.asarray(data,dtype=numpy.uint8).reshape((3601, 3601, 3))
print(list(data[0][0:100]))
img = Image.fromarray(data,mode = "RGB")
img.save(name+"_PNG.png")
img.save(name+"_JPG.jpg")

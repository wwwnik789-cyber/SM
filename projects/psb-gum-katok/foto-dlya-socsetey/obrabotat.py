from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
from zipfile import ZipFile, ZIP_DEFLATED
src=Path('/tmp/arena-coding-uploads');out=Path(__file__).resolve().parent
shots=[('IMG_8675.jpg','01-fotozona-na-katke.jpg',1.04),('IMG_8657.jpg','02-snezhniy-kom-i-elka.jpg',1.05),('IMG_8650.jpg','03-snezhniy-kom-sboku.jpg',1.04),('IMG_8653.jpg','04-ugaday-sport.jpg',1.04),('IMG_8648.jpg','05-snezhniy-kom-na-ploshchadke.jpg',1.04)]
for original,name,brightness in shots:
 image=ImageOps.exif_transpose(Image.open(src/original)).convert('RGB')
 image=ImageEnhance.Brightness(image).enhance(brightness)
 image=ImageEnhance.Contrast(image).enhance(1.015)
 image=ImageEnhance.Color(image).enhance(1.015)
 image.thumbnail((2400,2400),Image.Resampling.LANCZOS)
 image=image.filter(ImageFilter.UnsharpMask(radius=1,percent=55,threshold=4))
 image.save(out/name,'JPEG',quality=92,subsampling=0,optimize=True,icc_profile=image.info.get('icc_profile'))
 print(name, image.size)
with ZipFile(out/'psb-gum-5-foto.zip','w',ZIP_DEFLATED) as z:
 for _,name,_ in shots:z.write(out/name,name)

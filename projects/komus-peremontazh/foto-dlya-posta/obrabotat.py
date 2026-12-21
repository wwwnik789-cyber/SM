from pathlib import Path
from PIL import Image,ImageOps,ImageEnhance,ImageFilter
from zipfile import ZipFile,ZIP_DEFLATED
src=Path('/tmp/arena-coding-uploads'); out=Path(__file__).resolve().parent
# Мягкая световая коррекция для каждого кадра; никакой генерации, дорисовки или ретуши содержимого.
params={'IMG_8808.jpg':(1.025,1.015,1.01),'IMG_8829.jpg':(1.09,1.025,1.03),'IMG_8832.jpg':(1.13,1.025,1.03),'IMG_8836.jpg':(1.025,1.015,1.01),'IMG_8841.jpg':(1.035,1.015,1.01)}
files=[]
for name,(exposure,contrast,color) in params.items():
 im=ImageOps.exif_transpose(Image.open(src/name)).convert('RGB')
 im=ImageEnhance.Brightness(im).enhance(exposure);im=ImageEnhance.Contrast(im).enhance(contrast);im=ImageEnhance.Color(im).enhance(color)
 im.thumbnail((2400,2400),Image.Resampling.LANCZOS)
 im=im.filter(ImageFilter.UnsharpMask(radius=1,percent=65,threshold=4))
 target=out/(Path(name).stem.lower()+'-obrabotano.jpg');im.save(target,'JPEG',quality=92,subsampling=0,optimize=True,icc_profile=im.info.get('icc_profile'))
 print(target.name,im.size,target.stat().st_size);files.append(target)
with ZipFile(out/'komus-foto-dlya-posta.zip','w',ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.name)

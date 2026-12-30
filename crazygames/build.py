# Genera la versión para CrazyGames a partir de ../index.html
import re,os,zipfile
d=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(d,'..','index.html')).read()
s=s.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
s=re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>','<link rel="stylesheet" href="fonts.css">\n<script>window.SHARE_URL=\'\'</script>\n<script src="https://sdk.crazygames.com/crazygames-sdk-v3.js"></script>',s)
s=re.sub(r'<!-- Para anuncios reales.*?-->\n','',s,flags=re.S)
s=re.sub(r"\nif\(location.search.includes\('debug'\)\)window.__g=[^\n]*",'',s)
a="return /^es/i.test(l)?'es':'en'"
assert s.count(a)==1
s=s.replace(a,"return 'en'")
assert 'crazygames-sdk-v3.js' in s and '__g=' not in s and 'fonts.googleapis' not in s
open(os.path.join(d,'index.html'),'w').write(s)
z=os.path.join(d,'last-tower-standing-crazygames.zip')
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
    f.write(os.path.join(d,'index.html'),'index.html');f.write(os.path.join(d,'fonts.css'),'fonts.css')
    for fn in sorted(os.listdir(os.path.join(d,'fonts'))):f.write(os.path.join(d,'fonts',fn),'fonts/'+fn)
import shutil
u=os.path.join(d,'subir');shutil.rmtree(u,ignore_errors=True);os.makedirs(os.path.join(u,'fonts'))
shutil.copy(os.path.join(d,'index.html'),u);shutil.copy(os.path.join(d,'fonts.css'),u)
for fn in os.listdir(os.path.join(d,'fonts')):shutil.copy(os.path.join(d,'fonts',fn),os.path.join(u,'fonts'))
print('zip',os.path.getsize(z),'bytes')

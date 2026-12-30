# Genera www/ (la versión para la app de iPhone y Android) a partir del juego
import re,os,shutil
d=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(d,'..','index.html')
cg=os.path.join(d,'..','crazygames')
s=open(src).read()
s=s.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n','')
# IDs de AdMob. testing:true muestra anuncios de prueba; pon testing:false solo para la versión que se envía a la App Store
ADS="<script>window.SHARE_URL=''</script><script>window.APP_ADS={testing:true,ios:{reward:'ca-app-pub-1295168735819677/1165462024',inter:'ca-app-pub-1295168735819677/2694166119'},android:{reward:'ca-app-pub-1295168735819677/7511736344',inter:'ca-app-pub-1295168735819677/4562139373'}}</script>"
s=re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>','<link rel="stylesheet" href="fonts.css">\n'+ADS,s)
s=re.sub(r'<!-- Para anuncios reales.*?-->\n','',s,flags=re.S)
s=re.sub(r"\nif\(location.search.includes\('debug'\)\)window.__g=[^\n]*",'',s)
assert 'APP_ADS' in s and '__g=' not in s and 'fonts.googleapis' not in s
w=os.path.join(d,'www');shutil.rmtree(w,ignore_errors=True);os.makedirs(os.path.join(w,'fonts'))
open(os.path.join(w,'index.html'),'w').write(s)
shutil.copy(os.path.join(cg,'fonts.css'),w)
for fn in os.listdir(os.path.join(cg,'fonts')):shutil.copy(os.path.join(cg,'fonts',fn),os.path.join(w,'fonts'))
print('www listo')

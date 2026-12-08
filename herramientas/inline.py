import re,base64,sys,os,mimetypes
src,dst,title=sys.argv[1],sys.argv[2],sys.argv[3]
base=os.path.dirname(src);h=open(src).read()
def data(p):
    fp=os.path.join(base,p)
    if not os.path.exists(fp): return None
    m=mimetypes.guess_type(fp)[0] or 'application/octet-stream'
    return 'data:%s;base64,%s'%(m,base64.b64encode(open(fp,'rb').read()).decode())
h=re.sub(r'src="((?!data:|https?:)[^"]+\.(?:png|jpe?g|webp|svg))"',lambda m:'src="%s"'%(data(m.group(1)) or m.group(1)),h)
h=re.sub(r'url\(["\']?((?!data:|https?:)[^"\')]+\.(?:png|jpe?g|webp))["\']?\)',lambda m:'url("%s")'%(data(m.group(1)) or m.group(1)),h)
if '<title>' not in h: h=h.replace('<head>','<head>\n<title>%s</title>'%title,1)
open(dst,'w').write(h)
print(dst,len(h),'left rel imgs:',re.findall(r'(?:src="|url\()(?!data:|https?:)[^"\')]*\.(?:png|jpe?g)',h)[:3])

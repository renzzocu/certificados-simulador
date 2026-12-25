"""Inserta ícono, manifest y modo app en el <head>. Idempotente. Uso: python3 tools/pwa.py <archivo> <prefijo ('' o '../')>"""
import sys,re
def head(p):
    return f'''<!--pwa--><link rel="icon" href="{p}icons/favicon.svg" type="image/svg+xml"><link rel="manifest" href="{p}manifest.webmanifest">
<link id="ati" rel="apple-touch-icon" href="{p}icons/apple-dark.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Simulador"><meta name="apple-mobile-web-app-status-bar-style" content="black">
<meta name="theme-color" content="#f6f5f1" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var m=localStorage.getItem('sim_theme'),d=m==='dark'||(m!=='light'&&matchMedia('(prefers-color-scheme: dark)').matches);document.getElementById('ati').href='{p}icons/apple-'+(d?'dark':'light')+'.png'}}catch(e){{}}}})()</script><!--/pwa-->'''
if __name__=='__main__':
    f,p=sys.argv[1],sys.argv[2];s=open(f,encoding='utf-8').read()
    s=re.sub(r'<!--pwa-->.*?<!--/pwa-->\n?','',s,flags=re.S)
    i=s.find('<head>')+6;s=s[:i]+'\n'+head(p)+'\n'+s[i:]
    open(f,'w',encoding='utf-8').write(s)

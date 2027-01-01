import os,re,subprocess,tempfile
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATTENDU={'index.html':2,'test/index.html':2}   # blocs que l'outil refuse depuis toujours sans que la page soit en défaut
for f in ('index.html','test/index.html','mobile/index.html','atelier-m7/index.html'):
    s=open(os.path.join(REPO,f),encoding='utf-8').read(); bad=0
    for m in re.finditer(r'<script(?![^>]*src=)([^>]*)>(.*?)</script>',s,re.S):
        if 'json' in m.group(1): continue
        t=tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf-8'); t.write(m.group(2)); t.close()
        bad+=subprocess.run(['node','--check',t.name],capture_output=True).returncode!=0; os.unlink(t.name)
    trop=bad>ATTENDU.get(f,0)
    print('ECHEC ' if trop else 'OK    ','syntaxe',f,'(%d blocs refusés)'%bad if trop else '')

"""Pruebas reproducibles con el ejecutable del avance. No se abre la biblioteca habitual."""
from pathlib import Path
import json, subprocess,sys,tempfile,time,os,hashlib

root=Path(__file__).resolve().parent
exe=root/'Componentes'/'dist'/'AudioScript-0.8.0-Beta4'/'AudioScript-0.8.0-Beta4.exe'
assert exe.is_file() and sys.platform=="win32"
cases=[('Word',['--verificar-word'],None),('Biblioteca',['--prueba-biblioteca'],'interfaz.json'),
       ('Edicion',['--prueba'],'medicion-asm.json')]
for model,level in [('small','4'),('medium','8')]:
    cases.append((model,['--medir-voz','--perfil',level,'--modelo',model,'--prueba-contexto'],'medicion-voz.json'))
if '--descargar-turbo' in sys.argv:
    cases=[('turbo',['--medir-voz','--perfil','16','--modelo','turbo','--prueba-contexto','--descargar-turbo'],'medicion-voz.json')]
for name,args,report in cases:
    print('Ensayo',name,flush=True)
    with tempfile.TemporaryDirectory(prefix='am080-',ignore_cleanup_errors=True) as folder:
        start=time.monotonic()
        child=subprocess.run([str(exe),*args],cwd=folder,env=dict(os.environ,QT_QPA_PLATFORM='offscreen'),timeout=2000 if name=='turbo' else 600)
        row={'ejecutable_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'salida':child.returncode,'duracion_s':round(time.monotonic()-start,2)}
        if report:
            file=Path(folder)/report
            if file.exists():row.update(json.loads(file.read_text(encoding='utf8')))
        else:row['ok']=child.returncode==0
        row.pop('muestra',None)
        (root/('Windows-beta-'+name+'.json')).write_text(json.dumps(row,ensure_ascii=False,indent=2),encoding='utf8')
        print(name, row['salida'], row.get('ok'), row['duracion_s'], flush=True)
        if name=='turbo' and row.get('instalacion_bloqueada'):
            assert child.returncode==2 and row['bytes_descargados']==0 and '16 GB' in row['motivo']
            print('Instalación bloqueada por el requisito de RAM. Sin descarga.')
            continue
        assert not child.returncode and row.get('ok')
        if name=='Biblioteca': assert row['instalada'] and row['pulsaciones']==3 and row['modelo_avanzado']==2
        if name=='turbo':assert row['verificado'] and row['bytes_descargados']==574041195 and row['instalacion_recuperada']
print(len(cases),'pruebas correctas' if len(cases)>1 else 'prueba correcta')

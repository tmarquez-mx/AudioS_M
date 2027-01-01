"""Ensayo aislado de intervalo, fichas y anotaciones con la muestra incluida en Beta 3."""
from pathlib import Path
import os,sys,tempfile,re,json,traceback,wave,shutil,time,hashlib,platform
from unittest.mock import patch
here=Path(__file__).resolve().parent
stage=here/'Componentes'
if not stage.exists():stage=here.parents[3]/'AudioScript-Multiplataforma-0.8.0-beta3'
print(platform.system(),platform.machine(),flush=True)
sys.path.insert(0,str(stage))
os.environ["QT_QPA_PLATFORM"]="offscreen"
from PySide6.QtCore import QStandardPaths
from PySide6.QtTest import QTest
from mesa import application,Mesa
from revision_am import clave
from modalidades_am import tras_incorporar,guardar_auto
from tramos_am import cubiertos
from motor_diariza import instalar,verificar,disponible
QStandardPaths.setTestModeEnabled(True)
app=application()
app.setQuitOnLastWindowClosed(False)
with tempfile.TemporaryDirectory(prefix='AM-leer-',ignore_cleanup_errors=True) as tmp,patch.object(QStandardPaths,'writableLocation',return_value=tmp):
    home=Path(tmp)
    w=Mesa(home)
    from participantes import Participants
    from panel_exportar import profiles
    from salidas import produce,locate
    from privacidad import private_word
    from docx import Document
    from io import BytesIO
    from anexos_am import analizar
    from voces_am import documento_con_voces
    w.audio.setMuted(True)
    w.show()
    d=w.blank("Ensayo")
    d.update(text="[00:00] ent: Alguien dijo ent: en el cuerpo.\n[00:08] P2: Saber.\n[00:11] ENT: Texto final.",media="@demo")
    src=d["text"]
    q="Texto final."
    d['notes']=[dict(kind=1,quote=q,offset=src.index(q),body="Seguridad",stamp=11000,participante="ent"),
                dict(kind=0,quote="ENT: Texto final.",offset=src.index("ENT:"),body="Segundo",stamp=11000)]
    rev=dict(duracion=26560,activa=True,turnos=[dict(a=a,z=z,voz=k,aviso="") for a,z,k in [(0,8000,'P1'),(8000,11000,'P2'),(11000,26560,'P1')]],nombres={'P1':'Luz','P2':'Inés'},vinculos={'P1':'ent'},cambios={})
    d['diarizaciones']={clave(stage/'voces.wav'):rev}
    w.load(d,True);w.change();assert w.save()
    p=Participants(w)
    p.reload('ent')
    p.fields["Seudónimo"].setText('Luz')
    p.age.setText('31')
    assert p.save(),p.status.text()
    for nombre in ["ENT","ENTREVISTADORA PRINCIPAL","María del Río","Ent","ENT"]:
        p.editar_etiqueta()
        p.tag.setText(nombre)
        assert p.save(),p.status.text()
        p=Participants(w)
        p.reload(nombre.casefold())
        assert p.tag.text()==nombre and p.age.text()=='31',p.tag.text()
        assert w.editor.toPlainText().count(nombre+":")==2 and 'dijo ent:' in w.editor.toPlainText()
        assert all(locate(w.doc,n)==n['offset'] for n in w.doc['notes'])
        assert w.doc["notes"][0]['participante']==nombre.casefold()
        assert w.doc["notes"][1]['quote']==nombre+': Texto final.'
        assert w.doc["diarizaciones"][clave(w.path())]['vinculos']['P1']==nombre.casefold()
        assert nombre in [item["Etiqueta"] for item in profiles(w)]
    p.new();p.tag.setText("eNt");assert not p.save()
    p.tag.setText("DOCENTE TITULAR");assert p.save()
    p=Participants(w);p.reload("docente titular");assert p.tag.text()=="DOCENTE TITULAR"
    assert w.margen.labels[0]=="Luz",w.margen.labels
    prev=w.editor.toPlainText()
    w.margen.mostrar.click()
    assert w.margen.isHidden() and w.save()
    w.load(json.loads(w.db.execute("SELECT datos FROM documentos WHERE id=?",(w.doc['id'],)).fetchone()[0]))
    assert not w.margen.mostrar.isChecked()
    w.margen.mostrar.click()
    assert w.save() and w.editor.toPlainText()==prev
    assert w.margen.labels[0]=='Luz'
    print("ETIQUETAS, REFERENCIAS, VISTA Y REAPERTURA OK")
    d=dict(w.doc,include_card=True,include_book=True,seconds=60,audio_ms=26560,
        automatic_lines=False,anexos=['memos','matriz','proyecto','lexico','voces','citas','libro'],
        memo_proyecto="Entrevista con Marina",excluded=["alguien"],inline_memos=False,inline_codes=False)
    safe=private_word(d,[('Marina','Persona 1')])
    xml=Document(BytesIO(produce('context',[safe])))._element.xml
    assert 'Marina' not in xml and 'Persona 1' in xml and 'Memo general' in xml
    text="[00:00] Cuando vuelves\n[00:08] En la tarde\n[00:11] Gracias"
    voiced=documento_con_voces(dict(d,text=text,notes=[dict(kind=1,body='Hora',quote='En la tarde',offset=text.index('En la tarde'),stamp=8000)]),rev)
    turnos,palabras,freq,mat=analizar(voiced)
    assert turnos=={'Luz':2,'Inés':1} and mat["Hora"]['Inés']==1 and 'luz' not in freq,(turnos,mat)
    print("ANONIMIZACIÓN Y MATRIZ CON VOCES OK")
    w.close()
    QTest.qWait(80)


with tempfile.TemporaryDirectory(prefix="AM-alcance-",ignore_cleanup_errors=True) as tmp,patch.object(QStandardPaths,'writableLocation',return_value=tmp):
    home=Path(tmp)
    w=Mesa(home)
    w.audio.setMuted(True)
    w.show()
    mock=home/'muestra.wav'
    with wave.open(str(stage/'voces.wav'),'rb') as inp,wave.open(str(mock),'wb') as out:
        out.setparams(inp.getparams())
        seg=inp.getframerate()
        dur=60*seg*inp.getsampwidth()*inp.getnchannels()
        out.writeframes(inp.readframes(15*seg).ljust(dur,b'\0')*6)
    w.load(dict(w.blank("Seis segmentos"),seconds=60,text="",media=str(mock)),True)
    modelos=w.model_dir/'Diarizacion'
    if disponible(here/'Modelos'):shutil.copytree(here/'Modelos',modelos,dirs_exist_ok=True)
    else:instalar(modelos,lambda *args:None)
    verificar(modelos)
    for _ in range(150):
        QTest.qWait(100)
        if w.audio_duration():break
    assert w.audio_duration()==360000 and w.partsize.currentData()==60,(w.audio_duration(),w.partsize.currentData())
    assert guardar_auto(w,True)
    key=clave(mock)
    def fin(p):
        limite=time.monotonic()+300
        assert p.proceso,p.mensaje.text()
        while p.proceso and time.monotonic()<limite:QTest.qWait(125)
        assert "lista" in p.mensaje.text(),p.mensaje.text()
        return w.doc['diarizaciones'][key]
    zona=[[0,120000],[240000,360000]]
    w.doc["candidate"]=dict(ranges=zona,text="[00:01] Uno.\n[01:01] Dos.\n[04:01] Cinco.\n[05:01] Seis.",flags=[],styles=[])
    w.change()
    assert w.save() and w.diarizacion is None
    w.voice.use.setEnabled(True)
    w.voice.use.click()
    p=w.diarizacion
    assert p and p.zona==zona and w.doc.get('accepted')==zona
    a=fin(p)
    assert cubiertos(a)==zona and all(t['z']<=120000 or t['a']>=240000 for t in a['turnos'])
    print("Automática 1,2,5,6 OK. Intervalo 3 y 4 excluido",flush=True)
    a["cambios"]["0"]="-"
    a["nombres"]={"P1":"Luz","P2":"Inés"}
    w.change()
    assert w.save()
    tras_incorporar(w)
    assert not p.proceso
    w.abrir_voces()
    p.tabs.setCurrentIndex(0)
    p.modo.setCurrentIndex(1)
    p.tramos.setText("2, 5")
    with patch.object(p,"confirmar",return_value=False) as confirmar:
        assert not p.preparar_analisis("analizar") and confirmar.called and not p.proceso
    with patch.object(p,"confirmar",return_value=True):
        p.analizar.click()
    assert p.zona==[[60000,120000],[240000,300000]],p.zona
    b=fin(p)
    assert cubiertos(b)==zona and b["cambios"]["0"]=="-" and b["nombres"]==a["nombres"]
    assert all(t['z']<=120000 or t['a']>=240000 for t in b['turnos'])
    print("Selectiva 2 y 5 OK. Conserva corrección del 1 y seudónimos",flush=True)
    p.modo.setCurrentIndex(2)
    with patch.object(p,"confirmar",return_value=True):
        p.analizar.click()
    c=fin(p)
    assert c["analizados"]==[[0,360000]] and not c["cambios"]
    assert any(120000<t["a"]<240000 for t in c["turnos"])
    print("Completa 1 a 6 OK",flush=True)
    p.reject()
    w.close()
    QTest.qWait(100)

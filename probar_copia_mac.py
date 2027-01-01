"""Crea capturas de la interfaz de AM con una biblioteca de desecho y datos ficticios."""
from pathlib import Path
import os,sys,tempfile,re,json,traceback
from unittest.mock import patch
here=Path(__file__).resolve().parent
import zipfile,hashlib,platform
src=here/"Componentes"
z=here/'Componentes-0.8.0-Beta3.zip'
assert hashlib.sha256(z.read_bytes()).hexdigest()=='0fc367cfd07c1dbc31403a704a7e4e6757e1d9706537021743387148ebd8bbef'
with zipfile.ZipFile(z) as f:f.extractall(src)
print(platform.machine(),platform.system(),flush=True)
out=here/"capturas"
out.mkdir(exist_ok=True)
sys.path.insert(0,str(src))
os.environ["QT_QPA_PLATFORM"]="offscreen"
from PySide6.QtCore import QStandardPaths,QTimer,Qt
from PySide6.QtTest import QTest
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import QApplication,QListWidget,QCheckBox,QDialog,QComboBox,QMessageBox
from mesa import application,Mesa
from explorar import Explorer
from privacidad import Privacy
from revision_am import clave
from salidas import FORMATS
from presentacion import export_html,material
import panel_exportar
QStandardPaths.setTestModeEnabled(True)
app=application()
app.setQuitOnLastWindowClosed(False)

def take(win,filename,w=None,h=None):
    if w: win.resize(w,h)
    win.show()
    QTest.qWait(160)
    pix=win.grab()
    assert pix.save(str(out/(filename+'.png')))
    print(filename, pix.width(),pix.height(),flush=True)

def modal(call,filename,init=lambda dialog:None):
    errors=[]
    def capture():
        dlg=QApplication.activeModalWidget()
        try:
            assert isinstance(dlg,QDialog)
            init(dlg)
            take(dlg,filename)
        except Exception:errors.append(traceback.format_exc())
        finally:
            if dlg:dlg.reject()
    QTimer.singleShot(100,capture)
    call()
    assert not errors,errors

text=(src/'volver-a-casa.txt').read_text(encoding='utf8').strip()
rows=[(int(m)*60+int(s),k,x) for m,s,k,x in re.findall(r'^\[(\d\d):(\d\d)\] (\w+): (.+)$',text,re.M)]
assert len(rows)==12 and {f[1] for f in rows}=={'Inés','Luz'}
with tempfile.TemporaryDirectory(prefix='AM-leer-',ignore_cleanup_errors=True) as tmp,patch.object(QStandardPaths,'writableLocation',return_value=tmp):
    home=Path(tmp)
    w=Mesa(home)
    w.audio.setMuted(True)
    w.resize(1210,780)
    w.show()
    QTest.qWait(100)
    d2=w.blank('Entrevista individual')
    import wave
    mock=home/'Entrevista ficticia.wav'
    with wave.open(str(mock),'wb') as wav:
        wav.setparams((1,2,16000,0,'NONE','NONE'))
        wav.writeframes(bytes(84000*32))
    d2.update(media=str(mock),text='\n\n'.join(f'[{t//60:02}:{t%60:02}] {v}' for t,k,v in rows))
    w.load(d2,True)
    with w.db:
        for key,name,role in [('l','Luz','Entrevistadora'),('i','Inés','Estudiante')]:
            w.db.execute("INSERT OR REPLACE INTO participantes_am(material,etiqueta,datos) VALUES(?,?,?)",
                    (d2['id'],key,json.dumps({'Seudónimo':name,'Rol':role})))
    turns=[dict(a=t*1000,z=rows[j+1][0]*1000 if j<11 else 84000,voz='P1' if k=='Luz' else 'P2',aviso='') for j,(t,k,v) in enumerate(rows)]
    review=dict(turnos=turns,activa=True,duracion=84000,nombres={'P1':'P1','P2':'P2'},cambios={})
    w.doc['diarizaciones']={clave(w.path()):review}
    w.change()
    assert w.save()
    w.abrir_voces()
    QTest.qWait(180)
    dia=w.diarizacion
    original=w.editor.toPlainText()
    guardado=json.dumps(w.doc["diarizaciones"],sort_keys=True)
    w.editor.clear()
    w.doc["candidate"]={}
    dia.tabs.setCurrentIndex(2)
    def aviso(estado,paso):
        QTest.qWait(110)
        label=dia.aviso_copia
        assert label.isVisible() and label.font().bold()
        assert paso in label.text() and 'No es necesario volver a diarizar' in label.text()
        assert not dia.salida.toPlainText() and not dia.contenido and not dia.rangos
        assert not dia.exportar_docx.isEnabled() and not dia.exportar.isEnabled()
        assert dia.salida.accessibleDescription()==label.text()
        v=dia.salida.viewport().rect()
        assert (label.geometry().center()-v.center()).manhattanLength()<=2
        assert label.heightForWidth(label.width())<=label.height()
        assert not dia.proceso
        take(dia,'Aviso-'+estado)
    dia.resize(910,840)
    aviso("antes","Transcribe un segmento")
    w.doc["candidate"]={"text":"[00:00] Texto pendiente."}
    dia.resize(740,555)
    dia.cambiar_pagina(2)
    aviso("pendiente","Revisa el borrador")
    assert guardado==json.dumps(w.doc["diarizaciones"],sort_keys=True)
    dia.datos=dict(dia.datos,analizados=[[0,4000]])
    dia.cambiar_pagina(2)
    aviso("parcial","los tramos ya analizados")
    w.doc["candidate"]={}
    w.editor.setPlainText(original)
    w.change()
    assert w.save()
    dia.actualizar()
    assert not dia.aviso_copia.isVisible() and not dia.salida.accessibleDescription()
    assert guardado==json.dumps(w.doc["diarizaciones"],sort_keys=True)
    print("Aviso centrado en negritas, borrador pendiente y alcance parcial OK.")
    dia.tabs.setCurrentIndex(1)
    for key,c in zip(['l','i'],dia.selectores.values()):
        c.setCurrentIndex(c.findData(key))
    dia.aplicar.click()
    from PySide6.QtWidgets import QFileDialog
    from docx import Document
    from copy import deepcopy
    import hashlib
    cuenta=hashlib.sha256(mock.read_bytes()).hexdigest()
    original=w.editor.toPlainText()
    fid=d2["id"]
    def leer():
        dia.tabs.setCurrentIndex(2)
        QTest.qWait(140)
        return dia.salida.toPlainText()
    def formato():
        bl=dia.salida.document().begin()
        en_negrita=[]
        while bl.isValid():
            it=bl.begin()
            while not it.atEnd():
                frag=it.fragment()
                if frag.charFormat().fontWeight()>=700:en_negrita.append(frag.text())
                it+=1
            bl=bl.next()
        return en_negrita
    esperado='\n\n'.join(f'[{t//60:02}:{t%60:02}] {k} · {v}' for t,k,v in rows)+'\n\n'
    assert leer()==esperado
    assert formato()==[k for t,k,x in rows],formato()
    assert dia.salida.isReadOnly() and dia.exportar_docx.isEnabled() and dia.exportar.isEnabled()
    take(dia,'Copia-con-voces-Beta3',910,840)
    for suf,button in [('.docx',dia.exportar_docx),('.txt',dia.exportar)]:
        f=home/('copia'+suf)
        with patch.object(QFileDialog,'getSaveFileName',return_value=(str(f),'')):
            button.click()
        if suf=='.txt':assert f.read_text(encoding="utf8")==esperado
        else:
            doc=Document(f)
            assert '\n\n'.join(p.text for p in doc.paragraphs[1:]).strip()==esperado.strip()
            assert [r.text for p in doc.paragraphs for r in p.runs if r.bold]==formato()
    print("12 alias en negrita, cuerpo normal. TXT y DOCX exactos.")
    dia.reject()
    w.load(json.loads(w.db.execute("SELECT datos FROM documentos WHERE id=?",(fid,)).fetchone()[0]))
    w.abrir_voces()
    assert leer()==esperado and formato()==[k for t,k,x in rows]
    dia.tabs.setCurrentIndex(1)
    assert dia.editar(lambda r:r["cambios"].update({"1":"-","3":"?"}))
    contenido=leer()
    assert '[00:05]' not in contenido and '[00:16] Por revisar ·' in contenido
    assert len(formato())==11 and formato()[2]=="Por revisar"
    assert dia.nota.text().endswith('1')
    take(dia,'Copia-revisar-Beta3',740,555)
    assert dia.salida.verticalScrollBar().maximum()>0
    dia.salida.verticalScrollBar().setValue(dia.salida.verticalScrollBar().maximum())
    take(dia,'Copia-fin-Beta3')
    dia.reject()
    assert w.editor.toPlainText()==original==w.doc['text']
    assert cuenta==hashlib.sha256(mock.read_bytes()).hexdigest()
    print("Reapertura OK. Excluido y por revisar OK. Texto y audio idénticos.")
    w.close()
    QTest.qWait(100)

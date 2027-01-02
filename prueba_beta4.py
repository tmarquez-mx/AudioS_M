"""Prueba reproducible de fichas y DOCX. Usa únicamente una biblioteca temporal."""
from pathlib import Path
import sys, os, json, io, traceback, tempfile, zipfile
from unittest.mock import patch
here=Path(__file__).resolve().parent
src_dir = here/"Componentes" if (here/"Componentes").exists() else here.parents[3]/"AudioScript-Multiplataforma-0.8.0-beta4"
sys.path.insert(0,str(src_dir))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from PySide6.QtCore import QStandardPaths, QTimer
from PySide6.QtGui import QTextCursor
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication,QFileDialog,QCheckBox,QMessageBox,QListWidget,QComboBox,QPushButton
from mesa import Mesa, application
from revision_am import clave, copia_formateada
from voces_am import para_word, documento_con_voces, resolver, fichas
from salidas import produce, partial_word, FORMATS
from privacidad import private_word
from docx import Document
import panel_exportar
QStandardPaths.setTestModeEnabled(True)
app=application()
app.setQuitOnLastWindowClosed(False)
pruebas=[]
def ok(v, nombre):
    assert v, nombre
    pruebas.append(nombre)
def word_ok(data, nombre, alias, prohibidos=()):
    doc=Document(io.BytesIO(data))
    runs=[r for p in doc.paragraphs for r in p.runs]
    texto="".join(r.text for r in runs)
    negritas="".join(r.text for r in runs if r.bold)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        xml=b" ".join(z.read(n) for n in z.namelist() if n.endswith("xml")).decode("utf8")
    ok(all(a in negritas and a in texto for a in alias),nombre+" · negritas")
    ok(not any(s in xml for s in ("RealPrivado","SoloRolPrivado",*prohibidos)),nombre+" · contenido")
    return texto,runs

def participante(db,mid,k,alias,rol):
    with db:
        db.execute("INSERT OR REPLACE INTO participantes_am(material,etiqueta,datos) VALUES(?,?,?)",
           (mid,k,json.dumps({"Seudónimo":alias,"Rol":rol,"Nombre real":"RealPrivado"})))

def exportar(w, mode, marcado, etiquetas=False):
    ruta=Path(tmp)/(mode+("-etiquetas" if etiquetas else "")+("-voces" if marcado else "-original")+".docx")
    errores=[]
    def dialogo():
        dlg=QApplication.activeModalWidget()
        try:
            lista=next(b for b in dlg.findChildren(QListWidget) if b.accessibleName()=="Formato de exportación")
            lista.setCurrentRow(next(i for i,f in enumerate(FORMATS) if f[0]==mode))
            alcance=dlg.findChild(QComboBox,"alcanceWord")
            alcance.setCurrentIndex(alcance.findData("all"))
            check=dlg.findChild(QCheckBox,"incluirDiarizacion")
            ok(check.isVisible() and check.isEnabled() and not check.isChecked(),"Opción voluntaria "+mode)
            if marcado:
                check.click()
                combo=dlg.findChild(QComboBox,"formatoVocesWord")
                ok(combo.isEnabled() and combo.currentText()=="Seudónimos", "Seudónimos por defecto")
                if etiquetas:combo.setCurrentIndex(1)
            if mode=="context" and marcado:
                QApplication.processEvents()
                dlg.grab().save(str(here/"exportar-voces.png"))
            next(b for b in dlg.findChildren(QPushButton) if b.text()=="Guardar como…").click()
        except Exception:
            errores.append(traceback.format_exc())
            dlg.reject()
    def cuidado(*args):
        errores.append(str(args[-1]))
        QApplication.activeModalWidget().reject()
    with patch.object(QFileDialog,"getSaveFileName",return_value=(str(ruta),"")),patch.object(QMessageBox,"warning",side_effect=cuidado):
        QTimer.singleShot(60,dialogo)
        aceptado=panel_exportar.choose(w)
    assert not errores,errores
    assert aceptado and ruta.is_file()
    return ruta.read_bytes()

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    w=Mesa(Path(tmp))
    w.show()
    w.demo()
    w.save()
    QTest.qWait(250)
    mid=w.doc["id"]
    src="[00:00] ¿Dónde aprendiste a bordar?\n[00:05] En el taller de mi abuela.\n[00:10] ¿Qué recuerdas de ese lugar?\n[00:15] La mesa grande, junto a la ventana."
    w.editor.setPlainText(src)
    w.doc["notes"]=[]
    w.change()
    assert w.save()
    participante(w.db,mid,"guía","Inés","Entrevistadora")
    participante(w.db,mid,"p1","Luna","Participante")
    participante(w.db,mid,"sinalias","", "SoloRolPrivado")
    w.doc["rotulos"]={"guía":"Guía","p1":"P1","sinalias":"SinAlias"}
    turnos=[dict(a=i*5000,z=(i+1)*5000,voz=("P1","P2")[i%2],aviso="") for i in range(4)]
    registro=dict(turnos=turnos,activa=True,duracion=20000,nombres={"P1":"P1","P2":"P2"},cambios={})
    w.doc["diarizaciones"]={clave(w.path()):registro}
    w.change()
    assert w.save()
    w.abrir_voces()
    p=w.diarizacion
    QTest.qWait(100)
    c1,c2=p.selectores.values()
    ok(c1.count()==4 and c1.findData("sinalias")>0 and c1.currentData() is None and c2.currentData() is None,"Sin asignación por orden ni por nombre real")
    ok("Entrevistadora" in c1.itemText(c1.findData("guía")),"Rol en el selector")
    c1.setCurrentIndex(c1.findData("guía"))
    c2.setCurrentIndex(c2.findData("guía"))
    p.aplicar.click()
    ok("distintos" in p.mensaje.text() and "vinculos" not in registro,"Rechazo de alias repetido")
    c2.setCurrentIndex(c2.findData("p1"))
    p.tabs.setCurrentIndex(2)
    ok(not p.exportar.isEnabled(),"Se requiere confirmación")
    p.tabs.setCurrentIndex(1)
    p.aplicar.click()
    ok(registro["vinculos"]=={"P1":"guía","P2":"p1"},"Vínculo confirmado")
    ok(p.asignaciones["P1"].text()=="Asignar Guía" and p.asignaciones["P2"].text()=="Asignar P1","Botones dinámicos con colisión P1")
    ok(w.margen.labels[0]=="Guía" and w.margen.labels[1]=="P1","Margen con etiquetas")
    ok("Guía" in p.lista.item(0).text() and "P1" in p.lista.item(1).text(),"Lista con etiquetas")
    p.lista.setCurrentRow(0)
    p.asignaciones["P2"].click()
    ok(registro["cambios"]["0"]=="P2" and w.margen.labels[0]=="P1","La etiqueta P1 identifica la segunda voz")
    p.revertir()
    ok(not registro["cambios"],"Deshacer asignación")
    p.tabs.setCurrentIndex(2)
    p.formato_voz.setCurrentIndex(1)
    ok("Guía ·" in p.contenido and "P1 ·" in p.contenido and "Luna" not in p.contenido,"Copia con etiquetas")
    for ext,btn in (("txt",p.exportar),("docx",p.exportar_docx)):
        ruta=Path(tmp)/("voces-etiquetas."+ext)
        with patch.object(QFileDialog,"getSaveFileName",return_value=(str(ruta),"")):btn.click()
        if ext=="docx":word_ok(ruta.read_bytes(),"Copia con etiquetas",["Guía","P1"],["Luna","Inés"])
        else:ok(ruta.read_text(encoding="utf8")==p.contenido,"TXT de etiquetas")
    p.formato_voz.setCurrentIndex(0)
    p.tabs.setCurrentIndex(1)
    guardado=json.loads(w.db.execute("SELECT datos FROM documentos WHERE id=?",(mid,)).fetchone()[0])
    ok(guardado["diarizaciones"][clave(w.path())]["vinculos"]==registro["vinculos"],"Persistencia en biblioteca temporal")
    QTest.qWait(120)
    p.grab().save(str(here/"fichas.png"))
    p.tabs.setCurrentIndex(2)
    QTest.qWait(120)
    p.grab().save(str(here/"copia-dev7.png"))
    for nombre in ("Inés","Luna"):
        cur=p.salida.document().find(nombre)
        ok(not cur.isNull() and cur.charFormat().fontWeight()>=700, "Vista "+nombre)
    ok(p.salida.document().find("taller").charFormat().fontWeight()<700,"Cuerpo en redonda")
    ruta=Path(tmp)/"voces.docx"
    with patch.object(QFileDialog,"getSaveFileName",return_value=(str(ruta),"")):
        p.exportar_docx.click()
        copia=ruta.read_bytes()
        word_ok(copia,"Copia Word",["Inés","Luna"])
        (here/"copia-voces.docx").write_bytes(copia)
        ruta.write_bytes(b"conservar")
        p.exportar_docx.click()
        ok(ruta.read_bytes()==b"conservar","No sobrescribir la copia")
    p.reject()
    for mode in ("context","clean"):
        word_ok(exportar(w,mode,True,True),mode+" con etiquetas",["Guía","P1"],["Inés","Luna"])
        word_ok(exportar(w,mode,True),mode+" mediante interfaz",["Inés","Luna"])
        word_ok(exportar(w,mode,False),mode+" sin diarización",[],["Inés","Luna"])
    ok(w.editor.toPlainText()==w.doc["text"]==src,"Mesa y documento intactos")
    a=src.index("taller")
    nota=dict(kind=1,title="",body="Recuerdos",quote="taller",offset=a,stamp=5000)
    col=src.splitlines()[1].index("taller")
    d=dict(w.doc,notes=[nota],styles=[[1,col,col+6,2,""]],definitions={"Recuerdos":"Memoria"},seconds=60,
           automatic_lines=True,include_card=False,include_book=True,audio_ms=20000)
    datos,alerta=para_word(w)
    derivado=documento_con_voces(d,datos)
    ok(not alerta and derivado["text"][derivado["notes"][0]["offset"]:][:6]=="taller","Cita reubicada")
    for auto in (True,False):
        raw=produce("context",[dict(derivado,automatic_lines=auto)])
        texto,runs=word_ok(raw,"Contextual "+str(auto),["Inés","Luna"])
        ok("Código: Recuerdos" in texto and any(r.italic and "taller" in r.text for r in runs),"Código y cursiva conservados")
    parcial=partial_word(derivado,[[5000,10000]])
    word_ok(produce("clean",[parcial]),"Segmento",["Luna"],["Inés","ventana"])
    privado=private_word(derivado,[("Inés","Sol"),("Luna","Mar")])
    word_ok(produce("context",[privado]),"Anonimización",["Sol","Mar"],["Inés","Luna"])
    ambiguo=dict(datos,turnos=[dict(t) for t in turnos])
    ambiguo["turnos"][1]["a"]=4900
    ok("Por revisar" in documento_con_voces(d,ambiguo)["text"],"Cruce ambiguo")
    omitido=documento_con_voces(d,dict(datos,cambios={"1":"-"}))
    ok("taller" not in omitido["text"] and not omitido["notes"],"Exclusión y cita asociada")
    participante(w.db,mid,"p1","Paz","Participante")
    ok(para_word(w)[0]["nombres"]["P2"]=="Paz","Actualización de seudónimo")
    w.abrir_voces()
    ok(p.p2.text()=="Paz" and p.selectores["P1"].currentData()=="guía","Reabrir fichas")
    p.activar.click()
    ok(para_word(w)[0] is None,"Desactivar solo en esta grabación")
    p.activar.click()
    p.reject()
    participante(w.db,mid,"p1","","")
    ok(bool(para_word(w)[1]),"Aviso si se elimina el seudónimo")
    ok(resolver(dict(datos,nombres={"P1":"Eva","P2":"Nina"},vinculos={}),{})[0]["nombres"]["P2"]=="Nina","Compatibilidad manual dev6")
    w.abrir_voces()
    p.selectores["P1"].setCurrentIndex(p.selectores["P1"].findData("sinalias"))
    p.aplicar.click()
    p.tabs.setCurrentIndex(2)
    ok(not p.exportar.isEnabled() and "seudónimo" in p.aviso_copia.text(),"No divulgar etiquetas sin elegirlas")
    p.formato_voz.setCurrentIndex(1)
    ok("SinAlias ·" in p.contenido and "P1 ·" in p.contenido, "Fichas sin seudónimos")
    p.reject()
    word_ok(exportar(w,"clean",True,True),"Word sin alias",["SinAlias","P1"])
    from participantes import Participants
    pp=Participants(w)
    pp.reload("sinalias")
    pp.editar_etiqueta()
    pp.tag.setText("Aux A")
    ok(pp.save(),"Renombrar ficha sin seudónimo")
    pp.reject()
    w.abrir_voces()
    ok(p.asignaciones["P1"].text()=="Asignar Aux A" and w.margen.labels[0]=="Aux A","Actualización de botones y Mesa")
    ok(w.editor.toPlainText()==src and p.formato_voz.currentIndex()==0,"Conservar el original y restablecer privacidad")
    p.reject()
    pp=Participants(w)
    pp.reload("aux a")
    pp.editar_etiqueta()
    pp.tag.setText("ENTREVISTADORA PRINCIPAL del Norte")
    ok(pp.save(),"Etiqueta larga")
    pp.reject()
    w.abrir_voces()
    ok(p.asignaciones["P1"].accessibleName()=="Asignar ENTREVISTADORA PRINCIPAL del Norte" and
       p.asignaciones["P1"].text().endswith("Norte"),"Mostrar la parte final de etiquetas largas")
    p.reject()
    w.close()
    QTest.qWait(150)
print(len(pruebas),"comprobaciones correctas")
(here/"prueba-beta4.json").write_text(json.dumps(pruebas,indent=2,ensure_ascii=False),encoding="utf8")

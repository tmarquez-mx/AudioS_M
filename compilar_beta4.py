"""Empaqueta una versión de AudioScript con los dos modelos locales verificados."""
from pathlib import Path
import hashlib, os, platform, shutil, subprocess, sys, zipfile

base = Path.cwd()
stage = base / "Componentes"
src = base / "Componentes-0.8.0-Beta4.zip"
out = base / "productos"
out.mkdir(exist_ok=True)
name = "AudioScript Multiplataforma 0.8.0 Beta 4"
prefix = "AudioScript-Multiplataforma-0.8.0-Beta4"
def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file,"sha256").hexdigest()

def setup():
    assert digest(src) == "66d38c8cc380ae488d758b56794503434fc52e9a33896e40285b8a1e020ae63f"
    with zipfile.ZipFile(src) as z:
        z.extractall(stage)
    assert digest(stage/"Manual-AM-0.8.0.pdf") == "044c3bc00733681c74dbe7e4ff66e62833735ef2844811e4e93ab25843d02b69"
    assert digest(stage/"Manual-AM-0.8.0.pdf") in (stage/"ensayo_biblioteca.py").read_text(encoding="utf8")
    sys.path.insert(0,str(stage))
    from motor import BUNDLED,check_model
    models = stage/"Modelos"
    models.mkdir()
    source = base/"modelos.zip"
    subprocess.run(["curl","-fLsS","--retry","3","-o",str(source),
        "https://github.com/tmarquez-mx/AudioS_M/releases/download/v0.7.7/AudioScript-Multiplataforma-0.7.7-Mac.zip"],check=True)
    with zipfile.ZipFile(source) as z:
        for key,(file,size,_) in BUNDLED.items():
            entry=z.getinfo("AudioScript-Multiplataforma-0.7.7/Modelos/"+file)
            assert entry.file_size==size
            with z.open(entry) as data, (models/file).open("xb") as dest:
                shutil.copyfileobj(data,dest)
            assert check_model(models/file,key)
    os.chdir(stage)
    subprocess.run([sys.executable,"-m","pip","install","--only-binary=:all:",
                    "-r","requirements.txt","pyinstaller==6.19.0"],check=True)

    subprocess.run([sys.executable,str(base/"prueba_beta4.py")], cwd=base, check=True,
                   env=dict(os.environ,QT_QPA_PLATFORM="offscreen",PYTHONUTF8="1"),timeout=150)

def docs(folder):
    shutil.copy2(stage/"LEEME.txt",folder/"LEEME.txt")
    shutil.copy2(stage/"Manual-AM-0.8.0.pdf",folder/"Manual-AM-0.8.0-Beta4.pdf")
    for n in ("Guia-rapida-AM-0.8.0-Beta4.pdf","Ejemplo-Word-contextual-Beta4.docx","volver-a-casa.txt"):
        shutil.copy2(stage/n,folder/n)
    shutil.copytree(stage/"Licencias",folder/"Licencias")

def create_zip(folder,suffix):
    dest=out/(prefix+"-"+suffix+".zip")
    with zipfile.ZipFile(dest,"x",compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
        for f in sorted(folder.rglob("*")):
            n=f.relative_to(folder.parent).as_posix()
            if f.is_symlink():
                link=os.readlink(f)
                assert not os.path.isabs(link) and f.resolve().is_relative_to(folder)
                item=zipfile.ZipInfo(n)
                item.create_system=3
                item.external_attr=0o120777 << 16
                z.writestr(item,link.encode("utf8"))
            elif f.is_file():
                z.write(f,n,compress_type=zipfile.ZIP_STORED if f.suffix==".bin" else zipfile.ZIP_DEFLATED)
            elif f.is_dir():
                z.write(f,n+"/")
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        from motor import BUNDLED
        for model,size,sha in BUNDLED.values():
            rows = [f for f in z.infolist() if f.filename.endswith("/Modelos/"+model) and f.file_size==size]
            assert len(rows)==1, model
            with z.open(rows[0]) as binary:
                assert hashlib.file_digest(binary,"sha256").hexdigest()==sha
        print(dest.name,len(z.namelist()),dest.stat().st_size,digest(dest))
        (out/(dest.name+".sha256")).write_text(digest(dest)+"  "+dest.name+"\n",encoding="ascii")
    assert dest.stat().st_size < 2**31

def mac(arch):
    setup()
    assert platform.machine()==arch
    from instalar_mac import install
    app=install(models=stage/"Modelos",trial=True)
    assert app.name==name+".app"
    subprocess.run(["codesign","--verify","--deep","--strict",str(app)],check=True)
    subprocess.run(["lipo",str(app/"Contents/MacOS"/name),"-verify_arch",arch],check=True)
    suffix="Mac-Apple-Silicon" if arch=="arm64" else "Mac-Intel"
    folder=base/("AudioScript-0.8.0-Beta4-"+suffix)
    folder.mkdir()
    target=folder/app.name
    shutil.copytree(app,target,symlinks=True)
    subprocess.run(["codesign","--verify","--deep","--strict",str(target)],check=True)
    docs(folder)
    create_zip(folder,suffix)

def windows():
    setup()
    app="AudioScript-0.8.0-Beta4"
    subprocess.run([sys.executable,"-m","PyInstaller","AM-Windows.spec"],check=True)
    folder=stage/"dist"/app
    assert (folder/"_internal"/"bin"/"ffmpeg.exe").is_file()
    assert (folder/"_internal"/"sherpa_onnx"/"lib"/"onnxruntime.dll").is_file()
    assert digest(folder/"_internal"/"Manual-AM-0.8.0.pdf")==digest(stage/"Manual-AM-0.8.0.pdf")
    subprocess.run([str(folder/(app+".exe")),"--verificar-word"],env=dict(os.environ,QT_QPA_PLATFORM="offscreen"),check=True,timeout=150)
    shutil.copytree(stage/"Diagnostico",folder/"Diagnostico")
    diag=base/"comprobar_windows.py"
    subprocess.run([sys.executable,str(diag)],cwd=base,check=True,timeout=700)
    docs(folder)
    create_zip(folder,"Windows-x64")

if sys.argv[1]=="windows":
    windows()
elif sys.argv[1] in ("arm64","x86_64"):
    mac(sys.argv[1])
else:
    raise SystemExit("Plataforma desconocida")

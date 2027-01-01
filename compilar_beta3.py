"""Empaqueta una versión de AudioScript con los dos modelos locales verificados."""
from pathlib import Path
import hashlib, os, platform, shutil, subprocess, sys, tarfile, zipfile

base = Path.cwd()
stage = base / "Componentes"
src = base / "Componentes-0.8.0-Beta3.zip"
out = base / "productos"
out.mkdir(exist_ok=True)
name = "AudioScript Multiplataforma 0.8.0 Beta 3"
prefix = "AudioScript-Multiplataforma-0.8.0-Beta3"
def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file,"sha256").hexdigest()

def setup():
    assert digest(src) == "0fc367cfd07c1dbc31403a704a7e4e6757e1d9706537021743387148ebd8bbef"
    with zipfile.ZipFile(src) as z:
        z.extractall(stage)
    assert digest(stage/"Manual-AM-0.8.0.pdf") == "231af4a7a13407d7ec4543f8cdd9d84447c04410cb1c7cedfb90d58d323ae0a4"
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

def docs(folder):
    shutil.copy2(stage/"LEEME.txt",folder/"LEEME.txt")
    shutil.copy2(stage/"Manual-AM-0.8.0.pdf",folder/"Manual-AM-0.8.0-Beta3.pdf")
    for n in ("Guia-rapida-AM-0.8.0-Beta3.pdf","Ejemplo-Word-contextual-Beta3.docx","volver-a-casa.txt"):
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
        print(dest.name,len(z.namelist()),dest.stat().st_size,digest(dest))
    assert dest.stat().st_size < 2**31

def mac(arch):
    setup()
    assert platform.machine()==arch
    from instalar_mac import install
    app=install(models=stage/"Modelos",trial=True)
    assert app.name==name+".app"
    subprocess.run(["codesign","--verify","--deep","--strict",str(app)],check=True)
    with tarfile.open(out/(arch+".tar"),"w",dereference=False) as bundle:
        bundle.add(app,arcname=app.name)
    print("Mac",arch,app.name)

def combine():
    folder=base/"AudioScript-0.8.0-Beta3-Mac"
    folder.mkdir()
    for arch,sub in [("arm64","Apple Silicon"),("x86_64","Intel")]:
        dest=folder/sub
        dest.mkdir()
        with tarfile.open(base/"binarios"/(arch+".tar")) as tar:
            tar.extractall(dest,filter="data")
        app=dest/(name+".app")
        assert os.access(app/"Contents"/"MacOS"/name,os.X_OK)
        assert digest(app/"Contents"/"Resources"/"Manual-AM-0.8.0.pdf")==digest(stage/"Manual-AM-0.8.0.pdf")
    docs(folder)
    create_zip(folder,"Mac")

def windows():
    setup()
    app="AudioScript-0.8.0-Beta3"
    subprocess.run([sys.executable,"-m","PyInstaller","AM-Windows.spec"],check=True)
    folder=stage/"dist"/app
    assert (folder/"_internal"/"bin"/"ffmpeg.exe").is_file()
    assert (folder/"_internal"/"sherpa_onnx"/"lib"/"onnxruntime.dll").is_file()
    assert digest(folder/"_internal"/"Manual-AM-0.8.0.pdf")==digest(stage/"Manual-AM-0.8.0.pdf")
    subprocess.run([str(folder/(app+".exe")),"--verificar-word"],env=dict(os.environ,QT_QPA_PLATFORM="offscreen"),check=True,timeout=150)
    shutil.copytree(stage/"Diagnostico",folder/"Diagnostico")
    docs(folder)
    create_zip(folder,"Windows-x64")

if sys.argv[1]=="combinar":
    assert digest(src)=="0fc367cfd07c1dbc31403a704a7e4e6757e1d9706537021743387148ebd8bbef"
    with zipfile.ZipFile(src) as z:
        z.extractall(stage)
    combine()
elif sys.argv[1]=="windows":
    windows()
else:
    mac(sys.argv[1])

#!/usr/bin/env python3
"""Valida convites e prepara somente os arquivos públicos para publicação."""
import argparse
import html
import json
from datetime import datetime
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

DOMAIN = "digital.kgconvites.com.br"
ROOT_FILES = {"index.html", "404.html", "_redirects", "_headers"}
INTERNAL = {".git", ".github", "scripts", "tests", "README.md", ".gitignore", ".gitattributes"}
LEGACY = {"casamentowesleyemaysa", "melissa1ano", "save-the-date"}
PROTECTED_TREE = "d610dc5fe5bbd6e02d86b90873fabd3f1ecc9df4"
MAX_FILE = 25 * 1024 * 1024
PREVIEW_NAMES = [stem+ext for stem in ("preview","previa","prévia") for ext in (".jpg",".jpeg",".png",".webp")]

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.references = []
        self.meta = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("src", "poster"):
            if a.get(key):
                self.references.append(a[key])
        if tag == "link" and a.get("href") and (a.get("rel") or "").lower() in ("stylesheet", "icon", "apple-touch-icon", "preload", "manifest"):
            self.references.append(a["href"])
        if tag == "meta":
            kind = a.get("property") or a.get("name")
            if kind and a.get("content"):
                self.meta[kind.lower()] = a["content"]
    handle_startendtag = handle_starttag

def local_target(root, page, reference):
    """Return local path; external resources and embedded data aren't fetched."""
    try:
        u = urlsplit(reference.strip())
    except ValueError:
        return None
    if u.scheme and u.scheme not in ("http", "https"):
        return None
    if u.netloc and u.hostname != DOMAIN:
        return None
    if not u.path:
        return None
    path = unquote(u.path)
    target = (root / path.lstrip("/")) if path.startswith("/") else page.parent / path
    target = target.resolve()
    if not target.is_relative_to(root.resolve()):
        raise ValueError("caminho fora da pasta pública")
    if target.is_dir():
        target = target / "index.html"
    if not target.suffix and not target.exists() and target.with_suffix(".html").is_file():
        target = target.with_suffix(".html")
    return target

def verify_wedding(root):
    result = subprocess.check_output(["git", "ls-tree", "HEAD", "--", "casamentowesleyemaysa"], cwd=root, text=True).split()
    if len(result) < 3 or result[2] != PROTECTED_TREE:
        raise ValueError("O convite entregue do casamento foi alterado. Publicação bloqueada.")

def invitations(root):
    result = []
    for p in sorted(root.iterdir()):
        if p.name in ROOT_FILES or p.name in INTERNAL:
            continue
        if p.name=="assets" and p.is_dir():
            continue
        if p.is_symlink() or not p.is_dir() or not re.fullmatch(r"[a-z0-9][a-z0-9-]*",p.name):
            raise ValueError("Arquivo solto ou nome de pasta inválido: "+p.name)
        if not (p/"index.html").is_file():
            if p.name in LEGACY:
                raise ValueError("Falta index.html no convite já publicado: "+p.name)
            print("AVISO: pasta incompleta ignorada:",p.name)
            continue
        result.append(p)
    if not LEGACY.issubset({p.name for p in result}):
        raise ValueError("Uma pasta de convite já publicado desapareceu.")
    return result

def read_config(folder):
    """O JSON contém os dados editáveis; convites legados não são migrados à força."""
    path=folder/"config.json"
    if not path.is_file():
        return None
    try:
        cfg=json.loads(path.read_text(encoding="utf-8"))
        if cfg.get("schemaVersion")!=1:
            raise ValueError("schemaVersion deve ser 1")
        event,links,media,sharing=(cfg[k] for k in ("event","links","media","sharing"))
        if not all(isinstance(v,dict) for v in (event,links,media,sharing)):
            raise ValueError("event, links, media e sharing devem ser objetos")
        for obj,key in ((event,"name"),(event,"title"),(event,"date"),(sharing,"title"),(sharing,"description"),(media,"preview")):
            if not isinstance(obj.get(key),str) or not obj[key].strip():
                raise ValueError("campo obrigatório: "+key)
        if datetime.fromisoformat(event["date"]).tzinfo is None:
            raise ValueError("data deve informar fuso horário")
        for key in ("preview","music"):
            name=media.get(key,"")
            if name:
                if not isinstance(name,str) or urlsplit(name).scheme or urlsplit(name).netloc or name.startswith("/"):
                    raise ValueError("mídia deve ser um caminho relativo: "+key)
                target=local_target(folder.parent,folder/"index.html",name)
                if target is None or not target.is_relative_to(folder.resolve()) or not target.is_file():
                    raise ValueError("mídia ausente ou fora da pasta: "+key)
        return cfg
    except (ValueError,TypeError,KeyError,AttributeError) as err:
        raise ValueError("Configuração inválida em "+folder.name+": "+str(err)) from err

def set_meta(text,key,value):
    patt=re.compile(r"<meta\b[^>]*>",re.I)
    changed=False
    def replace(m):
        nonlocal changed
        tag=m.group()
        pp=Page();pp.feed(tag)
        if key not in pp.meta:
            return tag
        changed=True
        return re.sub(r"\bcontent\s*=\s*([\"']).*?\1",lambda _: 'content="'+html.escape(value,quote=True)+'"',tag,flags=re.I|re.S,count=1)
    text=patt.sub(replace,text)
    if not changed:
        # Compartilhadores não executam JavaScript: as tags são geradas no HTML publicado.
        text,n=re.subn(r"</head\s*>",lambda _: '<meta property="'+key+'" content="'+html.escape(value,quote=True)+'">\n</head>',text,flags=re.I,count=1)
        if not n:raise ValueError("HTML sem fechamento de head")
    return text

def sync_config_sharing(folder):
    if folder.name in LEGACY:
        return
    cfg=read_config(folder)
    if cfg is None:
        return
    index=folder/"index.html"
    text=index.read_text(encoding="utf-8-sig")
    canonical="https://"+DOMAIN+"/"+folder.name+"/"
    from urllib.parse import quote
    preview=canonical+quote(cfg["media"]["preview"],safe="/")
    for key,value in {"og:title":cfg["sharing"]["title"],"og:description":cfg["sharing"]["description"],"og:url":canonical,"og:image":preview,"og:image:secure_url":preview}.items():
        text=set_meta(text,key,value)
    index.write_text(text,encoding="utf-8")

def verify_files(root, folders):
    for name in ("index.html","404.html","_redirects"):
        if not (root/name).is_file():
            raise ValueError("Falta "+name)
    for folder in folders+([root/"assets"] if (root/"assets").is_dir() else []):
        for path in folder.rglob("*"):
            if path.is_symlink():
                raise ValueError("Link simbólico não permitido: "+str(path.relative_to(root)))
            if path.is_file() and path.stat().st_size>MAX_FILE:
                raise ValueError("Arquivo acima de 25 MiB: "+str(path.relative_to(root)))
            if path.is_file() and path.name.lower().endswith(".html.html"):
                raise ValueError("Extensão duplicada: "+str(path.relative_to(root)))
    for folder in folders:
        read_config(folder)
        for path in folder.rglob("*.html"):
            parser=Page()
            text=path.read_text(encoding="utf-8-sig")
            parser.feed(text)
            references=parser.references+([parser.meta["og:image"]] if "og:image" in parser.meta else [])
            for ref in references:
                target=local_target(root,path,ref)
                if target is not None and not target.is_file():
                    msg="Referência local ausente em "+str(path.relative_to(root))
                    if folder.name in LEGACY:
                        print("AVISO legado:",msg)
                    else:
                        raise ValueError(msg+" ("+ref[:150]+")")
            if path.name=="index.html" and not parser.meta.get("og:image"):
                print("AVISO: confira a prévia de WhatsApp de",folder.name)

def optimize(folder):
    """Somente padrão novo; não altera convites existentes nem imagens OG personalizadas."""
    if folder.name in LEGACY:
        return
    index=folder/"index.html"
    source=index.read_text(encoding="utf-8-sig")
    # Normaliza HTML antigo que não declara head/body antes de gerar as tags OG.
    if not re.search(r"<head\\b",source,re.I):
        source,n=re.subn(r"(<html\\b[^>]*>)",r"\\1\\n<head>\\n",source,count=1,flags=re.I)
        if n:
            close=re.search(r"</style\\s*>",source,re.I)
            if close:
                pos=close.end()
                source=source[:pos]+"\\n</head>\\n<body>\\n"+source[pos:]
                if not re.search(r"</body\\s*>",source,re.I):
                    source+="\\n</body>\\n"
                if not re.search(r"</html\\s*>",source,re.I):
                    source+="\\n</html>\\n"
    parser=Page()
    parser.feed(source)
    ref=parser.meta.get("og:image","")
    matches=sorted(p for p in folder.rglob("*") if p.is_file() and not p.is_symlink() and p.name.lower() in PREVIEW_NAMES)
    if ref:
        u=urlsplit(ref)
        ref_name=Path(unquote(u.path)).name.lower()
        placeholder=bool(u.hostname and u.hostname.lower()=="seu-site.netlify.app")
        if u.netloc and u.hostname!=DOMAIN and not placeholder:
            return
        if ref_name not in PREVIEW_NAMES:
            return
        if not placeholder:
            target=local_target(folder.parent,index,ref)
            exact=[p for p in matches if p.resolve()==target]
            if exact:
                matches=exact
            else:
                named=[p for p in matches if p.name.lower()==ref_name]
                if named:
                    matches=named
        else:
            named=[p for p in matches if p.name.lower()==ref_name]
            if named:
                matches=named
    if len(matches)!=1:
        print("AVISO: prévia padrão única não encontrada em",folder.name)
        return
    from PIL import Image, ImageOps
    from io import BytesIO
    p=matches[0]
    dest=p.with_name("preview-otimizada.jpg")
    if dest.exists():
        raise ValueError("Nome reservado para prévia automática: "+str(dest))
    with Image.open(p) as im:
        im=ImageOps.exif_transpose(im).convert("RGBA")
        bg=Image.new("RGB",im.size,"white")
        bg.paste(im,mask=im.getchannel("A"))
        bg.thumbnail((1200,1200))
        for quality in [90,84,78,72,66,60]:
            buf=BytesIO()
            bg.save(buf,format="JPEG",quality=quality,optimize=True,progressive=True)
            if buf.tell()<=550*1024:
                break
        while buf.tell()>550*1024 and min(bg.size)>300:
            bg.thumbnail((max(1,int(bg.width*.85)),max(1,int(bg.height*.85))))
            buf=BytesIO()
            bg.save(buf,format="JPEG",quality=60,optimize=True,progressive=True)
        if buf.tell()>550*1024:
            raise ValueError("Não foi possível otimizar a prévia de "+folder.name)
        dest.write_bytes(buf.getvalue())
    rel=dest.relative_to(folder.parent).as_posix()
    url="https://"+DOMAIN+"/"+rel
    def set_og(text,key,value):
        patt=re.compile(r"<meta\b[^>]*>",re.I)
        changed=False
        def replace(m):
            nonlocal changed
            tag=m.group()
            pp=Page();pp.feed(tag)
            if key not in pp.meta:
                return tag
            changed=True
            return re.sub(r"\bcontent\s*=\s*([\"']).*?\1",lambda _: 'content="'+html.escape(value,quote=True)+'"',tag,flags=re.I|re.S,count=1)
        text=patt.sub(replace,text)
        if not changed:
            text,n=re.subn(r"</head\s*>",lambda _: '<meta property="'+key+'" content="'+html.escape(value,quote=True)+'">\n</head>',text,flags=re.I,count=1)
            if not n:raise ValueError("HTML sem fechamento de head")
        return text
    source=set_og(source,"og:image",url)
    source=set_meta(source,"og:url","https://"+DOMAIN+"/"+folder.name+"/")
    if "og:image:secure_url" in parser.meta:
        source=set_og(source,"og:image:secure_url",url)
    index.write_text(source,encoding="utf-8")
    print("Prévia otimizada:",folder.name)

def prepare(root,out):
    root=root.resolve()
    verify_wedding(root)
    folders=invitations(root)
    verify_files(root,folders)
    if out.exists():
        raise ValueError("Diretório de saída já existe; escolha um novo")
    out.mkdir(parents=True)
    for name in ROOT_FILES:
        if (root/name).is_file():
            shutil.copy2(root/name,out/name)
    for p in folders+([root/"assets"] if (root/"assets").is_dir() else []):
        shutil.copytree(p,out/p.name)
    for p in folders:
        sync_config_sharing(out/p.name)
        optimize(out/p.name)
    for folder in LEGACY:
        for p in (root/folder).rglob("*"):
            if p.is_file() and p.read_bytes()!=(out/p.relative_to(root)).read_bytes():
                raise ValueError("Convite existente alterado no build: "+folder)
    print("Validação concluída:",len(folders),"convites. Arquivos já publicados preservados.")

if __name__=="__main__":
    args=argparse.ArgumentParser()
    args.add_argument("--output",type=Path,required=True)
    a=args.parse_args()
    prepare(Path.cwd(),a.output.resolve())

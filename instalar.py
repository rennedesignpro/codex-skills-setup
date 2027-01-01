from pathlib import Path
import argparse, json, shutil, tempfile, urllib.request, zipfile

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Instala skills sem substituir arquivos existentes.")
parser.add_argument("--destino", type=Path, default=Path.home()/".codex")
parser.add_argument("--externas", action="store_true", help="Baixa os pacotes de externas.json")
parser.add_argument("--instrucoes", action="store_true", help="Adiciona AGENTS.md se ausente")
parser.add_argument("--simular", action="store_true")
args = parser.parse_args()
dest = args.destino.expanduser().resolve()
skills = dest/"skills"
if dest == base or base in dest.parents or skills.is_symlink():
    parser.error("Escolha uma pasta separada, sem link para skills.")
pending = {}
count = 0

def install(source, target):
    global count
    if target.exists() or target.is_symlink():
        print("Preservado", target.name)
        return
    print("Adicionar", target.name)
    if not args.simular:
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            shutil.copytree(source, target)
        else:
            with target.open("xb") as f:
                f.write(source.read_bytes())
    count += 1

for source in sorted((base/"skills").iterdir()):
    if (source/"SKILL.md").is_file():
        install(source, skills/source.name)

if args.externas:
    for name, (repo, ref, path) in json.loads((base/"externas.json").read_text()).items():
        if (skills/name).exists() or (skills/name).is_symlink():
            print("Preservado", name)
            continue
        if args.simular:
            print("Baixar", repo, name)
            continue
        pending.setdefault((repo, ref), []).append((name, path))
    for (repo, ref), items in pending.items():
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            url = f"https://codeload.github.com/{repo}/zip/{ref}"
            with urllib.request.urlopen(url, timeout=120) as response, (root/"src.zip").open("wb") as f:
                shutil.copyfileobj(response, f)
            with zipfile.ZipFile(root/"src.zip") as z:
                for name, path in items:
                    folder = root/name
                    for entry in z.infolist():
                        rel = entry.filename.partition("/")[2]
                        if entry.is_dir() or not rel.startswith(path+"/"):
                            continue
                        file = (folder/rel[len(path)+1:]).resolve()
                        if not file.is_relative_to(folder.resolve()):
                            raise ValueError(entry.filename)
                        file.parent.mkdir(parents=True, exist_ok=True)
                        with z.open(entry) as src, file.open("wb") as dst:
                            shutil.copyfileobj(src, dst)
                    if not (folder/"SKILL.md").is_file():
                        raise FileNotFoundError(path)
                    install(folder, skills/name)
if args.instrucoes:
    install(base/"AGENTS.example.md", dest/"AGENTS.md")
print("Itens novos", count)

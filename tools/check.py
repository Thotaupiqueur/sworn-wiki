"""Contrôle des fiches mods/*.json et signalement des appels sensibles d'un code source.
Aide à la relecture, ne prouve pas qu'un mod est sûr. Ne compile et n'exécute rien."""
import json, pathlib, re, sys
FIELDS = ['id', 'name', 'author', 'version', 'summary', 'source', 'commit', 'save', 'multi']
RISKY = {'réseau': r'HttpClient|WebClient|UnityWebRequest|System\.Net\b|Socket', 'lance un programme': r'Process\.Start|ProcessStartInfo',
         'charge du code': r'Assembly\.Load|DllImport|LoadLibrary', 'fichiers': r'File\.(Write|Delete|Move|Copy)|Directory\.Delete',
         'registre': r'Microsoft\.Win32|Registry\.', 'données opaques': r'FromBase64String|[A-Za-z0-9+/]{200,}'}

def check_entries(folder):
    bad = 0
    for f in sorted(pathlib.Path(folder).glob('*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        errors = [f'champ manquant : {k}' for k in FIELDS if not str(d.get(k, '')).strip()]
        if not str(d.get('source', '')).startswith('https://'): errors.append('source : adresse https attendue')
        if not re.fullmatch(r'[0-9a-f]{40}', str(d.get('commit', ''))): errors.append('commit : 40 caractères hexadécimaux')
        for e in errors: print(f'{f.name} : {e}')
        bad += bool(errors)
    return bad

def scan(folder):
    root = pathlib.Path(folder)
    for f in root.rglob('*'):
        if f.suffix.lower() in ('.dll', '.exe', '.bat', '.ps1', '.sh'): print(f'BINAIRE OU SCRIPT : {f.relative_to(root)}')
        if f.suffix.lower() not in ('.cs', '.csproj', '.props', '.targets'): continue
        for n, line in enumerate(f.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
            for label, rx in RISKY.items():
                if re.search(rx, line): print(f'{label} : {f.relative_to(root)}:{n}')
            if f.suffix != '.cs' and re.search(r'<Exec\b', line): print(f'commande à la compilation : {f.relative_to(root)}:{n}')

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'scan': scan(sys.argv[2])
    else: sys.exit(1 if check_entries(sys.argv[1] if len(sys.argv) > 1 else 'mods') else 0)

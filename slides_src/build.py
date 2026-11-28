import os, sys, importlib
sys.path.insert(0, '.')
mods = [m for m in sys.argv[1:]]
for m in mods:
    M = importlib.import_module(m)
    for f in M.DECKS:
        d = f()
        folder = f'site/Ch{d.num:02d}'
        os.makedirs(folder, exist_ok=True)
        open(f'{folder}/index.html', 'w', encoding='utf-8').write(d.render())
        print(folder, len(d.slides), 'slides')

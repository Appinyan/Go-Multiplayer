# Go Multiplayer

## some init stuff (run on first pull)

do this whatever way is most convenient...

clone:
```sh
git clone git@github.com:Appinyan/Go-Multiplayer.git
cd Go-Multiplayer
```

venv setup:
```sh
python3 -m venv .venv
source .venv/bin/activate
```

runtime and tools:
```sh
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
python3 -m pip install --group dev
```

automate linter before commits:
```sh
pre-commit install
```

ensure game starts:
```sh
python3 main.py
```

double check lint is clean:
```sh
ruff check .
ruff format --check .
```

## checklist for contrib

pre-commit info

activate the venv and install the hook if not already done:
```sh
source .venv/bin/activate
pre-commit install
```

normal git things
```sh
git add <files>
git commit
```

the git hook will run `ruff check --fix` and `ruff format` on the staged files. if it fails, read the output and fix accordingly.
then re-run the git commands until everything is green. if you re-clone this repo you must re-run the setup steps.

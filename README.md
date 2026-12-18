# quantum designing repo

QUISKIT

## setup

```bash
python3 -m venv .venv

macOS / Linux: source .venv/bin/activate

Windows (PowerShell): .venv\Scripts\Activate.ps1

Windows (Command Prompt): .venv\Scripts\activate

Linux : source .venv/bin/activate


python3 -m pip install qiskit
           pip install qiskit-aer "qiskit[visualization]"
```

## git setup

```bash
git init && git add . && git commit -m "Initial commit"

gh repo create --private --source=. --remote=origin --push
```
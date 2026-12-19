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

## Quarto textbook

An introductory, notebook-based textbook for designing quantum circuits with
Qiskit. The lessons progress from basic gates and entanglement to quantum
algorithms, teleportation, and modular circuit design.

### Read the textbook

The book will be available on [GitHub Pages](https://bhanupra7ap.github.io/quantum-circuit-designing/) after deployment is enabled.

### Preview locally

1. Install [Quarto](https://quarto.org/docs/get-started/).
2. From the repository root, render and preview the book:

   ```bash
   quarto preview
   ```

The rendered lesson pages display the outputs saved in the notebooks. Quarto
does not execute notebook code when building the book.

To run or edit the notebooks, install the Python dependencies and Jupyter:

```bash
python -m pip install -r requirements.txt jupyter
```

### Publish with GitHub Pages

The GitHub Actions workflow builds and deploys the book when changes are
pushed to `main`, or when manually started from the Actions tab. In the
repository settings, set **Pages → Build and deployment → Source** to
**GitHub Actions**. The published site is then available at the link above.

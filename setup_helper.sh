#!/bin/bash
set -e

echo "=== Anonymisointi — asennus ==="
echo ""

# Check for Python 3.10+
PYTHON=""
for cmd in python3.12 python3.11 python3.10 python3; do
    if command -v "$cmd" &>/dev/null; then
        version=$("$cmd" -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
        major=$(echo "$version" | cut -d. -f1)
        minor=$(echo "$version" | cut -d. -f2)
        if [ "$major" -ge 3 ] && [ "$minor" -ge 10 ]; then
            PYTHON="$cmd"
            echo "Python $version found: $(command -v "$cmd")"
            break
        fi
    fi
done

if [ -z "$PYTHON" ]; then
    echo "Python 3.10+ not found."
    echo ""
    if command -v brew &>/dev/null; then
        echo "Installing Python 3.12 via Homebrew..."
        brew install python@3.12
        PYTHON="$(brew --prefix)/bin/python3.12"
    else
        echo "Please install Python 3.10+ first:"
        echo "  brew install python@3.12"
        echo "  or download from https://www.python.org/downloads/"
        exit 1
    fi
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo ""
echo "Creating virtual environment..."
"$PYTHON" -m venv .venv
source .venv/bin/activate

echo "Installing dependencies..."
pip install --upgrade pip -q
pip install -e ".[web]" -q

echo "Downloading language models..."
python -m spacy download fi_core_news_sm -q
python -m spacy download en_core_web_sm -q

echo ""
echo "=== Asennus valmis! ==="
echo ""
echo "Käyttö:"
echo "  source .venv/bin/activate"
echo "  anonymize tiedosto.txt              # CLI"
echo "  anonymize tiedosto.txt --dry-run    # Esikatselu"
echo "  anonymize --web                     # Selainpohjainen käyttöliittymä"
echo ""
echo "Tai suoraan ilman aktivointia:"
echo "  .venv/bin/anonymize --web"

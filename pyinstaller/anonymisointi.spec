# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for Anonymisointi macOS standalone app."""

import os
import importlib

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None

# --- Locate spaCy models in the active environment ---
def _find_spacy_model(name):
    """Return (source_dir, dest_name) for a spaCy model package."""
    mod = importlib.import_module(name)
    model_dir = os.path.dirname(mod.__file__)
    return (model_dir, name)

spacy_models = [
    _find_spacy_model("fi_core_news_sm"),
    _find_spacy_model("en_core_web_sm"),
]

# --- Locate built React frontend ---
project_root = os.path.abspath(os.path.join(os.path.dirname(SPECPATH), ".."))
# When run from pyinstaller/ dir, SPECPATH/../web/dist is the React build
web_dist = os.path.join(project_root, "web", "dist")
# Fallback: if run from project root
if not os.path.isdir(web_dist):
    web_dist = os.path.join(SPECPATH, "..", "web", "dist")

# --- Data files ---
datas = []
datas += collect_data_files("presidio_analyzer")
datas += collect_data_files("presidio_anonymizer")
# spaCy model data
for model_dir, model_name in spacy_models:
    datas.append((model_dir, model_name))
# React frontend build (served by FastAPI as static files)
if os.path.isdir(web_dist):
    datas.append((web_dist, "web_dist"))
else:
    raise FileNotFoundError(
        f"React frontend not built. Run 'cd web && npm run build' first.\n"
        f"Looked in: {web_dist}"
    )

# --- Hidden imports ---
hiddenimports = []
hiddenimports += collect_submodules("presidio_analyzer.predefined_recognizers")
hiddenimports += collect_submodules("presidio_analyzer.nlp_engine")
hiddenimports += collect_submodules("spacy.lang.fi")
hiddenimports += collect_submodules("spacy.lang.en")
hiddenimports += collect_submodules("thinc")
hiddenimports += [
    "fi_core_news_sm",
    "en_core_web_sm",
    "anonymisointi.recognizers",
    "anonymisointi.recognizers.finnish_ssn",
    "anonymisointi.recognizers.finnish_phone",
    "anonymisointi.recognizers.finnish_date",
    "anonymisointi.recognizers.url_recognizer",
    "anonymisointi.recognizers.custom_deny_list",
    "anonymisointi.pipeline",
    "anonymisointi.engine",
    "anonymisointi.mapping",
    "anonymisointi.config",
    "anonymisointi.api",
    "anonymisointi.api.main",
    "anonymisointi.api.routes",
    "anonymisointi.api.schemas",
    "uvicorn",
    "uvicorn.logging",
    "uvicorn.loops",
    "uvicorn.loops.auto",
    "uvicorn.protocols",
    "uvicorn.protocols.http",
    "uvicorn.protocols.http.auto",
    "uvicorn.protocols.websockets",
    "uvicorn.protocols.websockets.auto",
    "uvicorn.lifespan",
    "uvicorn.lifespan.on",
]

a = Analysis(
    ["../src/anonymisointi/launcher.py"],
    pathex=["../src"],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["tkinter", "test", "unittest"],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="Anonymisointi",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,  # Keep console for server output
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="Anonymisointi",
)

app = BUNDLE(
    coll,
    name="Anonymisointi.app",
    icon="../pyinstaller/icon.icns" if os.path.exists("../pyinstaller/icon.icns") else None,
    bundle_identifier="fi.yle.anonymisointi",
    info_plist={
        "CFBundleDisplayName": "Anonymisointi",
        "CFBundleShortVersionString": "0.1.0",
        "NSHighResolutionCapable": True,
        "LSBackgroundOnly": False,
    },
)

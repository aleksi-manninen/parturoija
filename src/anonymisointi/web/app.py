"""Gradio web interface for the pseudonymization tool."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import gradio as gr

from anonymisointi.pipeline import anonymize


def _process(
    text: str | None,
    file: str | None,
    language: str,
    threshold: float,
    deny_list_file: str | None,
) -> tuple[str, str, str | None]:
    """Process input text or file and return pseudonymized output.

    Returns:
        Tuple of (pseudonymized_text, entity_table_markdown, mapping_file_path).
    """
    # Get text from file if uploaded
    if file and not text:
        text = Path(file).read_text(encoding="utf-8")

    if not text or not text.strip():
        return "No input text provided.", "", None

    # Parse deny list if uploaded
    deny_list = None
    if deny_list_file:
        deny_path = Path(deny_list_file)
        if deny_path.exists():
            deny_list = [
                line.strip()
                for line in deny_path.read_text(encoding="utf-8").splitlines()
                if line.strip() and not line.startswith("#")
            ]

    lang_code = "fi" if language == "Suomi (Finnish)" else "en"

    pseudonymized_text, mapping, _results = anonymize(
        text=text,
        language=lang_code,
        threshold=threshold,
        deny_list=deny_list,
    )

    # Build entity table
    table = mapping.get_entity_table()
    if table:
        header = (
            "| Tyyppi | Alkuperäinen | Korvaus |\n|--------|-------------|--------|\n"
        )
        rows = "\n".join(
            f"| {r['type']} | {r['original']} | {r['placeholder']} |" for r in table
        )
        table_md = header + rows
    else:
        table_md = "Ei tunnistettuja entiteettejä."

    # Save mapping to temp file for download
    mapping_file = tempfile.NamedTemporaryFile(
        suffix="_mapping.json", delete=False, mode="w"
    )
    mapping.save(mapping_file.name)
    mapping_file.close()

    return pseudonymized_text, table_md, mapping_file.name


_CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fira+Sans:wght@300;400;500;600;700&display=swap');

:root {
    --yle-turquoise: #00B4C5;
    --yle-turquoise-dark: #009AA8;
    --yle-turquoise-light: #33C3D1;
    --yle-turquoise-subtle: #E6F8FA;
}

* {
    font-family: 'Fira Sans', sans-serif !important;
}

.gradio-container {
    max-width: 100% !important;
}

h1 {
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
}

.gradio-container .prose p {
    font-weight: 400 !important;
    color: var(--body-text-color) !important;
}

/* Primary button */
button.primary {
    background: var(--yle-turquoise) !important;
    border-color: var(--yle-turquoise) !important;
    font-weight: 600 !important;
}
button.primary:hover {
    background: var(--yle-turquoise-dark) !important;
    border-color: var(--yle-turquoise-dark) !important;
}

/* Focus rings */
.gradio-container input:focus,
.gradio-container textarea:focus,
.gradio-container select:focus,
.gradio-container button:focus-visible {
    border-color: var(--yle-turquoise) !important;
    box-shadow: 0 0 0 2px rgba(0, 180, 197, 0.2) !important;
}

/* Slider accent */
input[type="range"]::-webkit-slider-thumb {
    background: var(--yle-turquoise) !important;
}
input[type="range"]::-moz-range-thumb {
    background: var(--yle-turquoise) !important;
}
.gradio-container .range-slider {
    accent-color: var(--yle-turquoise) !important;
}

/* Dark mode */
@media (prefers-color-scheme: dark) {
    :root {
        --yle-turquoise-subtle: #0D2D30;
    }
}
.dark {
    --yle-turquoise-subtle: #0D2D30;
}

/* Middle column controls layout */
.middle-controls {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
}
"""


def launch() -> None:
    """Launch the Gradio web interface."""
    yle_theme = gr.themes.Soft(
        primary_hue=gr.themes.Color(
            c50="#E6F8FA",
            c100="#B3ECF1",
            c200="#80E0E8",
            c300="#4DD4DF",
            c400="#26CBD8",
            c500="#00B4C5",
            c600="#009AA8",
            c700="#00808C",
            c800="#006670",
            c900="#004C54",
            c950="#003338",
        ),
        font=gr.themes.GoogleFont("Fira Sans"),
        font_mono=gr.themes.GoogleFont("Fira Mono"),
    )

    with gr.Blocks(title="Parturoija") as app:
        gr.Markdown(
            "# Parturoija\n"
            "Pseudonymisoi henkilötiedot tekstistä ennen analyysiä.\n"
            "Korvaa nimet, paikat ja muut tunnisteet tunnisteilla kuten [HENKILÖ-1].\n"
            "Syötä teksti tai lataa tiedosto, valitse kieli ja paina **Pseudonymisoi**."
        )

        with gr.Row(equal_height=True):
            # Left column (40%) — Input
            with gr.Column(scale=2, min_width=200):
                text_input = gr.Textbox(
                    label="Teksti",
                    placeholder="Liitä teksti tähän...",
                    lines=16,
                )
                file_input = gr.File(
                    label="Tai lataa tiedosto (.txt)",
                    file_types=[".txt"],
                )

            # Middle column (20%) — Controls
            with gr.Column(scale=1, min_width=160):
                language = gr.Dropdown(
                    choices=["Suomi (Finnish)", "English"],
                    value="Suomi (Finnish)",
                    label="Kieli",
                )
                threshold = gr.Slider(
                    minimum=0.1,
                    maximum=1.0,
                    value=0.4,
                    step=0.05,
                    label="Tunnistuskynnys",
                )
                submit_btn = gr.Button(
                    "Pseudonymisoi", variant="primary", size="lg"
                )
                with gr.Accordion("Lisämääritykset", open=False):
                    deny_list = gr.File(
                        label="Kiellettyjen sanojen lista (.txt)",
                        file_types=[".txt"],
                    )
                    mapping_download = gr.File(
                        label="Kartoitustiedosto (JSON)",
                        interactive=False,
                    )

            # Right column (40%) — Output
            with gr.Column(scale=2, min_width=200):
                output_text = gr.Textbox(
                    label="Pseudonymisoitu teksti",
                    lines=16,
                    interactive=False,
                )
                entity_table = gr.Markdown(label="Tunnistetut entiteetit")

        submit_btn.click(
            fn=_process,
            inputs=[text_input, file_input, language, threshold, deny_list],
            outputs=[output_text, entity_table, mapping_download],
        )

    app.launch(
        server_name="127.0.0.1",
        share=False,
        theme=yle_theme,
        css=_CUSTOM_CSS,
        inbrowser=getattr(sys, "frozen", False),
    )

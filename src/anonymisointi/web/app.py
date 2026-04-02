"""Gradio web interface for the anonymization tool."""

from __future__ import annotations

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
    """Process input text or file and return anonymized output.

    Returns:
        Tuple of (anonymized_text, entity_table_markdown, mapping_file_path).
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

    anonymized_text, mapping, _results = anonymize(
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

    return anonymized_text, table_md, mapping_file.name


def launch() -> None:
    """Launch the Gradio web interface."""
    with gr.Blocks(
        title="Anonymisointi",
        theme=gr.themes.Soft(),
    ) as app:
        gr.Markdown(
            "# Anonymisointi\n"
            "Poista henkilötiedot tekstistä ennen LLM-analyysiä.\n"
            "Syötä teksti tai lataa tiedosto, valitse kieli ja paina **Anonymisoi**."
        )

        with gr.Row():
            with gr.Column():
                text_input = gr.Textbox(
                    label="Teksti",
                    placeholder="Liitä teksti tähän...",
                    lines=12,
                )
                file_input = gr.File(
                    label="Tai lataa tiedosto (.txt)",
                    file_types=[".txt"],
                )

                with gr.Row():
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

                deny_list = gr.File(
                    label="Kiellettyjen sanojen lista (valinnainen, .txt)",
                    file_types=[".txt"],
                )

                submit_btn = gr.Button("Anonymisoi", variant="primary")

            with gr.Column():
                output_text = gr.Textbox(
                    label="Anonymisoitu teksti",
                    lines=12,
                    interactive=False,
                )
                entity_table = gr.Markdown(label="Tunnistetut entiteetit")
                mapping_download = gr.File(
                    label="Lataa kartoitustiedosto (JSON)",
                    interactive=False,
                )

        submit_btn.click(
            fn=_process,
            inputs=[text_input, file_input, language, threshold, deny_list],
            outputs=[output_text, entity_table, mapping_download],
        )

    app.launch(server_name="127.0.0.1", share=False)

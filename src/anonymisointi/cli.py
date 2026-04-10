"""Command-line interface for the pseudonymization tool (Parturoija)."""

from __future__ import annotations

import sys
from pathlib import Path

import click

from anonymisointi.pipeline import anonymize_file


@click.command()
@click.argument("input_file", type=click.Path(exists=True), required=False)
@click.option(
    "-o", "--output", "output_path", type=click.Path(), help="Output file path."
)
@click.option(
    "-m",
    "--mapping",
    "mapping_input",
    type=click.Path(),
    help="Path to existing mapping file to reuse.",
)
@click.option(
    "--save-mapping",
    "mapping_output",
    type=click.Path(),
    help="Where to save mapping JSON.",
)
@click.option(
    "--lang",
    type=click.Choice(["fi", "en"]),
    default="fi",
    show_default=True,
    help="Language of the text.",
)
@click.option(
    "--threshold",
    type=float,
    default=0.4,
    show_default=True,
    help="Minimum confidence score.",
)
@click.option(
    "--deny-list",
    "deny_list_path",
    type=click.Path(exists=True),
    help="Path to custom deny-list file (one term per line).",
)
@click.option(
    "--entities",
    "entity_types",
    type=str,
    default=None,
    help="Comma-separated entity types to detect.",
)
@click.option(
    "--dry-run", is_flag=True, help="Show detected entities without pseudonymizing."
)
@click.option("--verbose", is_flag=True, help="Show detailed detection info.")
@click.option("--web", is_flag=True, help="Launch Gradio web UI.")
@click.option("--api", is_flag=True, help="Launch API server for React frontend.")
@click.option("--port", type=int, default=8000, show_default=True, help="API server port.")
@click.version_option(package_name="anonymisointi")
def main(
    input_file: str | None,
    output_path: str | None,
    mapping_input: str | None,
    mapping_output: str | None,
    lang: str,
    threshold: float,
    deny_list_path: str | None,
    entity_types: str | None,
    dry_run: bool,
    verbose: bool,
    web: bool,
    api: bool,
    port: int,
) -> None:
    """Pseudonymize transcripts by replacing PII with consistent placeholders.

    Reads a text file and replaces names, organizations, locations, emails,
    phone numbers, and other identifiers with tags like [PERSON-1], [ORG-1].
    This is pseudonymization — the original data can be restored via the mapping file.
    """
    if web:
        _launch_web()
        return

    if api:
        _launch_api(port)
        return

    if input_file is None:
        click.echo(
            "Error: Missing argument 'INPUT_FILE'. Use --web or --api for the web interface."
        )
        click.echo("Usage: anonymize <input.txt> [OPTIONS]")
        sys.exit(1)

    entities = None
    if entity_types:
        entities = [e.strip().upper() for e in entity_types.split(",")]

    input_path = Path(input_file)
    text = input_path.read_text(encoding="utf-8")

    if dry_run:
        _dry_run(text, lang, threshold, entities, deny_list_path, verbose)
        return

    out, mapping = anonymize_file(
        input_path=input_path,
        output_path=output_path,
        mapping_path=mapping_output,
        language=lang,
        threshold=threshold,
        entities=entities,
        deny_list_path=deny_list_path,
        existing_mapping_path=mapping_input,
    )

    click.echo(f"Pseudonymized: {out}")
    click.echo(f"Mapping:       {mapping}")


def _dry_run(
    text: str,
    lang: str,
    threshold: float,
    entities: list[str] | None,
    deny_list_path: str | None,
    verbose: bool,
) -> None:
    """Show detected entities without pseudonymizing."""
    from anonymisointi.pipeline import anonymize as run_anonymize

    _anonymized, mapping, results = run_anonymize(
        text=text,
        language=lang,
        threshold=threshold,
        entities=entities,
        deny_list_path=deny_list_path,
    )

    if not results:
        click.echo("No entities detected.")
        return

    click.echo(f"Found {len(results)} entities:\n")

    for r in sorted(results, key=lambda x: x.start):
        surface = text[r.start : r.end]
        placeholder = mapping.get_placeholder(r.entity_type, surface)
        # Find line number
        line_num = text[: r.start].count("\n") + 1
        line_str = f"Line {line_num:>3}"

        if verbose:
            click.echo(
                f"  {line_str}:  {surface!r:30s} {r.entity_type:20s} "
                f"score={r.score:.2f}  -> {placeholder}"
            )
        else:
            click.echo(
                f"  {line_str}:  {surface!r:30s} {r.entity_type:15s} -> {placeholder}"
            )


def _launch_api(port: int) -> None:
    """Launch the FastAPI server."""
    try:
        import uvicorn
    except ImportError:
        click.echo("API server requires the 'api' extra: pip install anonymisointi[api]")
        sys.exit(1)
    click.echo(f"Starting API server on http://127.0.0.1:{port}")
    uvicorn.run("anonymisointi.api.main:app", host="127.0.0.1", port=port, reload=True)


def _launch_web() -> None:
    """Launch the Gradio web interface."""
    try:
        from anonymisointi.web.app import launch
    except ImportError:
        click.echo("Web UI requires the 'web' extra: pip install anonymisointi[web]")
        sys.exit(1)
    launch()

from __future__ import annotations

import sys
from pathlib import Path

import click

from clean_code_bot import __version__
from clean_code_bot.config import DEFAULT_MAX_BYTES, DEFAULT_MODEL
from clean_code_bot.llm import refactor_source
from clean_code_bot.sanitizer import SanitizationError, sanitize_source_file


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(__version__, prog_name="clean-code-bot")
def main() -> None:
    """Refactor a source file toward SOLID with documentation (Groq-powered)."""


@main.command("refactor")
@click.argument("input_path", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.option(
    "-o",
    "--output",
    type=click.Path(dir_okay=False, path_type=Path),
    help="Write refactored code to this path. If omitted, print to stdout.",
)
@click.option(
    "--language",
    default=None,
    help="Optional language hint (e.g. python, typescript).",
)
@click.option(
    "--model",
    default=None,
    envvar="GROQ_MODEL",
    help=f"Groq model id (default: {DEFAULT_MODEL}).",
)
@click.option(
    "--max-bytes",
    default=DEFAULT_MAX_BYTES,
    show_default=True,
    type=int,
    help="Maximum input file size in bytes.",
)
@click.option(
    "--injection-hint-limit",
    default=5,
    show_default=True,
    type=int,
    help="Abort if heuristic prompt-injection pattern matches exceed this count.",
)
@click.option(
    "--show-analysis/--no-show-analysis",
    default=False,
    help="Print the full model reply (CoT + delimited code). Default: only refactored code or errors.",
)
def refactor_cmd(
    input_path: Path,
    output: Path | None,
    language: str | None,
    model: str | None,
    max_bytes: int,
    injection_hint_limit: int,
    show_analysis: bool,
) -> None:
    """Send INPUT_PATH through the CoT refactor pipeline."""
    try:
        sanitized = sanitize_source_file(
            input_path,
            max_bytes=max_bytes,
            injection_hint_limit=injection_hint_limit,
        )
    except SanitizationError as exc:
        raise click.ClickException(str(exc)) from exc

    try:
        result = refactor_source(
            sanitized,
            language_hint=language,
            model=model,
        )
    except RuntimeError as exc:
        raise click.ClickException(str(exc)) from exc
    except Exception as exc:  # noqa: BLE001 — surface API errors to CLI users
        raise click.ClickException(f"Groq request failed: {exc}") from exc

    if show_analysis:
        click.echo(result.full_message)

    code = result.refactored_code
    if code is None:
        click.echo(
            "Warning: could not find <<<REFACTORED_CODE_START>>> ... "
            "<<<REFACTORED_CODE_END>>> block; dumping full message.\n",
            err=True,
        )
        click.echo(result.full_message)
        sys.exit(2)

    if output is not None:
        output.write_text(code, encoding="utf-8")
        click.echo(f"Wrote {output}")
    elif not show_analysis:
        click.echo(code)


if __name__ == "__main__":
    main()

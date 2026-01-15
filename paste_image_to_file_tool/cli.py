"""CLI entry point for paste-image-to-file-tool.

Watches clipboard for images and saves them with incremental filenames.
"""

import atexit
from pathlib import Path
from typing import Annotated

import typer

from paste_image_to_file_tool.clipboard import run_auto_mode, run_manual_mode
from paste_image_to_file_tool.completion import completion_app
from paste_image_to_file_tool.logging_config import get_logger, setup_logging
from paste_image_to_file_tool.telemetry import TelemetryConfig, TelemetryService, traced

logger = get_logger(__name__)

app = typer.Typer(invoke_without_command=True)


def version_callback(value: bool) -> None:
    """Print version and exit."""
    if value:
        typer.echo("paste-image-to-file-tool version 0.1.0")
        raise typer.Exit()


def _shutdown_telemetry() -> None:
    """Shutdown telemetry on exit."""
    TelemetryService.get_instance().shutdown()


@traced("paste_watcher")
def _run_paste_watcher(auto: bool, manual: bool) -> None:
    """Run the paste watcher in specified mode."""
    directory = Path.cwd()
    logger.info("Starting paste watcher in %s", directory)

    if manual:
        run_manual_mode(directory)
    else:
        run_auto_mode(directory)


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    verbose: Annotated[
        int,
        typer.Option(
            "--verbose",
            "-v",
            count=True,
            help="Increase verbosity: -v=INFO, -vv=DEBUG, -vvv=TRACE.",
        ),
    ] = 0,
    version: Annotated[
        bool | None,
        typer.Option(
            "--version",
            callback=version_callback,
            is_eager=True,
            help="Show version and exit.",
        ),
    ] = None,
    telemetry: Annotated[
        bool,
        typer.Option(
            "--telemetry",
            envvar="OTEL_ENABLED",
            help="Enable OpenTelemetry tracing. Env: OTEL_ENABLED=true.",
        ),
    ] = False,
    auto: Annotated[
        bool,
        typer.Option(
            "--auto",
            "-a",
            help="Auto mode: poll clipboard, save on change. [default]",
        ),
    ] = False,
    manual: Annotated[
        bool,
        typer.Option(
            "--manual",
            "-m",
            help="Manual mode: press Enter to save clipboard image.",
        ),
    ] = False,
) -> None:
    """Save clipboard images to numbered PNG files (1.png, 2.png, ...).

    Watches the clipboard for images and saves them with incremental filenames
    in the current directory. Continues from next available number if files exist.

    Examples:
        paste-image-to-file-tool          # Auto mode (default), polls clipboard
        paste-image-to-file-tool -m       # Manual mode, press Enter to save
        paste-image-to-file-tool -v       # Auto mode with INFO logging
        paste-image-to-file-tool -vv      # Auto mode with DEBUG logging

    Output:
        waiting for paste
        writing 1.png
        waiting for paste
        writing 2.png
        ...
    """
    setup_logging(verbose)

    # Initialize telemetry
    config = TelemetryConfig.from_env()
    config.enabled = telemetry or config.enabled
    TelemetryService.get_instance().initialize(config)
    atexit.register(_shutdown_telemetry)

    if ctx.invoked_subcommand is None:
        # Default to auto mode if neither specified
        if not auto and not manual:
            auto = True
        _run_paste_watcher(auto, manual)


app.add_typer(completion_app, name="completion")


if __name__ == "__main__":
    app()

from importlib.metadata import version as package_version
from pathlib import Path

import typer

from audiocleaner.ambience import ambience_path
from audiocleaner.config import load_profile
from audiocleaner.io import load_audio, save_audio
from audiocleaner.logging_config import setup_logging
from audiocleaner.pipeline_factory import build_pipeline
from audiocleaner.profiles import list_profiles, resolve_profile

app = typer.Typer(
    name="audiocleaner",
    help="Offline audio cleaning pipeline",
    no_args_is_help=True,
)


@app.command()
def clean(
    files: list[Path] = typer.Argument(
        ...,
        exists=True,
        dir_okay=False,
        help="One or more .wav files to clean.",
    ),
    profile: str = typer.Option(
        "child_story",
        "--profile",
        "-p",
        help="Profile name (see `audiocleaner profiles`) or path to a YAML file.",
    ),
    output_dir: Path | None = typer.Option(
        None,
        "--output",
        "-o",
        file_okay=False,
        help="Folder for the .mp3 files. Default: next to each input file.",
    ),
):
    """
    Clean audio files and export them as <name>_cleaned.mp3.
    """
    setup_logging()

    try:
        config = load_profile(resolve_profile(profile))
        pipeline = build_pipeline(config)
        if config.ambience.enabled:
            ambience_path(config.ambience.theme)  # fail before the slow processing
    except (FileNotFoundError, ValueError) as error:
        raise typer.BadParameter(str(error), param_hint="--profile") from error

    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)

    for file in files:
        output = (output_dir or file.parent) / f"{file.stem}_cleaned.mp3"

        cleaned = pipeline.run(load_audio(file))
        save_audio(cleaned, output, ambience=config.ambience)

        typer.echo(f"Created {output}")


@app.command()
def profiles():
    """
    List available profiles.
    """
    for profile in list_profiles():
        typer.echo(profile)


@app.command()
def version():
    """
    Display version.
    """
    typer.echo(f"audiocleaner {package_version('audiocleaner')}")


if __name__ == "__main__":
    app()

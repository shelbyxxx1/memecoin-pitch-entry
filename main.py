from os import environ
from pathlib import Path


PITCH = (
    "GrudgeFund pays compound interest on grudges, so the coworker who stole "
    "your yogurt in 2014 is now your retirement plan."
)


def main() -> None:
    output_directory = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(
        PITCH + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()

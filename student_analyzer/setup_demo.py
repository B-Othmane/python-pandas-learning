"""Copy fictional student records and subject weights into the local data folder."""

from pathlib import Path
from shutil import copyfile


def main() -> None:
    project = Path(__file__).resolve().parent
    local_data = project / "data"
    names = ("config.json", "students.csv")
    if any((local_data / name).exists() for name in names):
        raise SystemExit("Student data or configuration already exists. Demo setup is only for an empty data folder.")

    local_data.mkdir(exist_ok=True)
    for name in names:
        copyfile(project / "examples" / name, local_data / name)
    print(f"Fictional student data is ready in {local_data}")


if __name__ == "__main__":
    main()

from datetime import datetime
from pathlib import Path
import zipfile

# Исключаем системный мусор и тяжелые папки
EXCLUDE_DIRS = {".git", ".venv", "__pycache__", "practice5", "backups"}
EXCLUDE_SUFFIXES = {".pyc", ".pyo"}
EXCLUDE_FILES = {".env"}

def create_backup(project_dir: Path, backup_dir: Path) -> Path:
    if not project_dir.exists():
        raise FileNotFoundError(f"Папка проекта не найдена: {project_dir}")
    if not project_dir.is_dir():
        raise NotADirectoryError(f"Путь не является папкой: {project_dir}")

    backup_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive = backup_dir / f"{project_dir.name}_backup_{timestamp}.zip"

    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for path in project_dir.rglob("*"):
            if path.is_dir():
                continue
            if any(part in EXCLUDE_DIRS for part in path.parts):
                continue
            if path.suffix in EXCLUDE_SUFFIXES or path.name in EXCLUDE_FILES:
                continue
            zip_file.write(path, path.relative_to(project_dir))

    return archive

def main():
    raw_path = input("Папка проекта (Enter — текущая): ").strip()
    project_dir = Path(raw_path or ".").expanduser().resolve()
    backup_dir = Path("backups").resolve()

    try:
        archive = create_backup(project_dir, backup_dir)
        print("Архив создан:", archive)
    except (FileNotFoundError, NotADirectoryError) as error:
        print("Ошибка:", error)

if __name__ == "__main__":
    main()
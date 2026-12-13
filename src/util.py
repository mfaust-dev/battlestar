"""Utility functions for the BattleStar project."""

import json
from collections.abc import Generator
from pathlib import Path
from zipfile import ZipFile


type JsonRecord = dict[str, object]


def unpack_sb3_assets(file_path: str | Path) -> None:
    """Unpacks the specified sb3 (Scratch 3.0 project) file."""
    path = Path(file_path).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"{file_path} not found.")
    with ZipFile(path) as file:
        objs = json.loads(file.read("project.json"))
        extract_assets(objs, file, path, "costumes")
        extract_assets(objs, file, path, "sounds")


def extract_assets(objs: JsonRecord, file: ZipFile, path: Path, target: str) -> None:
    """Extract assets into parent sprite directories."""
    for record in find_key(objs, target):
        for asset in record[target]:
            zipinfo_name = asset["md5ext"]
            match Path(zipinfo_name).suffix:
                case ".png":
                    directory = path.parent / "assets" / "images" / record["name"]
                case ".wav":
                    directory = path.parent / "assets" / "sounds" / record["name"]
                case _:
                    continue
            extracted = file.extract(zipinfo_name, directory)
            file_name = f"{asset['name']}.{asset['dataFormat']}"
            new_name = Path(extracted).rename(directory / file_name).name
            print(f"Extracted: {extracted}, renamed to {new_name}")


def find_key(obj: JsonRecord | list[object], target: str) -> Generator[JsonRecord, None, None]:
    """Find a key in an arbitrarily deep dictionary and yield the parent object."""
    if isinstance(obj, list):
        for li in obj:
            if isinstance(li, (dict, list)):
                yield from find_key(li, target)
    if isinstance(obj, dict):
        if target in obj:
            yield obj
        for value in obj.values():
            if isinstance(value, (dict, list)):
                yield from find_key(value, target)

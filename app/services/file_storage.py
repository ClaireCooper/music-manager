from pathlib import Path
import os

from fastapi import UploadFile

INCOMING_DIR = Path(
    os.getenv("INCOMING_DIR", "srv/incoming"),
)

CHUNK_SIZE = 1024 * 1024
MAX_FILE_SIZE = 1024 * 1024 * 1024

ALLOWED_EXTENSIONS = {
    ".mp3",
    ".flac",
    ".m4a",
    ".ogg",
    ".opus",
    ".wav",
    ".aac",
}


async def save_file(upload: UploadFile) -> tuple[str, int]:
    """
    Save an uploaded file into the incoming directory.

    Returns the stored filename and file size.
    """
    if not upload.filename:
        raise ValueError("Missing filename")

    # Remove any directory information supplied by the client.
    original_filename = upload.filename.replace("\\", "/").split("/")[-1]

    filename = Path(original_filename).name

    if not filename or filename in {".", ".."}:
        raise ValueError("Invalid filename")

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file type")

    INCOMING_DIR.mkdir(parents=True, exist_ok=True)

    stem = Path(filename).stem
    suffix = Path(filename).suffix

    destination = INCOMING_DIR / filename

    # Find a filename that doesn't already exist.
    counter = 1

    while True:
        try:
            output = destination.open("xb")
            break
        except FileExistsError:
            destination = INCOMING_DIR / f"{stem} ({counter}){suffix}"
            counter += 1

    total_size = 0

    try:
        with output:
            while chunk := await upload.read(CHUNK_SIZE):
                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise ValueError("File exceeds 1 GB limit")

                output.write(chunk)

    except Exception:
        destination.unlink(missing_ok=True)
        raise

    return destination.name, total_size

import os

ALLOWED_TYPES = ["image/jpeg", "image/png"]
MAX_SIZE = 5 * 1024 * 1024  # 5MB


def validate_file(file):
    if file.content_type not in ALLOWED_TYPES:
        raise Exception("Only JPG and PNG files allowed")

    file.file.seek(0, 2)
    size = file.file.tell()
    file.file.seek(0)

    if size > MAX_SIZE:
        raise Exception("File size must be below 5MB")


def save_file(file, upload_dir="uploads"):
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, file.filename)

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    return file_path
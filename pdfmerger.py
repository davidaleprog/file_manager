"""PDF merging utilities.

Provides a reusable `merge_pdfs` function that accepts file paths or
file-like objects and writes either to a path or a file-like object.

When run as a script, it preserves the original behavior but uses
`os.path.join` for safe path handling.
"""

import io
import os
import sys
from typing import Iterable, Union

try:
    from PyPDF2 import PdfMerger
except ModuleNotFoundError:
    try:
        from pypdf import PdfMerger
    except ModuleNotFoundError as exc:
        raise ModuleNotFoundError(
            "No PDF merger library found. Install one with:\n"
            f"{sys.executable} -m pip install pypdf\n"
            "(or activate the virtual env used to run this script)"
        ) from exc


def _to_fileobj(entry):
    """Convert a path, bytes, or UploadedFile-like object to a binary file-like object."""
    # If it's a path string, open it
    if isinstance(entry, (str, os.PathLike)):
        return open(os.fspath(entry), "rb")
    # If it's bytes, wrap in BytesIO
    if isinstance(entry, (bytes, bytearray)):
        return io.BytesIO(entry)
    # Assume it's a file-like with read/seek
    entry.seek(0)
    return entry


def merge_pdfs(
    inputs: Iterable[Union[str, bytes, "BinaryIO"]],
    output: Union[str, "BinaryIO"],
):
    """Merge PDFs from `inputs` and write to `output`.

    - `inputs` may be an iterable of file paths, bytes, or file-like objects.
    - `output` may be a file path or a writable file-like object.
    """
    merger = PdfMerger()
    opened_files = []

    try:
        for item in inputs:
            fobj = _to_fileobj(item)
            # keep track of files we opened so we can close them later
            if isinstance(item, (str, os.PathLike)) or isinstance(item, (bytes, bytearray)):
                opened_files.append(fobj)
            merger.append(fobj)

        # If output is a path, open file for writing
        if isinstance(output, (str, os.PathLike)):
            with open(os.fspath(output), "wb") as out_f:
                merger.write(out_f)
        else:
            # assume file-like
            merger.write(output)
    finally:
        merger.close()
        for f in opened_files:
            try:
                f.close()
            except Exception:
                pass


if __name__ == "__main__":
    # preserve original script behavior but safer
    path = r"C:\Users\SESA807382\Downloads"
    pdf_files = [
        "facture_summer_school.pdf",
        "facture_summer_school.pdf",
    ]

    input_paths = [os.path.join(path, p) for p in pdf_files]
    output_path = os.path.join(path, "merged_output.pdf")
    merge_pdfs(input_paths, output_path)
    print("PDFs merged successfully! ->", output_path)

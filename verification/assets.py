"""Optional offline import of historical proof bytes. No network access."""
from hashlib import sha256
from algorithms.guards import ready
from .ledgers import require


def key_of(row):
    return row.get("stream", row["case"])


def parts(row, folder):
    """Support legacy v0.4 directories and a flat set of locally split gzip files."""
    name = key_of(row)
    for root, stem, width in ((folder / name, "proof.lrat.gz.part", 2),
                              (folder, f"v0.5-{name}.lrat.gz.part", 3)):
        files = sorted(root.glob(stem + "*"))
        if files:
            for i, path in enumerate(files, 1):
                require(path.name == stem + str(i).zfill(width) and path.is_file(),
                        f"missing or unexpected part of {name}")
            return files
    raise FileNotFoundError(f"{name}: no local archive. Use the solve route.")


def assemble(row, paths, output):
    digest = sha256()
    with output.open("xb") as dst:
        for path in paths:
            with path.open("rb") as src:
                while data := src.read(1024**2):
                    ready()
                    digest.update(data)
                    dst.write(data)
    require(digest.hexdigest() == row["gz"], "assembled gzip checksum")

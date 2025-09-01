from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Paths:
    root: Path = Path(__file__).resolve().parents[1]
    assets: Path = root / "assets"
    processed: Path = root / "data" / "processed"
    models: Path = root / "models"

PATHS = Paths()
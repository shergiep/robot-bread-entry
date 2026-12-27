from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
source = ROOT / "entry.jpg"
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, target)

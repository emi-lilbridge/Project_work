import yaml
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

with open(ROOT_DIR/"config/config.yaml", "r") as f:
    conf = yaml.safe_load(f)


raw_path = ROOT_DIR / Path(conf["files"]["raw_path"])
wip_path = ROOT_DIR / Path(conf["files"]["wip_path"])
processed_path = ROOT_DIR / Path(conf["files"]["processed_path"])
import yaml
from pathlib import Path
def load_config(folder: str="config", file: str="config.yaml"):

    BASE_DIR = Path(__file__).resolve().parent.parent.parent

    config_path = BASE_DIR / folder / file

    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found at {config_path}")

    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    for key, relative_path in config["paths"].items():
        absolute_path = BASE_DIR / relative_path
        config["paths"][key] = str(absolute_path)
    
    return config


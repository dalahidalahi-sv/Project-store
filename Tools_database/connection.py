from sqlalchemy import create_engine
from pathlib import Path

CURRENT_PATH=Path(__file__).resolve().parent.parent
PATH_DATABASE=CURRENT_PATH/"Database"
PATH_DATABASE.mkdir(parents=True,exist_ok=True)
PATH_FILE_DATABASE=PATH_DATABASE/"store.db"

engine=create_engine(f"sqlite:///{PATH_FILE_DATABASE}")
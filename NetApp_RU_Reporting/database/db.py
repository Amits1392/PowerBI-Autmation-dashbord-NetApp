from sqlalchemy import create_engine

from config.settings import *

engine = create_engine(

    f"postgresql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}/{DB_NAME}"

)
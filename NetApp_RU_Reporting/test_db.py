from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://netappadmin:Netapp1!@localhost/netapp_ru"
)

conn = engine.connect()

print("Connected Successfully")

conn.close()
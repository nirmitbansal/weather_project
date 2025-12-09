# db_test.py -- simple DB diagnostics
import sys, traceback, urllib.parse
sys.path.append('src')   # so we can import src/config.py

try:
    from config import DB
except Exception as e:
    print("ERROR importing config.DB:", e)
    traceback.print_exc()
    raise SystemExit(1)

print("DB config read by Python:")
print(DB)

# build a SQLAlchemy URI that safely encodes the password
try:
    from sqlalchemy import create_engine, text
    pw = urllib.parse.quote_plus(DB.get('password') or '')
    uri = f"mysql+pymysql://{DB.get('user')}:{pw}@{DB.get('host')}:{DB.get('port')}/{DB.get('database')}"
    print("Connecting using URI (password hidden):", uri.replace(DB.get('password') or '', '***'))
except Exception as e:
    print("ERROR preparing engine:", e)
    traceback.print_exc()
    raise SystemExit(1)

try:
    engine = create_engine(uri, pool_pre_ping=True)
    with engine.connect() as conn:
        res = conn.execute(text("SELECT NOW();"))
        print("Connection OK — DB time:", res.scalar())
except Exception as e:
    print("FAILED to connect or query:")
    traceback.print_exc()

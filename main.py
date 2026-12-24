import pandas as pd
from tkinter import Tk, filedialog
from sqlalchemy import create_engine

root = Tk()
root.withdraw()
root.attributes("-topmost", True)

file_path = filedialog.askopenfilename(
    title="Выберите excel-файл",
    filetypes=[("Все файлы", "*.*")]
)

root.destroy()

db_url = "mysql+mysqlconnector://root:dp16bit01@localhost:3306/basic_sql"
engine = create_engine(db_url)

df = pd.read_excel(file_path)
df.to_sql("spider", con=engine, if_exists="replace", index=False)

query = """
    select PIR.code as PIR_code, SMR.code as SMR_code, PIR.stage as PIR_stage, SMR.stage as SMR_stage, PIR.name_wd as PIR_name_wd, SMR.name_wd as SMR_name_wd
    from
    (select code, name, stage, name_wd
    from spider
    where section = 'ПИР' and type_gpr = 'ТГ' and type = 'РД' and vol_fact = '1' and status_wd = 'Направлен') as PIR
    left join
    (select code, name, stage, name_wd
    from spider
    where section = 'СМР' and type_gpr = 'ТГ') as SMR
    on PIR.name_wd = SMR.name_wd
    where SMR.name_wd is null
"""

df = pd.read_sql(query, con=engine)
df.to_excel('result_analysis_WD.xlsx', index=False)
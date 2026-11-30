import pyodbc as liga

def ligacao():
    driver = "ODBC Driver 17 for SQL Server"
    servidor = r"DESKTOP-95M4KKQ\SQLEXPRESS1"
    bd = "login"
    nome = "sa"
    senha = "020387"
    try:
        conexao = liga.connect(f"DRIVER={driver};SERVER={servidor};"
                               f"DATABASE={bd};UID={nome};PWD={senha}", autocommit=True)
        return conexao
        #print(conexao)
    except liga.Error as erro:
        #print(erro)
        return None

ligacao()
import unicodedata, re
import pandas as pd
import tkinter as tk
from tkinter import filedialog

def caminho_planilha(planilha):
    Caminho = planilha.replace('"','')
    Caminho = Caminho.replace("\\","/")
    return Caminho

def validar_texto(texto):
  try:
    padrao = r'^[a-zA-Z0-9\.\,\*& _\(\)/\-]*$'
    if re.match(padrao, str(texto)):
        return True
    else:
        caracteres_invalidos = []
        for char in str(texto):
            if not re.match(padrao, char):
                caracteres_invalidos.append(char)
        return print(texto,caracteres_invalidos)
  except Exception as e:
    print(f"Erro ao converter texto: {e}")  

def validar_email(email):
    try:
        padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(padrao, str(email)):
            return True
        else:
            caracteres_invalidos = []
            for char in str(email):
                if not re.match(padrao, char):
                    caracteres_invalidos.append(char)
            email = str(email).replace(' ', '').replace('*', '')
            return print(email,caracteres_invalidos)
    except Exception as e:
        print(f"Erro ao validar email: {e}")
        return False

def validar_GD(texto):
    try:
        padrao = r'^GD\.(AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\.\d{3}\.\d{3}\.\d{3}$'
        if re.match(padrao, str(texto)):
            return True
        else:
            if str(texto) == 'nan':
                return True
            caracteres_invalidos = []
            for char in str(texto):
                if not re.match(padrao, char):
                    caracteres_invalidos.append(char)
            return print(texto,caracteres_invalidos)
    except Exception as e:
        print(f"Erro ao validar GD: {e}")
        return False

def converter_utf8(texto):
    try:
        texto = unicodedata.normalize('NFD', str(texto))
        texto = texto.encode('ascii', errors='ignore').decode('utf-8')
        try:
            for i in ['\r', '\n', '?', '\x02', '\x1f', '+', '~', '\\', '*']:
                texto = texto.replace(i, '')
        except Exception as e:
            print(f"Erro ao remover caracteres de retorno: {e}")
            return texto
        return texto
    except Exception as e:
        print(f"Erro ao converter texto: {e}")
        return texto

def main():
    root = tk.Tk().withdraw()
    arquivo_Planilha = filedialog.askopenfilename(title="Selecione um arquivo .xlsx",filetypes=[("Todos os arquivos", "*csv*")])
    Caminho = caminho_planilha(arquivo_Planilha)
    df = pd.read_csv(Caminho, sep=';')
    df = df.map(converter_utf8)
    caminho_saida = Caminho.replace('.csv', '_validado.csv')
    df.to_csv(caminho_saida, sep=';', encoding='utf-8', index=False)
    df = pd.read_csv(caminho_saida, sep=';')
    campos_Texto = df[['IdeMunicipioUC', 'DscLogradouroUC', 'DscBairroUC', 'NumLogradouroUC', 'NomTitular', 'NomOutroFabricanteModulo', 'NomModeloModulo', 'NomOutroFabricanteInversor', 'NomModeloInversor']]
    campo_email = df['DscEmailTitular']
    campo_GD = df['CodGD']
    df = campos_Texto.map(validar_texto)
    df = campo_email.map(validar_email)
    df = campo_GD.map(validar_GD)
    print("\nValidação concluída. Arquivo salvo em:", caminho_saida)
    
main()
import pyautogui as pg
import time
from datetime import datetime
import pyperclip as pc


# CONFIGURAÇÕES GERAIS

pg.PAUSE = 1
pg.FAILSAFE = True  # mover mouse para o canto superior esquerdo aborta


# COORDENADAS (AJUSTE AQUI)

VENDAS_X, VENDAS_Y = 142, 43
METAS_X, METAS_Y = 62, 78
IMPRESSORA_X, IMPRESSORA_Y = 1841, 208
PDF_X, PDF_Y = 671, 139
OK_X, OK_Y = 979, 792


# DATA DE HOJE

hoje = datetime.now()
data_formatada = hoje.strftime("%d.%m.%Y")


# CAMINHO / ARQUIVO

CAMINHO_SALVAR = r"\\SERVIDOR\PASTA\RELATORIOS"
NOME_ARQUIVO = f"BRASIL {data_formatada}.pdf"
NOME_ARQUIVO2 = f"BRASIL {data_formatada} - PREÇO NET.pdf"

# INÍCIO DO PROCESSO


print("Abrindo o sistema...")
pg.hotkey("win", "7")

time.sleep(5)

print("Realizando login...")
# pg.write("TECNICO")
# pg.press("tab")
pg.write("magic01#")
pg.press("enter")

time.sleep(5)

print("Clicando em VENDAS...")
pg.click(VENDAS_X, VENDAS_Y)

time.sleep(5)

print("Clicando em METAS...")
pg.click(METAS_X, METAS_Y)

time.sleep(5)

print("Clicando na IMPRESSORA...")
pg.click(IMPRESSORA_X, IMPRESSORA_Y)

time.sleep(25)

print("Exportando para PDF...")
pg.click(PDF_X, PDF_Y)

time.sleep(3)

print("Confirmando OK...")
pg.click(OK_X, OK_Y)

time.sleep(3)

print("Selecionando pasta para salvar...")
pg.click(x = 390, y = 132)
pg.write(CAMINHO_SALVAR)
pg.press("enter")

time.sleep(2)

# NOMEIO ARQUIVO

print("Salvando arquivo...")
pg.click(x=331, y=417) 
pg.write(NOME_ARQUIVO)
pg.press("enter")

time.sleep(2)

# ABRIR ARQUIVO? (NÃO)

pg.click(x=479, y=421)

time.sleep(2)

# FECHAR PREVIEW
pg.click(x=785, y=99)

time.sleep(2)

# PREÇO NET

pg.click(x=511, y=209)
print("Clicando na IMPRESSORA...")
pg.click(IMPRESSORA_X, IMPRESSORA_Y)

time.sleep(25)

print("Exportando para PDF...")
pg.click(PDF_X, PDF_Y)

time.sleep(3)

print("Confirmando OK...")
pg.click(OK_X, OK_Y)

time.sleep(3)

print("Selecionando pasta para salvar...")
pg.click(x = 390, y = 132)
pg.write(CAMINHO_SALVAR)
pg.press("enter")

time.sleep(2)

# NOMEIO ARQUIVO

print("Salvando arquivo...")
pg.click(x=331, y=417)
time.sleep(2)
pc.copy(NOME_ARQUIVO2)
pg.hotkey("ctrl", "v")
pg.press("enter")

time.sleep(2)

# ABRIR ARQUIVO? (NÃO)

pg.click(x=479, y=421)

time.sleep(2)

# FECHAR PREVIEW
pg.click(x=785, y=99)


#FECHAR SISTEMA

pg.click(x=1886, y=29)

print("Processo finalizado com sucesso.")

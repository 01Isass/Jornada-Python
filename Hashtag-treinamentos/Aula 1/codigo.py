#bibliotecas = pacotes de codigo
#pip install pyautogui
import time
import pyautogui

#Dando 0.5s de tempo entre um codigo e outro
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
#Passo 1: Entrar no sistema da empresa
#Entrar no navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
#fazer uma pausa maior pro site carregar
time.sleep(3)

#Passo 2: Fazer login
pyautogui.click(x=924, y=371) #a posição muda de acordo com a resolução da tela do pc
pyautogui.write("teste@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.press("tab") #passou para o botão
pyautogui.press("enter")
#pausa pro site carregar
time.sleep(3)

#Passo 3: Abrir a base de dados (importar o arquivo)
# pib install pandas openpyxl
import pandas
tabela = pandas.read_csv("produtos.csv")#caso n esteja na mesma pasta, passe o caminho compelo: "C: ..."
print(tabela)

#Para cada linha da minha tabela, eu vou executar o passo 4
for linha in tabela.index:
    #Passo 4: Cadastrar 1 produto
    #codigo
    pyautogui.click(x=902, y=258) #clica no primeiro campo, codigo
    codigo = str(tabela.loc[linha, "codigo"]) #tabelas do python sempre q vai localizar localização informação: entre colchetes []
    pyautogui.write(codigo)
    pyautogui.press("tab") #proximo campo

    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab") #proximo campo

    #tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab") #proximo campo

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab") #proximo campo

    #preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab") #proximo campo

    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab") #proximo campo

    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":          #nan = not a number = valor vazio
        pyautogui.write(obs)
    pyautogui.press("tab") #proximo campo, no caso o botão enviar

    pyautogui.press("enter")
    
    #voltar para o inicio da tela
    pyautogui.scroll(2000)

#Passo 5: Repetir o passo 4 até acabar a lista de produtos
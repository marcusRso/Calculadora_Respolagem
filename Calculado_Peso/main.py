import tkinter as tk

pesos = []

janela = tk.Tk()

janela.title("Calculadora de Peso")
janela.geometry("600x650")

#titulo
titulo = tk.Label(
    janela,
    text = "Calculadora de peso",
    font = ("Arial", 20)
)
titulo.pack(pady=20)

# campo da tara

label_tara = tk.Label (janela, text = "Tara por grade (kg): "
)

label_tara.pack()

entrada_tara = tk.Entry(janela)
entrada_tara.pack(pady=5)


# botao quantidade grades
label_quantidade = tk.Label(
    janela,
    text="Quantidade de grades:"
)
label_quantidade.pack()

entrada_quantidade = tk.Entry(janela)
entrada_quantidade.pack(pady=5)


# PESO

label_peso = tk.Label (janela, text="Adicionar peso (kg):")

label_peso.pack(pady=10)

entrada_peso = tk.Entry(janela)
entrada_peso.pack()



#lista de pesos adicionados
lista_pesos = tk.Listbox(janela, width=30, height=6)
lista_pesos.pack(pady=10)




# função adicionar peso

def adicionar_peso():
    #se tiver vazio o programa não roda
    if entrada_peso.get() == "":
        mensagem.config(text="Digite o peso da grade.")
        return

    if entrada_quantidade.get() == "":
        return

    if entrada_tara.get() == "":
        return

    #pega pesos
    peso = float(entrada_peso.get())
    pesos.append(peso)

    lista_pesos.insert(tk.END, f"{peso} kg")

    entrada_peso.delete(0, tk.END)

def remover_peso():

    selecionado = lista_pesos.curselection()

    if not selecionado:
        mensagem.config(text="Selecione um peso para remover.")
        return

    indice = selecionado[0]

    pesos.pop(indice)

    lista_pesos.delete(indice)

    mensagem.config(text="Peso removido.")


# função limpar lista de pesos
def limpar():
    pesos.clear()
    lista_pesos.delete(0, tk.END)

    resultado.config(text="peso bruto total: 0 kg")
    resultado_tara.config(text="Tara total: 0 kg")
    resultado_liquido.config(text="Peso Líquido: 0 kg")
    mensagem.config(text="")

#função finalizar calculo
def finalizar_calculo():

    # verifica se existem pesos
    if len(pesos) == 0:
        mensagem.config(text="Adicione pelo menos um peso.")
        return

    # verifica tara
    if entrada_tara.get() == "":
        mensagem.config(text="Digite a tara por grade.")
        return

    # verifica quantidade
    if entrada_quantidade.get() == "":
        mensagem.config(text="Digite a quantidade de grades.")
        return

    quantidade = int(entrada_quantidade.get())

    

    tara = float(entrada_tara.get())
    

    # calcula tara total
    tara_total = tara * quantidade

    # calcula peso bruto
    bruto = sum(pesos)

    # calcula peso líquido
    liquido = bruto - tara_total

    # mostra os resultados
    resultado.config(text=f"Peso bruto total: {bruto} kg")
    resultado_tara.config(text=f"Tara total: {tara_total} kg")
    resultado_liquido.config(text=f"Peso líquido: {liquido} kg")

    mensagem.config(text="Cálculo finalizado!")

# área dos botões
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

# botão adicionar
botao_adicionar = tk.Button(
    frame_botoes,
    text="Adicionar peso",
    command=adicionar_peso
)
botao_adicionar.pack(side="left", padx=5)

# botão remover
botao_remover = tk.Button(
    frame_botoes,
    text="Remover peso",
    command=remover_peso
)
botao_remover.pack(side="left", padx=5)


#Botao finalizar
botao_finalizar = tk.Button(janela, text="Finalizar calculo", command=finalizar_calculo)
botao_finalizar.pack(pady=10)

#Botão limpar
botao_limpar = tk.Button(janela, text="Limpar", command=limpar)
botao_limpar.pack()

#onde peso bruto aparece
resultado = tk.Label(janela, text="Peso bruto total: 0 kg")
resultado.pack(pady=20)

#onde tara total aparece
resultado_tara = tk.Label(janela, text="Tara total: 0 kg")
resultado_tara.pack()

#onde peso liquido aparece
resultado_liquido = tk.Label(janela, text="Peso liquido: 0 kg")
resultado_liquido.pack()

mensagem = tk.Label(janela, text="")
mensagem.pack()

janela.mainloop()


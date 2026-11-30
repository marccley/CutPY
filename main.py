import tkinter as tk
from tkinter import filedialog, messagebox
from withoutbg import WithoutBG

def selecionar_arquivo(titulo):

    return filedialog.askopenfilename(
        title=titulo,
        filetypes=[
            ("Imagem JPG", "*.jpg")
        ]
    )

def selecionar_saida():

    return filedialog.asksaveasfilename(
        title="Salvar Imagem Sem Fundo",
        defaultextension=".png",
        filetypes=[
            ("Imagem PNG", "*.png")
        ]
    )

def main():
    root = tk.Tk()
    root.withdraw()

    arquivo_entrada = selecionar_arquivo(
        "Selecione a imagem com fundo"
    )

    if not arquivo_entrada:
        return

    arquivo_saida = selecionar_saida()

    clcoding = WithoutBG.opensource()
    result = clcoding.remove_background(arquivo_entrada)
    result.save(arquivo_saida)

    messagebox.showinfo(
        "Concluído",
        "Retirado o fundo da imagem!"
    )


if __name__ == "__main__":
    main()

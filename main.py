import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from withoutbg import WithoutBG


def selecionar_arquivo(titulo):
    return filedialog.askopenfilename(
        title=titulo,
        filetypes=[("Imagem JPG", "*.jpg"), ("Imagem PNG", "*.png")],
    )


def selecionar_saida():
    return filedialog.asksaveasfilename(
        title="Salvar Imagem Sem Fundo",
        defaultextension=".png",
        filetypes=[("Imagem PNG", "*.png")],
    )


def processar_imagem(root, janela_progresso, arquivo_entrada, arquivo_saida):
    try:
        # Atualizado conforme o aviso do terminal
        clcoding = WithoutBG.open_weights()
        result = clcoding.remove_background(arquivo_entrada)
        result.save(arquivo_saida)

        root.after(0, lambda: finalizar_sucesso(root, janela_progresso))
    except Exception as e:
        erro_msg = str(e)
        root.after(0, lambda: finalizar_erro(root, janela_progresso, erro_msg))


def finalizar_sucesso(root, janela_progresso):
    janela_progresso.destroy()
    messagebox.showinfo("Concluído", "Retirado o fundo da imagem!")
    root.quit()


def finalizar_erro(root, janela_progresso, erro):
    janela_progresso.destroy()
    messagebox.showerror("Erro", f"Ocorreu um problema:\n{erro}")
    root.quit()


def main():
    root = tk.Tk()
    root.withdraw()

    arquivo_entrada = selecionar_arquivo("Selecione a imagem com fundo")
    if not arquivo_entrada:
        return

    arquivo_saida = selecionar_saida()
    if not arquivo_saida:
        return

    # Cria a janela de diálogo de progresso
    janela_progresso = tk.Toplevel(root)
    janela_progresso.title("Processando...")
    janela_progresso.geometry("320x110")
    janela_progresso.resizable(False, False)

    # Centraliza a janela na tela
    root.eval(f"tk::PlaceWindow {str(janela_progresso)} center")

    # Impede que o usuário feche a janela no "X" durante o processo
    janela_progresso.protocol("WM_DELETE_WINDOW", lambda: None)

    tk.Label(
        janela_progresso,
        text="Removendo o fundo da imagem...\nIsso pode levar alguns segundos.",
        pady=10,
    ).pack()

    barra = ttk.Progressbar(
        janela_progresso, mode="indeterminate", length=260
    )
    barra.pack(pady=5)
    barra.start(10)

    # Inicia o processamento em segundo plano
    thread = threading.Thread(
        target=processar_imagem,
        args=(root, janela_progresso, arquivo_entrada, arquivo_saida),
        daemon=True,
    )
    thread.start()

    # Inicia o loop principal do Tkinter para receber o retorno da thread
    root.mainloop()


if __name__ == "__main__":
    main()

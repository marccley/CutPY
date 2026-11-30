# CutPY — Removedor de Fundo de Imagens

Aplicação desktop simples e direta em Python para remover o fundo de imagens localmente (sem depender de internet ou APIs pagas), utilizando interface gráfica nativa com **Tkinter** e processamento em segundo plano com barra de carregamento.

**Idioma:** [English](README.md) | Português

---

## Funcionalidades

- **Seleção gráfica de arquivos:** Janelas nativas para escolher a imagem de entrada (`.jpg`, `.png`) e o local/nome do arquivo de saída (`.png`).
- **Processamento 100% local e offline:** Privacidade total e uso ilimitado diretamente na sua máquina.
- **Interface responsiva:** Execução em *thread* separada com janela de diálogo e barra de progresso animada para evitar travamentos durante o processamento.
- **Transparência preservada:** Exportação automática em formato PNG com canal Alfa (RGBA).

---

## Tecnologias e Créditos

Este projeto utiliza o motor de remoção de fundo fornecido pela biblioteca **[withoutbg](https://pypi.org/project/withoutbg/)**, disponível no PyPI.

- **Motor de IA:** `withoutbg` (Open Weights — execução local via ONNX Runtime, combinando roteamento inteligente entre modelos *withoutBG matting* e *BiRefNet*).
- **Interface Gráfica:** `tkinter` e `tkinter.ttk` (biblioteca padrão do Python).
- **Concorrência:** `threading` (para manter a interface fluida durante a inferência).

---

## Pré-requisitos

- **Python 3.10 ou superior** (testado no Python 3.14).
- **Espaço em disco:** Na **primeira execução**, a biblioteca `withoutbg` fará o download automático dos pesos do modelo (~1,5 GB) a partir do Hugging Face. Após esse download inicial, o aplicativo funciona totalmente offline.
- **GPU (Opcional):** Por padrão, o processamento ocorre via CPU. Caso possua placa de vídeo NVIDIA e queira acelerar a remoção, é possível instalar o suporte a CUDA conforme a documentação oficial do pacote.

---

## Instalação

1. **Clone o repositório ou acesse a pasta do projeto:**
   ```bash
   git clone https://github.com/marccley/CutPY.git
   cd CutPY
   ```

2. **Crie e ative um ambiente virtual (`.venv`):**

   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Instale a dependência principal:**
   ```bash
   pip install withoutbg
   ```

---

## Como Usar

Com o ambiente virtual ativado, execute o script principal:

```bash
python main.py
```

1. Selecione a imagem original com fundo (`.jpg` ou `.png`).
2. Escolha onde salvar a nova imagem sem fundo (`.png`).
3. Aguarde a janela **"Processando..."** concluir a remoção do fundo.
4. Uma mensagem de confirmação será exibida assim que o arquivo for salvo.

---

## Estrutura do Projeto

```text
CutPY/
├── .venv/           # Ambiente virtual Python
├── main.py          # Código-fonte principal da aplicação
└── README.md        # Documentação do projeto
```

---

## Licença e Atribuições

- O código deste repositório pode ser utilizado e modificado livremente.
- O pacote **withoutbg** é distribuído sob a licença **Apache 2.0**, utilizando pesos abertos que incluem componentes sob as licenças *Meta DINOv3 License*, *Apache 2.0* (Depth Anything V2) e *MIT* (BiRefNet). Consulte a [página oficial no PyPI](https://pypi.org/project/withoutbg/) para mais detalhes.

# CutPY — Removedor de Fundo de Imagens

CutPY é um pequeno aplicativo desktop em Python que remove fundos de imagens localmente. Ele usa uma interface nativa com Tkinter e processa as imagens em uma *thread* separada para manter a janela responsiva.

**Idioma:** [English](README.md) | Português

## Funcionalidades

- Escolha uma imagem de origem (`.jpg` ou `.png`) e o destino do resultado (`.png`) por meio de janelas nativas de seleção de arquivos.
- Processe imagens no seu computador usando o pacote `withoutbg`.
- Salve o resultado como PNG com transparência.
- Acompanhe o processamento por um indicador animado de progresso.

## Requisitos

- Python 3.10 ou mais recente.
- Tkinter, incluído na maioria das instalações do Python. Em algumas distribuições Linux, pode ser necessário instalá-lo separadamente.
- Acesso à internet e aproximadamente 1,5 GB de espaço livre na primeira execução, quando os pesos do modelo são baixados. Depois do download, a inferência pode ser executada localmente sem conexão com a internet.

O processamento usa a CPU por padrão. A aceleração opcional por GPU depende do hardware e de uma configuração compatível do ONNX Runtime.

## Instalação

Clone o repositório e acesse a pasta do projeto:

```bash
git clone https://github.com/marccley/CutPY.git
cd CutPY
```

Crie e ative um ambiente virtual:

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências fixadas para o projeto:

```bash
python -m pip install -r requirements.txt
```

## Como usar

Execute o aplicativo a partir da pasta do projeto:

```bash
python main.py
```

1. Selecione uma imagem JPG ou PNG com fundo.
2. Escolha onde salvar o PNG transparente.
3. Aguarde o processamento. O CutPY exibirá uma confirmação quando o arquivo for salvo.

## Arquivos do projeto

```text
CutPY/
├── main.py          # Código-fonte do aplicativo
├── requirements.txt # Dependências Python
├── README.md        # Documentação em inglês
├── README_pt.md     # Documentação em português
└── LICENSE          # Licença MIT
```

## Software de terceiros

O CutPY usa o [`withoutbg`](https://pypi.org/project/withoutbg/) para remover fundos. O pacote e os pesos dos modelos estão sujeitos às respectivas licenças e condições; consulte a documentação do pacote e as licenças dos modelos antes de redistribuí-los ou fazer outro uso. A licença MIT deste repositório se aplica ao código próprio do CutPY e não substitui as licenças de terceiros.

## Licença

O código do CutPY está disponível sob a licença MIT. Consulte [LICENSE](LICENSE) para ver o texto completo em inglês e sua tradução para o português.

[PYTHON_BADGE]: https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=lightskyblue
[TKINTER_BADGE]: https://img.shields.io/badge/GUI-Tkinter-orange?style=for-the-badge
[SQLSERVER_BADGE]: https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white
[PRS_BADGE]: https://img.shields.io/badge/PRs-welcome-green?style=for-the-badge
[LICENSE__BADGE]: https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge



<h1 align="center" style="font-weight: bold;">Despacha</h1>

<h3 align="center" style="font-weight: regular;">Gestão de tickets de suporte simples, rápida e sem complicações.</h3>



![python][PYTHON_BADGE]
![tkinter][TKINTER_BADGE]
![sqlserver][SQLSERVER_BADGE]
![prs][PRS_BADGE]
![license][LICENSE__BADGE]

<details open="open">
<summary>Índice</summary>

- [Como começar](#started)
  - [Pré-requisitos](#prerequisites)
  - [Clonar o repositório](#cloning)
  - [Instalar dependências](#dependencies)
  - [Base de dados](#database)
  - [Configurar a ligação](#config)
  - [Executar](#starting)
- [Funcionalidades](#routes)
  - [Conta e autenticação](#auth-detail)
  - [Registar ticket](#new-ticket-detail)
  - [Gerir tickets](#manage-detail)
- [Estrutura do projeto](#structure)
- [Limitações conhecidas](#limits)
- [Contribuir](#contribute)

</details>

<p align="justify">
  <b>Despacha é uma aplicação de ambiente de trabalho para gestão de tickets de suporte (Help Desk). Qualquer pessoa regista um pedido de ajuda; a equipa de suporte autentica-se, filtra os pedidos por prioridade e atualiza o seu estado até à resolução. Desenvolvida em Python com Tkinter e SQL Server.</b>
</p>

<h2 id="started">🚀 Como começar</h2>

Instruções para executar o projeto localmente.

<h3 id="prerequisites">Pré-requisitos</h3>

- **Windows** (o ficheiro `estilo.py` usa `ctypes.windll` para carregar as fontes)
- [Python 3.10 ou superior](https://www.python.org/downloads/) com Tkinter (já incluído na instalação oficial)
- [SQL Server](https://www.microsoft.com/sql-server/sql-server-downloads) (a edição Express é suficiente) e, de preferência, o [SQL Server Management Studio (SSMS)](https://learn.microsoft.com/sql/ssms/download-sql-server-management-studio-ssms)
- [ODBC Driver 17 for SQL Server](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server)
- [Git](https://git-scm.com)

<h3 id="cloning">Clonar o repositório</h3>

```bash
git clone https://github.com/karlafelopes/despacha_helpDesk_py.git
```

<h3 id="dependencies">Instalar dependências</h3>

```bash
pip install pyodbc bcrypt pillow
```

| Pacote | Para que serve |
|--------|----------------|
| `pyodbc` | ligação ao SQL Server |
| `bcrypt` | encriptação e verificação das passwords |
| `pillow` | imagem de fundo e logótipo |

> 💡 **Fonte opcional:** o visual usa a fonte [Nunito](https://fonts.google.com/specimen/Nunito). Se colocar `Nunito-Regular.ttf`, `Nunito-Bold.ttf` e `Nunito-SemiBold.ttf` na pasta do projeto, são carregadas automaticamente. Sem elas, o Tkinter usa uma fonte alternativa do sistema.

<h3 id="database">Base de dados</h3>

A aplicação usa **duas bases de dados** no mesmo servidor SQL Server:

| Base de dados | Tabela | Conteúdo |
|---------------|--------|----------|
| `login` | `utilizador` | `nome` e `senha` (hash bcrypt) dos utilizadores de suporte |
| `helpdesk` | `chamados` | `id`, `nome`, `prioridade`, `assunto`, `mensagem`, `dataCriacao`, `status`, `dataConclusao`, `resolvidoPor`, `eliminado` |

Para criá-las, restaure os backups `login.bak` e `helpdesk.bak`, por exemplo no SSMS (*Bases de dados → Restaurar Base de Dados → Dispositivo*) ou em T-SQL:

```sql
RESTORE DATABASE login    FROM DISK = N'C:\caminho\login.bak'    WITH REPLACE;
RESTORE DATABASE helpdesk FROM DISK = N'C:\caminho\helpdesk.bak' WITH REPLACE;
```

> ℹ️ Os backups foram criados numa instância recente do SQL Server (`MSSQL17`), por isso só podem ser restaurados numa versão **igual ou superior**. Se o SQL Server se queixar dos caminhos dos ficheiros `.mdf`/`.ldf`, acrescente `WITH MOVE` ou use o separador *Ficheiros* do SSMS.

<h3 id="config">Configurar a ligação</h3>

Edite o ficheiro `ligacao_sqlserver.py` e ajuste as variáveis da função `ligacao()` ao seu ambiente:

```python
driver   = "ODBC Driver 17 for SQL Server"
servidor = r"NOME-DO-PC\INSTANCIA"   # ex.: r"localhost\SQLEXPRESS"
bd       = "login"
nome     = "<utilizador-sql>"
senha    = "<password-sql>"
```

> 🔒 **Nunca faça commit de credenciais reais.** Antes de publicar o repositório, retire do código o servidor, o utilizador e a password, e prefira lê-los de variáveis de ambiente ou de um ficheiro de configuração listado no `.gitignore`.

<h3 id="starting">Executar</h3>

Execute a partir da pasta do projeto, porque o ícone, o logótipo e a imagem de fundo são carregados por caminho relativo.

```bash
python tk_main.py
```


<h2 id="routes">📍 Funcionalidades</h2>

A janela inicial ("Help Desk") mostra o logótipo, o nome **Despacha** e um menu com três opções:

| Opção | Descrição |
|-------|-----------|
| <kbd>Login</kbd> | autenticação da equipa de suporte |
| <kbd>Registar Conta</kbd> | criação de um novo utilizador |
| <kbd>Registar Ticket</kbd> | abertura de um pedido de suporte |

<h3 id="auth-detail">Conta e autenticação</h3>

- As passwords são guardadas como **hash bcrypt**, nunca em texto simples
- O nome de utilizador tem de ser escrito em **minúsculas** e não pode estar repetido
- É pedido o preenchimento da password e da sua confirmação
- Após o login, abre-se o painel de tickets com o nome do utilizador autenticado

<h3 id="new-ticket-detail">Registar ticket</h3>

Formulário disponível a partir do ecrã inicial. Todos os campos são obrigatórios.

| Campo | Valores |
|-------|---------|
| Nome | texto livre |
| Prioridade | `Baixa`, `Média`, `Alta` |
| Assunto | Acesso a sistemas, Alteração de Password, Erros no Microsoft 365, Impressora, Instabilidade de software, Problemas com Login, Problemas com Periféricos, Sem acesso à internet |
| Mensagem | descrição do problema |

A data de criação é registada automaticamente.

<h3 id="manage-detail">Gerir tickets</h3>

Depois do login, o painel apresenta uma tabela com os tickets (do mais recente para o mais antigo) e as colunas **Código, Nome, Prioridade, Assunto, Data do chamado** e **Status**.

| Ação | Descrição |
|------|-----------|
| Filtrar por prioridade | `Todas`, `Baixa`, `Média` ou `Alta` |
| Abrir Chamado | abre os detalhes do ticket selecionado (código, nome, prioridade, assunto, mensagem, datas e responsável) |
| Alterar status | `Aberto`, `Em resolução` ou `Fechado`; ao fechar, a data de conclusão é registada automaticamente e, ao reabrir, é limpa |
| Sair | volta ao ecrã inicial |

Os tickets marcados como eliminados (`eliminado = 1`) não aparecem na lista.


<h2 id="structure">🗂️ Estrutura do projeto</h2>

```
.
├── tk_main.py              # Aplicação principal (janelas, login e tickets)
├── estilo.py               # Cores, fontes e componentes visuais reutilizáveis
├── posicao.py              # Função para centrar janelas no ecrã
├── ligacao_sqlserver.py    # Ligação ao SQL Server (pyodbc)
├── icon.ico                # Ícone das janelas
├── logo.png                # Logótipo
├── img_bkg.jpg             # Imagem de fundo do ecrã inicial
├── login.bak               # Backup da base de dados "login"
└── helpdesk.bak            # Backup da base de dados "helpdesk"
```


<h2 id="limits">⚠️ Limitações conhecidas</h2>

Projeto com fins didáticos, com pontos que podem ser melhorados:

- Só funciona em **Windows**
- A ligação ao servidor está definida diretamente no código (ver [Configurar a ligação](#config))
- Não há opção na interface para eliminar tickets: o campo `eliminado` existe na base de dados, mas só é usado para filtrar a lista
- Qualquer pessoa pode abrir um ticket sem autenticação, e qualquer pessoa pode criar uma conta de suporte
- Não existem perfis de utilizador (por exemplo, administrador e técnico)
- Não há pesquisa por texto nem exportação de relatórios


<h2 id="contribute">📫 Contribuir</h2>

Sugestões e melhorias são bem-vindas! Para contribuir:

1. `git clone https://github.com/karlafelopes/despacha_helpDesk_py.git`
2. `git checkout -b feature/NOME-DA-FEATURE`
3. Siga o padrão de commits
4. Abra um Pull Request a explicar o problema resolvido ou a funcionalidade criada e, se houver alterações visuais, anexe capturas de ecrã. Depois, aguarde a revisão!

<h3>Documentação que pode ajudar</h3>

[📝 Como criar um Pull Request](https://www.atlassian.com/br/git/tutorials/making-a-pull-request)

[💾 Padrão de commits](https://gist.github.com/joshbuchea/6f47e86d2510bce28f8e7f42ae84c716)

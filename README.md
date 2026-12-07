# JonLook

**JonLook é um gerenciador local de credenciais desenvolvido em Python.** A ferramenta permite cadastrar, consultar e organizar credenciais por plataforma, armazenando os dados em um cofre criptografado protegido por uma Master Password.

Ao iniciar, o usuário informa sua chave principal. Se o cofre já existir, o sistema realiza o desbloqueio; caso contrário, cria um novo. Após a autenticação, é possível gerenciar as credenciais por meio de uma interface interativa no terminal.

O projeto utiliza **Argon2id** para derivação de chaves e **AES-256-GCM** para criptografia e autenticação dos dados.

> **Status:** Projeto educacional em desenvolvimento, com foco no estudo de criptografia aplicada, gerenciamento de chaves e arquitetura de software. Ainda não recomendado para armazenar credenciais reais em ambientes de produção.

---

## Funcionalidades

- **Cofre local:** armazenamento das credenciais em arquivo próprio (`.svault`).
- **Master Password:** chave principal utilizada para proteger o acesso ao cofre.
- **Criação e desbloqueio:** inicialização automática ou recuperação de um cofre existente.
- **Cadastro de credenciais:** registro de plataforma, login, senha e link.
- **Consulta por plataforma:** organização e recuperação de múltiplas credenciais associadas a um serviço.
- **Atualização:** alteração de senhas cadastradas.
- **Remoção:** exclusão de credenciais pelo identificador.
- **Persistência:** gravação dos dados criptografados, com suporte a backup durante as operações de escrita.

## Como funciona

O JonCrypt utiliza uma interface via terminal para interagir com o usuário.

O fluxo de utilização é dividido em três etapas:

1. **Inicialização:** o usuário informa a Master Password.
2. **Autenticação:** o sistema verifica a existência do cofre e tenta recuperar a chave de dados.
3. **Gerenciamento:** após o desbloqueio, o usuário pode cadastrar e consultar suas credenciais.

### Estrutura do cofre

Cada credencial possui os seguintes atributos:

| Campo | Descrição |
|---|---|
| ID | Identificador único |
| Platform | Plataforma ou serviço |
| Login | Usuário ou e-mail |
| Password | Senha da credencial |
| Link | Endereço do serviço |
| Created At | Data de criação |
| Updated At | Data da última atualização |

---

## Arquitetura criptográfica

O projeto implementa uma hierarquia de chaves para separar a proteção da chave principal da criptografia dos dados.

### Hierarquia de chaves

```text
             Master Password
                    |
                    v
                 Argon2id
                    |
                    v
              KEK (32 bytes)
                    |
                    v
               AES-256-GCM
                    |
                    v
              DEK criptografada
                    |
                    v
              Arquivo .svault
                    |
                    v
            Payload criptografado
```

### Master Password

Senha principal utilizada como entrada para o processo de derivação de chaves. Não é armazenada diretamente no cofre.

### KEK (Key Encryption Key)

Chave derivada da Master Password utilizando Argon2id. Sua função é proteger a DEK.

### DEK (Data Encryption Key)

Chave aleatória de 256 bits utilizada para criptografar e descriptografar o payload do cofre.

### Argon2id

Algoritmo de derivação de chaves utilizado para transformar a Master Password em uma chave criptográfica.

Parâmetros atuais:

- Time Cost: 2
- Memory Cost: 102400 KiB
- Parallelism: 8
- Hash Length: 32 bytes
- Salt: 16 bytes aleatórios

### AES-256-GCM

Algoritmo de criptografia autenticada utilizado para proteger a DEK e o payload.

Cada operação de criptografia utiliza um nonce aleatório de 12 bytes. O mecanismo também permite verificar a integridade e autenticidade dos dados durante a descriptografia.

### Fluxo de inicialização

1. O usuário informa sua Master Password.
2. O Argon2id deriva a KEK utilizando um salt aleatório.
3. Uma DEK aleatória de 32 bytes é gerada.
4. A KEK criptografa a DEK utilizando AES-256-GCM.
5. O sistema inicializa o payload e seus metadados.
6. O arquivo `.svault` é criado com o header e o payload criptografado.

### Fluxo de desbloqueio

1. O sistema recupera o header do arquivo.
2. A Master Password é utilizada novamente no Argon2id.
3. A KEK é derivada utilizando o salt armazenado.
4. A KEK descriptografa a DEK.
5. A DEK é utilizada para descriptografar o payload.
6. Os dados são reconstruídos em objetos Python para utilização durante a sessão.

---

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Argon2id | Derivação de chaves |
| AES-256-GCM | Criptografia autenticada |
| Cryptography | Implementação criptográfica |
| SQLite | Não utilizado na versão atual |
| Dataclasses | Modelagem das estruturas de dados |
| JSON | Serialização do payload antes da criptografia |
| POO | Organização da aplicação |

---

## Estrutura do projeto

```text
JonCrypt/
│
├── core/
│   ├── application_manager.py
│   ├── credential_manager.py
│   ├── validation_maneger.py
│   └── vault_maneger.py
│
├── crypto/
│   ├── cryptation.py
│   ├── dek.py
│   └── kdf.py
│
├── model/
│   ├── errors.py
│   └── models.py
│
├── storage/
│   ├── svault_format.py
│   ├── svault_payload.py
│   └── svault_repository.py
│
├── ui/
│   └── consolemenu.py
│
├── data/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/LittlePepe/JonLook.git
cd JonLook
```

### 2. Criar ambiente virtual

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Linux / WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

A interface também utiliza a biblioteca `art` para renderização do banner. Caso ela ainda não esteja no arquivo de dependências:

```bash
pip install art
```

### 4. Executar

```bash
python main.py
```

Na primeira execução, o sistema solicitará uma Master Password e criará o cofre automaticamente.

Nas próximas execuções, a mesma chave será necessária para desbloquear o arquivo existente.

---

## Conceitos estudados

Durante o desenvolvimento do JonCrypt, são explorados conceitos de desenvolvimento e segurança:

- Derivação de chaves criptográficas (KDF).
- Argon2id e resistência a ataques de força bruta.
- Criptografia simétrica autenticada.
- AES-GCM e gerenciamento de nonces.
- Hierarquia e separação de chaves (KEK e DEK).
- Salt e parâmetros de derivação.
- Serialização e desserialização de dados.
- Persistência de dados criptografados.
- Programação Orientada a Objetos.
- Separação de responsabilidades.
- Injeção de dependências.
- Padrão Repository.
- Manipulação de arquivos e escrita atômica.
- Organização modular de aplicações Python.

---

**JonCrypt — Explorando criptografia aplicada, gerenciamento de chaves e desenvolvimento seguro com Python.**
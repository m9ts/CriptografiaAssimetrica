# Assinatura digital utilizando criptografia assimétrica

## Requisitos

- Python 3.14 ou superior
- Biblioteca `cryptography`

## Instalação

Todos os comandos abaixo devem ser executados na **pasta raiz do projeto** (a pasta que contém
`src/` e este README), não dentro de `src/`.

### 1. Conferir o Python

```powershell
python --version
```

Deve aparecer `Python 3.14.x` ou superior. No Windows, se aparecer erro de "caminho especificado"
ou abrir a Microsoft Store, desative os atalhos em *Configurações > Aplicativos > Configurações
avançadas de aplicativos > Aliases de execução de aplicativo* (`python.exe` e `python3.exe`) e
instale o Python pelo site python.org, marcando **"Add Python to PATH"**.

### 2. Criar e ativar o ambiente virtual

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Com o ambiente ativo, o terminal mostra `(.venv)` no início da linha.
Se o PowerShell bloquear a ativação ("execução de scripts desabilitada"), rode uma vez
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, confirme e ative de novo.

### 3. Instalar a dependência

```powershell
python -m pip install --upgrade pip
pip install cryptography
```

## Como executar

As chaves (`chave_privada.pem` e `chave_publica.pem`) são criadas na pasta onde o comando é
executado. O documento a ser assinado (ex.: `documento.txt`) também precisa estar nessa pasta,
ou deve ser informado com o caminho (ex.: `src/documento.txt`).

### a) Gerar chaves

```powershell
python src/main.py gerar-chaves
```

Saída: `Chaves pública e privada criadas com sucesso`

### b) Assinar documento

```powershell
python src/main.py assinar documento.txt assinatura.sig
```

Saída: `Assinatura gerada com sucesso para documento.txt: assinatura.sig`

### c) Verificar assinatura

```powershell
python src/main.py verificar documento.txt assinatura.sig
```

Saída: `Assinatura Válida para documento.txt` ou `Assinatura Inválida para documento.txt`

### Teste de adulteração

1. Gere as chaves e assine o `documento.txt` (passos a e b).
2. Verifique: a assinatura é **Válida**.
3. Altere qualquer caractere do `documento.txt` e salve.
4. Verifique de novo: a assinatura passa a ser **Inválida**.
5. Desfaça a alteração: a assinatura volta a ser **Válida**.

## Como funciona

1. **Gerar chaves:** cria um par RSA de 2048 bits. A chave privada fica com quem assina;
   a chave pública pode ser distribuída para qualquer um que queira verificar.
2. **Assinar:** calcula o hash SHA-256 do documento e produz a assinatura com a chave privada
   (padding PSS).
3. **Verificar:** recalcula o hash do documento recebido e usa a chave pública para checar se a
   assinatura corresponde a ele. Se um único byte do documento mudar, o hash muda e a
   verificação falha.

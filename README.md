# Assinatura digital utilizando criptografia assimétrica



## Requisitos

- Python 3.14 ou superior
- Biblioteca `cryptography`

Instalação da dependência (escolha uma):

```bash
uv sync
# ou
pip install cryptography
```

## Como executar

Rode os comandos a partir da pasta raiz do projeto. As chaves (`chave_privada.pem` e
`chave_publica.pem`) são criadas na pasta onde o comando é executado.

**Importante:** o documento a ser assinado (ex.: `documento.txt`) precisa estar na pasta onde
o comando é executado, ou deve ser informado com o caminho completo
(ex.: `python src/main.py assinar src/documento.txt assinatura.sig`).

### a) Gerar chaves

```bash
python src/main.py gerar-chaves
```

Saída: `Chaves pública e privada criadas com sucesso`

### b) Assinar documento

```bash
python src/main.py assinar documento.txt assinatura.sig
```

Saída: `Assinatura gerada com sucesso para documento.txt: assinatura.sig`

### c) Verificar assinatura

```bash
python src/main.py verificar documento.txt assinatura.sig
```

Saída: `Assinatura Válida para documento.txt` ou `Assinatura Inválida para documento.txt`

## Como funciona

1. **Gerar chaves:** cria um par RSA de 2048 bits. A chave privada fica com quem assina;
   a chave pública pode ser distribuída para qualquer um que queira verificar.
2. **Assinar:** calcula o hash SHA-256 do documento e produz a assinatura com a chave privada.
3. **Verificar:** recalcula o hash do documento recebido e usa a chave pública para checar se a
   assinatura corresponde a ele. Se um único byte do documento mudar, o hash muda e a
   verificação falha.

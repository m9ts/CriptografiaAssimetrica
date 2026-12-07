import sys
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature

PRIVADA, PUBLICA = Path("chave_privada.pem"), Path("chave_publica.pem")
HASH = hashes.SHA256()
PADDING = padding.PSS(mgf=padding.MGF1(HASH), salt_length=padding.PSS.MAX_LENGTH)

def gerar_chaves():
    privada = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    publica = privada.public_key()  # a pública é derivada da privada

    PRIVADA.write_bytes(privada.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption()))
    PUBLICA.write_bytes(publica.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo))
    print("Chaves pública e privada criadas com sucesso")


def assinar(documento, arquivo_sig):
    privada = serialization.load_pem_private_key(PRIVADA.read_bytes(), password=None)

    # sign() calcula o SHA-256 do documento e assina esse hash com a chave privada
    assinatura = privada.sign(Path(documento).read_bytes(), PADDING, HASH)
    Path(arquivo_sig).write_bytes(assinatura)
    print(f"Assinatura gerada com sucesso para {documento}: {arquivo_sig}")

def verificar(documento, arquivo_sig):
    publica = serialization.load_pem_public_key(PUBLICA.read_bytes())
    try:
        # verify() recalcula o hash do documento e confere com a assinatura
        publica.verify(Path(arquivo_sig).read_bytes(), Path(documento).read_bytes(), PADDING, HASH)
        print(f"Assinatura válida para {documento}")
    except InvalidSignature:
        print(f"Assinatura inválida para {documento}")


def main():
    args = sys.argv[1:]  # ignora o nome do script
    if args == ["gerar-chaves"]:
        gerar_chaves()
    elif len(args) == 3 and args[0] == "assinar":
        assinar(args[1], args[2])
    elif len(args) == 3 and args[0] == "verificar":
        verificar(args[1], args[2])
    else:
        print("Uso:\n"
              "  python main.py gerar-chaves\n"
              "  python main.py assinar documento.txt assinatura.sig\n"
              "  python main.py verificar documento.txt assinatura.sig")


if __name__ == "__main__":
    main()

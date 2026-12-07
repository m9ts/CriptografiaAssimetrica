import hashlib

print(hashlib.sha256(b'Me chamo Mateus e tenho 21 anos').hexdigest())
print(hashlib.sha256(b'Me chamo Mateus e tenho 20 anos').hexdigest())
import random
import hashlib

secret = "password"

commitment = hashlib.sha256(secret.encode()).hexdigest()

challenge = random.randint(0,1)

if challenge==0:
    response = secret
else:
    response = commitment

if challenge == 0:
    hash_check = hashlib.sha256(response.encode()).hexdigest()
    print(f"hash check {hash_check}")
    assert hash_check==commitment
else:
    print(f"else response {response}")
    print(f"commitment {commitment}")
    assert response == commitment

print("proof verified")
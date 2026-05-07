def hash_josue_bolenge(message):
    hash_value = 5381

    for char in message:
        hash_value = ((hash_value << 5) + hash_value) + ord(char)

    secret_name = "JOSUEBOLENGE"

    for char in secret_name:
        hash_value ^= ord(char)

    return hex(hash_value & 0xFFFFFFFF)


if __name__ == "__main__":
    texte = input("Entrez un texte : ")
    resultat = hash_josue_bolenge(texte)

    print("Hash :", resultat)

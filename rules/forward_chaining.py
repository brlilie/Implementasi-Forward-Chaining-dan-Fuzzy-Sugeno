def forward_chaining(jenis_kelamin, umur, berat):

    fakta = {
        "jk": jenis_kelamin.lower(),
        "umur": umur,
        "berat": berat
    }

    # RULE BASE
    if fakta["jk"] == "laki-laki" and fakta["umur"] >= 18:
        return "rumus_laki"

    if fakta["jk"] == "perempuan" and fakta["umur"] >= 18:
        return "rumus_perempuan"

    # Default (aman)
    return "rumus_laki"

# Introducao ao Tok IA
# Este script demonstra conceitos basicos de IA


def saudar(nome):
    """Retorna uma saudacao personalizada."""
    return f"Olá, {nome}! Bem-vindo ao Tok IA."


def calcular_media(valores):
    """Calcula a media aritmetica de uma lista de valores."""
    if not valores:
        return 0
    return sum(valores) / len(valores)


if __name__ == "__main__":
    print(saudar("Mundo"))

    notas = [8.5, 9.0, 7.5, 10.0]
    media = calcular_media(notas)
    print(f"Media das notas: {media:.2f}")

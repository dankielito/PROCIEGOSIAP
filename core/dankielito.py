import random

def obtener_frase_diaria():
    """Devuelve una frase motivacional creativa y aleatoria para el dashboard."""
    frases = [
        "¡Con todo el flow! Cada palabra que aprendes es un nivel más superado.",
        "La constancia es tu mejor skill. ¡No rompas la racha!",
        "Sangre fría y mente clara. ¡A conquistar el inglés hoy!",
        "A paso firme. Hoy dominamos un nuevo escenario, ¿listo?",
        "Sin atajos, solo progreso real. ¡Tú marcas el ritmo!"
    ]
    return random.choice(frases)
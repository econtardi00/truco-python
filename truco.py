import random

class Carta:
    VALORES = ['4', '5', '6', '7', 'Q', 'J', 'K', 'A', '2', '3']
    NAIPES = ['♦️', '♠️', '♥️', '♣️']

    def __init__(self, valor, naipe):
        self.valor = valor
        self.naipe = naipe

    def __repr__(self) -> str:
        return f'{self.valor} {self.naipe}'

    @property
    def forca(self):
        return self.VALORES.index(self.valor)

    @property
    def forca_naipe(self):
        return self.NAIPES.index(self.naipe)

    @property
    def valor_manilha(self):
        proximo_indice = (self.forca + 1) % len(self.VALORES)
        return self.VALORES[proximo_indice]

    def poder(self, vira):
        if self.valor == vira.valor_manilha:
            return 100 + self.forca_naipe

        return self.forca

class Baralho:
    def __init__(self):
        self.cartas = [Carta(v, n) for v in Carta.VALORES for n in Carta.NAIPES]

    def embaralhar(self):
        random.shuffle(self.cartas)

    def distribuir(self):
        mao_jogador = []

        for _ in range(3):
            carta_retirada = self.cartas.pop()
            mao_jogador.append(carta_retirada)

        return mao_jogador

    def virar_carta(self):
        vira = self.cartas.pop()

        return vira


class Jogador:
    def __init__(self):
        self.mao = []

    def receber_mao(self, cartas):
        self.mao = cartas

    def jogar_carta(self, carta_escolhida):
        if not (1 <= carta_escolhida <= len(self.mao)):
            raise IndexError(f'Digite um índice de 1 a {len(self.mao)}')
        
        return self.mao.pop(carta_escolhida - 1)


class Bot(Jogador):
    def jogar_carta(self, carta_escolhida=None):
        indice_aleatorio = random.randrange(len(self.mao))
        return self.mao.pop(indice_aleatorio)


class Condicoes:
    def __init__(self):
        self.resultados_vazas = [] 
        self.quem_comeca = 'Jogador'

    def registrar_rodada(self, vira, carta_jogador, carta_bot):
        poder_jogador = carta_jogador.poder(vira)
        poder_bot = carta_bot.poder(vira)

        if poder_jogador > poder_bot:
            self.resultados_vazas.append('Jogador')
            self.quem_comeca = 'Jogador'
            return 'Você venceu a rodada!'
        
        elif poder_jogador < poder_bot:
            self.resultados_vazas.append('Bot')
            self.quem_comeca = 'Bot'
            return 'Oponente venceu a rodada!'
        
        else:
            self.resultados_vazas.append('Empate')
            return 'Empate'

    def registrar_vencedor_mao(self):
        vazas = self.resultados_vazas

        if len(vazas) >= 2:
            if vazas[0] == 'Jogador' and vazas[1] == 'Jogador':
                return 'Jogador'
            if vazas[0] == 'Bot' and vazas[1] == 'Bot':
                return 'Bot'
            
            if vazas[0] == 'Empate' and vazas[1] != 'Empate':
                return vazas[1]
            if vazas[0] != 'Empate' and vazas[1] == 'Empate':
                return vazas[0]

        if len(vazas) == 3:
            if vazas[2] != 'Empate':
                return vazas[2]
            if vazas[0] != 'Empate':
                return vazas[0]
            return 'Empate'
        
        return None


# ==========================================
# FUNÇÕES DE INTERFACE
# ==========================================


def exibir_mao(mao):
    cartas_formatadas = [f"{i} - {carta}" for i, carta in enumerate(mao, start=1)]
    print('Sua mão:'," | ".join(cartas_formatadas))

def pedir_carta_usuario(jogador):
    while True:
        exibir_mao(jogador.mao)
        try:
            escolha = int(input('Digite o índice da carta para jogar: '))
            carta_escolhida = jogador.jogar_carta(escolha)
            break

        except ValueError:
            print('Entrada inválida! Digite apenas números inteiros.\n')
        except IndexError as erro:
            print(f'{erro}\n')

    return carta_escolhida

from truco import Jogador, Baralho, Bot, Condicoes, pedir_carta_usuario

def iniciar_jogo():
    jogador = Jogador()
    baralho = Baralho()
    bot = Bot()
    condicoes = Condicoes()

    baralho.embaralhar()


    jogador.receber_mao(baralho.distribuir())
    bot.receber_mao(baralho.distribuir())

    vira = baralho.virar_carta()
    print(f'Vira: {vira}\n')


    while jogador.mao:
        carta_jogador = pedir_carta_usuario(jogador)      
        print(f'Você jogou: {carta_jogador}.\n')

        carta_bot = bot.jogar_carta()
        print(f'O oponente jogou: {carta_bot}\n')

        rodada = condicoes.registrar_rodada(vira, carta_jogador, carta_bot)
        print(f'{rodada}\n')

        vencedor_mao = condicoes.registrar_vencedor_mao()

        if vencedor_mao:
            print(f'Vencedor da mão: {vencedor_mao}')
            break

if __name__ == '__main__':
    iniciar_jogo()
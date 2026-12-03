from truco import Jogador, Baralho, Bot, Condicoes, pedir_carta_usuario

def iniciar_jogo():
    jogador = Jogador()
    baralho = Baralho()
    bot = Bot()
    condicoes = Condicoes()

    baralho.embaralhar()


    jogador.receber_mao(baralho.distribuir())
    bot.receber_mao(baralho.distribuir())


    #=============================
    # Inicío
    #=============================

    vira = baralho.virar_carta()
    print(f'Vira: {vira}\n')

    while jogador.mao:
        if condicoes.quem_comeca == 'Jogador':          
            carta_jogador = pedir_carta_usuario(jogador)      
            print(f'Você jogou: {carta_jogador}.\n')

            carta_bot = bot.jogar_carta()
            print(f'O oponente jogou: {carta_bot}\n')

        else:
            carta_bot = bot.jogar_carta()
            print(f'O oponente jogou: {carta_bot}\n')

            carta_jogador = pedir_carta_usuario(jogador)      
            print(f'Você jogou: {carta_jogador}.\n')
            
        vaza = condicoes.registrar_rodada(vira, carta_jogador, carta_bot)
        print(f'{vaza}\n')

        vencedor_mao = condicoes.registrar_vencedor_mao()

        if vencedor_mao is not None:
            if vencedor_mao == 'Empate':
                print('A mão terminou empatada! Ninguém pontuou.')
            else:
                print(f'Vencedor da mão: {vencedor_mao}')
            break

if __name__ == '__main__':
    iniciar_jogo()
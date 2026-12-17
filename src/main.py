
import pygame
import random
import math

# =================================
# INICIALIZAÇÃO
# =================================

pygame.init()

LARGURA = 400
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Bird")

relogio = pygame.time.Clock()

# =================================
# CORES
# =================================

AZUL = (135, 206, 250)
AZUL_ESCURO = (40, 100, 170)
VERDE = (30, 180, 70)
VERDE_ESCURO = (20, 130, 50)
AMARELO = (255, 220, 40)
LARANJA = (255, 140, 0)
BRANCO = (255, 255, 255)
PRETO = (30, 30, 30)
VERMELHO = (220, 50, 50)

# =================================
# FONTES
# =================================

fonte_titulo = pygame.font.SysFont("arial", 42, bold=True)
fonte = pygame.font.SysFont("arial", 30, bold=True)
fonte_menor = pygame.font.SysFont("arial", 19)

# =================================
# CONFIGURAÇÕES
# =================================

GRAVIDADE = 0.5
TAMANHO_PASSARO = 15

ESPACO_CANOS = 180
LARGURA_CANOS = 60

VELOCIDADE_CANO = 3
ALTURA_PULO = -8


tela_atual = "menu"

# =================================
# BOTÃO
# =================================

botao_jogar = pygame.Rect(100, 360, 200, 60)

# =================================
# NUVENS
# =================================

nuvens = [
    [60, 100],
    [290, 160],
    [180, 60]
]


def desenhar_nuvem(x, y):

    pygame.draw.circle(tela, BRANCO, (x, y), 20)
    pygame.draw.circle(tela, BRANCO, (x + 20, y - 10), 25)
    pygame.draw.circle(tela, BRANCO, (x + 40, y), 20)


# =================================
# REINICIAR JOGO
# =================================

def reiniciar_jogo():

    return {
        "passaro_y": ALTURA // 2,
        "velocidade": 0,
        "cano_x": LARGURA,
        "cano_altura": random.randint(120, 350),
        "pontos": 0,
        "ja_contou": False
    }


jogo = reiniciar_jogo()

# =================================
# DESENHAR PASSARINHO
# =================================

def desenhar_passaro(x, y):

    pygame.draw.circle(
        tela, AMARELO,
        (x, int(y)), TAMANHO_PASSARO
    )

    # Asa
    pygame.draw.ellipse(
        tela, LARANJA,
        (x - 12, int(y) - 5, 15, 10)
    )

    # Olho
    pygame.draw.circle(
        tela, BRANCO,
        (x + 7, int(y) - 6), 5
    )

    pygame.draw.circle(
        tela, PRETO,
        (x + 9, int(y) - 6), 2
    )

    # Bico
    pygame.draw.polygon(
        tela, LARANJA,
        [
            (x + 13, int(y)),
            (x + 23, int(y) + 3),
            (x + 13, int(y) + 6)
        ]
    )


# =================================
# DESENHAR CENÁRIO
# =================================

def desenhar_fundo():

    tela.fill(AZUL)

    for x, y in nuvens:
        desenhar_nuvem(x, y)


# =================================
# MENU INICIAL
# =================================

def desenhar_menu():

    desenhar_fundo()

    titulo = fonte_titulo.render(
        "FLAPPY BIRD", True, BRANCO
    )

    tela.blit(titulo, (65, 175))

    subtitulo = fonte_menor.render(
        "Desvie dos canos e faça pontos!",
        True, AZUL_ESCURO
    )

    tela.blit(subtitulo, (53, 235))

    # Passarinho animado
    movimento = math.sin(pygame.time.get_ticks() / 250) * 10

    desenhar_passaro(200, 300 + movimento)

    # Botão
    pygame.draw.rect(
        tela, VERDE,
        botao_jogar,
        border_radius=15
    )

    pygame.draw.rect(
        tela, VERDE_ESCURO,
        botao_jogar,
        width=3,
        border_radius=15
    )

    texto = fonte.render("JOGAR", True, BRANCO)

    tela.blit(
        texto,
        (botao_jogar.centerx - texto.get_width() // 2,
         botao_jogar.centery - texto.get_height() // 2)
    )

    instrucoes = fonte_menor.render(
        "Use ESPAÇO para voar", True, PRETO
    )

    tela.blit(instrucoes, (110, 455))


# =================================
# PARTIDA
# =================================

def desenhar_jogo():

    global tela_atual

    desenhar_fundo()

    # Movimento do passarinho
    jogo["velocidade"] += GRAVIDADE
    jogo["passaro_y"] += jogo["velocidade"]

    # Movimento dos canos
    jogo["cano_x"] -= VELOCIDADE_CANO

    if jogo["cano_x"] + LARGURA_CANOS < 0:

        jogo["cano_x"] = LARGURA

        jogo["cano_altura"] = random.randint(120, 350)

        jogo["ja_contou"] = False

    # Cano superior
    pygame.draw.rect(
        tela, VERDE,
        (
            jogo["cano_x"],
            0,
            LARGURA_CANOS,
            jogo["cano_altura"]
        )
    )

    # Cano inferior
    pygame.draw.rect(
        tela, VERDE,
        (
            jogo["cano_x"],
            jogo["cano_altura"] + ESPACO_CANOS,
            LARGURA_CANOS,
            ALTURA - jogo["cano_altura"] - ESPACO_CANOS
        )
    )

    # Desenhar passarinho
    desenhar_passaro(50, jogo["passaro_y"])

    # Colisão horizontal
    horizontal = (
        50 + TAMANHO_PASSARO > jogo["cano_x"]
        and
        50 - TAMANHO_PASSARO < jogo["cano_x"] + LARGURA_CANOS
    )

    # Colisão vertical
    vertical = (
        jogo["passaro_y"] - TAMANHO_PASSARO < jogo["cano_altura"]
        or
        jogo["passaro_y"] + TAMANHO_PASSARO >
        jogo["cano_altura"] + ESPACO_CANOS
    )

    bateu_cano = horizontal and vertical

    saiu_tela = (
        jogo["passaro_y"] - TAMANHO_PASSARO < 0
        or
        jogo["passaro_y"] + TAMANHO_PASSARO > ALTURA
    )

    # Verificar derrota
    if bateu_cano or saiu_tela:

        tela_atual = "game_over"

    # Pontuação
    if (
        jogo["cano_x"] + LARGURA_CANOS < 50
        and not jogo["ja_contou"]
    ):

        jogo["pontos"] += 1
        jogo["ja_contou"] = True

    # Mostrar pontos
    texto = fonte.render(
        f"Pontos: {jogo['pontos']}",
        True,
        BRANCO
    )

    tela.blit(texto, (10, 10))


# =================================
# GAME OVER
# =================================

def desenhar_game_over():

    desenhar_fundo()

    pygame.draw.rect(
        tela,
        BRANCO,
        (35, 180, 330, 260),
        border_radius=20
    )

    titulo = fonte_titulo.render(
        "GAME OVER", True, VERMELHO
    )

    tela.blit(titulo, (75, 215))

    pontos = fonte.render(
        f"Pontos: {jogo['pontos']}",
        True, PRETO
    )

    tela.blit(pontos, (115, 285))

    reiniciar = fonte_menor.render(
        "APERTE R PARA JOGAR NOVAMENTE",
        True, VERDE_ESCURO
    )

    tela.blit(reiniciar, (48, 350))

    sair = fonte_menor.render(
        "ESC PARA SAIR",
        True, PRETO
    )

    tela.blit(sair, (145, 390))


# =================================
# LOOP PRINCIPAL
# =================================

rodando = True

while rodando:

    relogio.tick(60)

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            rodando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:

                rodando = False

            if tela_atual == "menu":

                if evento.key == pygame.K_SPACE:

                    jogo = reiniciar_jogo()
                    tela_atual = "jogando"

            elif tela_atual == "jogando":

                if evento.key == pygame.K_SPACE:

                    jogo["velocidade"] = ALTURA_PULO

            elif tela_atual == "game_over":

                if evento.key == pygame.K_r:

                    jogo = reiniciar_jogo()
                    tela_atual = "jogando"

        # Clique do mouse no botão
        if evento.type == pygame.MOUSEBUTTONDOWN:

            if tela_atual == "menu":

                if botao_jogar.collidepoint(evento.pos):

                    jogo = reiniciar_jogo()
                    tela_atual = "jogando"

    # Desenhar telas
    if tela_atual == "menu":

        desenhar_menu()

    elif tela_atual == "jogando":

        desenhar_jogo()

    elif tela_atual == "game_over":

        desenhar_game_over()

    pygame.display.flip()

pygame.quit()

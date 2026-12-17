# Infoweb - ILP - 2026 - Projeto do jogo eletrônico

## Informações gerais

- **Público-alvo**: alunos da disciplina de **Introdução à Lógica e Programação (ILP)** do curso de [Infoweb](https://diatinf.ifrn.edu.br/cursos/tecnico-em-informatica-para-internet/) na [DIATINF](https://diatinf.ifrn.edu.br/) no [CNAT-IFRN](https://portal.ifrn.edu.br/campus/natalcentral/).
- **Professor**: [L. A. Minora](https://github.com/leonardo-minora/).
- **Objetivo**:
  1. Praticar todos os elementos da disciplina na construção de um jogo eletrônico.

---

## Flappy Bird 🐦

### Resumo do jogo

Flappy Bird é um jogo eletrônico no qual o jogador controla um passarinho que precisa atravessar obstáculos formados por canos verdes. O personagem se movimenta verticalmente de acordo com a gravidade e com os impulsos provocados pelo jogador. O objetivo é conseguir passar pelo maior número possível de obstáculos sem colidir com eles.

O jogo pertence ao gênero arcade, caracterizado por partidas rápidas e desafios que exigem atenção e precisão. Sua proposta é testar a habilidade e o tempo de reação do jogador, utilizando uma mecânica simples: controlar o voo de um passarinho em um cenário com obstáculos que aparecem continuamente.

O jogador ganha pontos ao ultrapassar os canos sem colidir. A partida termina quando o passarinho toca em algum obstáculo ou ultrapassa os limites superior ou inferior da tela. Após o Game Over, o jogador pode iniciar uma nova partida.

### Design do jogo

O jogo possui uma interface simples e colorida, composta por três telas principais: menu inicial, tela da partida e tela de Game Over. O menu apresenta o título, um passarinho animado, um botão para iniciar e as instruções básicas. Durante a partida, são exibidos o personagem, os obstáculos e a pontuação. Na tela final, são apresentados o resultado e a opção de reiniciar.

Os elementos visuais foram desenvolvidos diretamente no código utilizando as ferramentas de desenho do Pygame. O passarinho, as nuvens, os canos, os botões e os demais elementos gráficos foram construídos por meio de formas geométricas, sem utilização de imagens externas.

A jogabilidade consiste em controlar o passarinho utilizando a tecla **ESPAÇO**. Ao pressioná-la, o personagem recebe um impulso para cima, enquanto a gravidade provoca sua descida continuamente. Os canos se movimentam da direita para a esquerda, aparecendo em diferentes alturas. O jogador precisa controlar o voo para atravessar os espaços entre os obstáculos e acumular pontos.

A engine utilizada foi a biblioteca [Pygame](https://www.pygame.org/), desenvolvida para a criação de jogos utilizando a linguagem Python. Ela foi escolhida por permitir trabalhar com elementos gráficos, animações, eventos do teclado e mouse, movimentação de personagens, colisões e controle do tempo de execução do jogo.

### Demo do jogo

**Vídeo do jogo:** 

[Assistir ao vídeo do jogo](./Flappy%20Bird.mp4)

**Como fazer para jogar?**

1. Execute o arquivo `main.py` para iniciar o jogo.
2. Na tela inicial, clique no botão **JOGAR** ou pressione a tecla **ESPAÇO**.
3. Durante a partida, pressione **ESPAÇO** para fazer o passarinho voar.
4. Desvie dos canos verdes para continuar jogando e acumular pontos.
5. Evite colidir com os obstáculos ou ultrapassar os limites da tela.
6. Quando aparecer a tela de Game Over, pressione **R** para iniciar uma nova partida.
7. Para sair do jogo, pressione **ESC**.

---

## Equipe

- **Analy Souza de Lima** — [Link do GitHub](INSERIR_LINK_DO_GITHUB)

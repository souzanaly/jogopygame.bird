Infoweb - ILP - 2026 - Projeto do Jogo Eletrônico
Informações gerais
Professor: L. A. Minora.
Objetivo: Praticar os conteúdos estudados na disciplina por meio do desenvolvimento de um jogo eletrônico.
Flappy Bird 🐦
Resumo do jogo

O Flappy Bird é um jogo eletrônico em que o jogador controla um passarinho que precisa voar entre obstáculos representados por canos verdes. O objetivo é conseguir atravessar a maior quantidade possível de obstáculos sem colidir com eles ou sair dos limites da tela. A cada obstáculo ultrapassado, o jogador recebe um ponto, buscando alcançar a maior pontuação possível.

O jogo é do gênero arcade, com elementos de habilidade e reflexo. Sua principal metáfora é o voo de um pássaro que precisa desviar de obstáculos durante seu percurso. O jogador controla a altura do passarinho por meio de comandos de teclado, simulando o movimento de bater as asas para permanecer no ar.

O jogador ganha pontos sempre que consegue ultrapassar um conjunto de canos sem colidir. Por outro lado, perde quando o passarinho encosta nos canos ou ultrapassa os limites da tela, encerrando a partida e exibindo a tela de Game Over.

Design do jogo
Referências visuais e telas

O jogo possui três telas principais:

Menu inicial: apresenta o título do jogo, o personagem animado, uma breve instrução e o botão JOGAR.
Tela de partida: apresenta o passarinho, os obstáculos, o cenário e a pontuação atual.
Tela de Game Over: apresenta a mensagem de fim de jogo, a pontuação alcançada e as instruções para reiniciar ou sair.
Elementos audiovisuais

Os elementos visuais do jogo foram desenvolvidos diretamente no código utilizando as ferramentas gráficas da biblioteca Pygame.

O passarinho foi construído com formas geométricas, como círculos, elipses e polígonos. Os canos são representados por retângulos verdes, enquanto o cenário possui um fundo azul e nuvens brancas desenhadas com círculos.

As cores, personagens e elementos gráficos foram definidos no próprio código, sem a utilização de sprites externos ou imagens baixadas da internet.

Jogabilidade

A jogabilidade consiste em controlar um passarinho que permanece em movimento vertical devido à ação da gravidade.

O jogador deve pressionar a tecla ESPAÇO para fazer o personagem subir e evitar que ele caia ou colida com os canos. Os obstáculos se movimentam horizontalmente da direita para a esquerda, criando o desafio de atravessar os espaços entre eles.

A cada obstáculo ultrapassado, um ponto é adicionado à pontuação. Quando ocorre uma colisão ou o personagem sai dos limites da tela, a partida termina.

O jogo possui um menu inicial com botão para começar, uma tela de Game Over e a possibilidade de reiniciar a partida utilizando a tecla R.

Engine utilizada

A engine utilizada no desenvolvimento foi a Pygame, uma biblioteca da linguagem Python voltada para a criação de jogos eletrônicos.

A escolha da Pygame ocorreu por sua facilidade de utilização e por permitir trabalhar com elementos importantes da programação, como estruturas condicionais, funções, variáveis, laços de repetição, eventos, colisões e movimentação de objetos.

Além disso, a biblioteca permite desenvolver jogos em duas dimensões (2D), sendo adequada para a proposta do projeto e para a aplicação dos conhecimentos adquiridos na disciplina de Introdução à Lógica e Programação.

Demo do jogo
Vídeo do jogo

[INSERIR LINK DO VÍDEO DEMONSTRATIVO]

Como jogar?
Execute o arquivo main.py utilizando Python.
No menu inicial, clique no botão JOGAR ou pressione ESPAÇO.
Durante a partida, pressione ESPAÇO para fazer o passarinho voar.
Desvie dos canos e tente conseguir a maior pontuação possível.
Caso perca, pressione R para iniciar uma nova partida.
Para sair do jogo, pressione ESC.

Requisito: É necessário ter Python instalado e a biblioteca Pygame configurada.

Para instalar a biblioteca, utilize o comando:

bash
pip install pygame


Para executar o jogo:

bash
python main.py

Equipe

[INSERIR NOME DOS INTEGRANTES]

Integrante 1: [Nome completo] — [Link do GitHub]
Integrante 2: [Nome completo] — [Link do GitHub]
Integrante 3: [Nome completo] — [Link do GitHub]
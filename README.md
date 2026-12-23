# Jogo da Velha (Tic-Tac-Toe)

Projeto final desenvolvido para a disciplina de **Algoritmos** do 1º período do curso de **Engenharia da Computação** no **IFPB**. O objetivo foi aplicar os fundamentos da lógica de programação criando uma versão funcional e interativa do clássico Jogo da Velha diretamente no terminal.

---

##  Funcionalidades

* **Modo Multiplayer Local (PvP):** Dois jogadores (P1 e P2) escolhem seus respectivos símbolos (`X` ou `O`) antes de iniciar a partida, com validação para evitar caracteres inválidos ou duplicados.
* **Sistema de Coordenadas Flexível:** Tabuleiro mapeado por colunas (`A`, `B`, `C`) e linhas (`1`, `2`, `3`). O jogador pode digitar a jogada em qualquer ordem (ex: `A1` ou `1A`, em maiúsculo ou minúsculo).
* **Placar Acumulativo:** Exibe e atualiza continuamente a pontuação de vitórias do **Player X** e do **Player O** no topo do tabuleiro.
* **Verificação Automática de Resultado:** Checa todas as possibilidades de vitória (horizontais, verticais e diagonais) a cada turno e detecta empate após 9 jogadas.
* **Sistema de Revanche:** Ao final de cada rodada, permite iniciar uma nova partida limpando o tabuleiro e mantendo o placar atual.

---

##  Tecnologias Utilizadas

* **Linguagem:** Python 3.x
* **Bibliotecas:** Nenhuma biblioteca externa (desenvolvido 100% com recursos nativos da linguagem).

---

##  Conceitos de Algoritmos Aplicados

* **Manipulação de Listas:** Uso de três listas (`linha1`, `linha2`, `linha3`) para armazenar e atualizar o estado de cada linha do tabuleiro.
* **Modularização com Funções:** Separação de responsabilidades em funções dedicadas:
  * `tabuleiro()`: Renderiza o placar e a grade visual no console.
  * `jogada_valida()`: Verifica se os caracteres digitados pertencem às coordenadas permitidas (`ABC123`).
  * `condicao_vitoria()`: Avalia todas as combinações vencedoras possíveis.
* **Estruturas de Repetição e Controle:** Uso de laços `while True` aninhados para gerenciar o fluxo das partidas, validação de entradas e alternância de turnos (`quemjoga % 2`).
* **Tratamento de Strings:** Uso de `.upper()` e conversão em lista (`list()`) para padronizar e interpretar as entradas dos jogadores.

---

##  Como Executar o Projeto

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone este repositório:
   ```bash
   git clone hhttps://github.com/antonio-neto0/projeto-final-primerio-periodo.git
   ```
3. Acesse a pasta do projeto:
   ```bash
   cd projeto-final-primerio-periodo
   ```
4. Execute o arquivo principal:
   ```bash
   python projeto_final_p1.py
   ```


---

##  Demonstração

```text
Player X   |   Player O
    1            0
   A  B   C
1  X |   | O
 ---+---+---
2    | X |   
 ---+---+---
3    |   |   

Jogada: C3
```

---

##  Autor

Desenvolvido por **Antonio Joao da Silva Neto**  
Estudante de Engenharia da Computação — IFPB  
[LinkedIn](www.linkedin.com/in/antonio-neto0) | [GitHub](https://github.com/antonio-neto0)
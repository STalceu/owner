# Medição da sala e da copa pelas fotos (fechada em 09/12)

Substitui tudo o que estava escrito antes sobre sala e copa. Cinco fotos do Alceu,
todas do Galaxy S25, tratadas como câmera calibrada (não medidas no olho):

| foto | data | lente | o que mostra |
|---|---|---|---|
| `94fa40d2` (P1) | 08/12 noite | ultra-wide 13 mm | a sala inteira olhando pro vão |
| `3408f1a0` (P2) | 08/12 noite | principal 23 mm | a copa vista da sala |
| `3386c998` (L09) | 26/11 18h | principal 23 mm | sala olhando pro vão, ventilador, escada |
| `6e3573c1` (L11) | 26/11 18h | principal 23 mm, em pé | **a sala vista da copa**: parede do fundo, janela e porta de entrada |
| `f25b5302` (L10) | 26/11 18h | ultra-wide, em pé | copa olhando pra cozinha (não calibrada, só leitura) |

## Método

1. Segmentos de reta da foto → três pontos de fuga → rotação da câmera por mínimos
   quadrados sobre todos os segmentos (erro ~0,5°).
2. Posição da câmera pela régua do vão sala ↔ copa (**1,85 × 2,08**).
3. Cada ponto medido é um raio da câmera cortando um plano conhecido (piso, parede).
4. Distância focal da câmera principal: **2650 px** em 4000 px de largura. Saiu de duas
   fontes que concordam: a geometria do sensor (5,4 mm de foco, 8,16 mm de largura) e o
   piso da foto L11, que só fica com peça quadrada (61,3 × 61,4 cm) nesse valor.

Conferências que fecharam sem eu forçar:

| conferência | resultado |
|---|---|
| parede da janela da sala, em 3 fotos independentes | X = 2,565 · 2,58 · 2,58 |
| linha da pintura, em 4 fotos | 1,555 a 1,57 m |
| ventilador da sala triangulado por 2 fotos | cai no centro do cômodo (erro de 4 cm entre os raios) |
| canto alto do fundo projetado na L11 | bate no vértice visível (2,88 m) |
| piso da L11 | peças de 61,3 × 61,4 cm (quadradas) |
| espelho dos 4 degraus | 0,18 · 0,16 · 0,17 · 0,17 m |

Precisão honesta: **±3%** na largura e nas alturas, e o mesmo ±3% no comprimento da sala
(profundidade depende direto do foco da lente).

## Planta medida

Origem na jamba esquerda do vão, face da sala. X cresce pra parede da janela;
Y cresce pra dentro da copa; Z é altura.

```
                     cozinha (porta dos fundos e janela na parede de lá)
        ┌───0,80───┬───────1,25────────┐  Y = +2,34
        │ passagem │   parede branca   │
   pedra│                              │ janela da copa (1,00 × 1,30, peitoril 0,98)
   2,22 │         COPA 2,05 × 2,22     │
        │         teto reto 2,97  mesa │
        └dente┐   ventilador      1,40×0,81
  ┌─────0,20──┘    vão 1,85 × 2,08     └────0,72────┐  Y = 0 (parede de 12 cm)
  │escada                                 interfone │
  │4 espelhos                                       │ janela 1,35 × 1,43
  │0,86 larg.          SALA                         │ (peitoril 0,985, verga 2,42)
  │                 3,30 × 3,65                     │
  │               ventilador no centro              │ 0,57 de parede
  │                                                 │ porta de entrada 0,71 × 2,01
  │                                                 │ 0,34 até o canto
  └─────────────────────────────────────────────────┘  Y = −3,65
 X = −0,72                                        X = +2,57
 teto 3,71                                        teto 2,88
```

### Sala

| | medida |
|---|---|
| Largura | **3,29 m** (X de −0,72 a +2,57) |
| Comprimento | **3,65 m** (faixa 3,55–3,70) |
| Área | ~12 m² |
| Teto | plano único inclinado: **3,71 m** na parede da escada → **2,88 m** na parede da janela (caimento de 25%) |
| Linha da pintura | **1,56 m** (terracota embaixo, creme em cima) |
| Rodapé | 7 cm, branco |
| Piso | porcelanato polido claro, peça de **61,4 cm**, assentado reto; mesma malha segue pra copa |
| Janela | na parede X = 2,57: de Y −2,03 a −0,68 (**1,35 de largura**), peitoril **0,985**, verga **2,42** (1,43 de altura). Correr em alumínio branco, grade losango por fora |
| Porta de entrada | **mesma parede da janela**: Y −3,31 a −2,60 (**0,71 com o marco**), altura **2,01**. Alumínio branco, dois vidros âmbar martelados com **grade de losango por fora**, almofada cega embaixo, puxador preto. **Abre pra dentro, com a dobradiça do lado da parede do fundo** |
| Entre janela e porta | 0,57 m de parede, com a **campainha** (aparelho branco de 8 × 19 cm, topo a 1,55 m) e uma tomada a 0,34 m |
| Parede do fundo | lisa, sem abertura. No canto da parede da escada tem o **teste de tinta verde**: do rodapé a ~1,12 m, ~1,30 m de largura, borda irregular (foto de 05/12) |
| Parede do vão | 0,12 de espessura; à direita do vão sobram 0,72 m, com o **interfone** (topo a 1,53 m) e o fio descendo até uma tomada a 0,30 m |
| Ventilador | no centro (X 0,90 · Y −1,87): haste preta de ~0,70 m, 4 pás de madeira, globo de vidro branco alongado de 2,27 a 2,45 m do piso |
| Móveis que estavam lá | sofá preto de tecido, 2 módulos (~2,10 × 1,05, estimado pela foto), embaixo da janela; estante baixa preta (~0,90 × 0,34 × 0,78, estimada) na parede da escada |

### Escada (no canto entre a parede do vão e a parede da escada)

| | medida |
|---|---|
| Espelhos | 4 de **17,25 cm** (pisos a 0,17 · 0,345 · 0,52; patamar a **0,69**) |
| Pisada | ~22 cm, com bocel de ~2,5 cm; pedra branca, espelho e lateral brancos |
| Largura | **0,86 m** |
| Primeiro espelho | a 5 cm da jamba do vão |
| Corrimão | tubo redondo branco de ~5,5 cm, de 1,50 m (na parede) a 1,03 m (ponta), sobre **3 balaústres quadrados** de ~4 cm, um por piso |
| Vão no alto | 0,67 de largura, verga a 2,67 m do piso da sala, **parede de 27 cm**; marco branco no fundo do requadro, folha abrindo pro corredor |
| Depois da porta | corredor amarelo-palha, piso bege em diagonal |

### Copa

| | medida |
|---|---|
| Profundidade | **2,22 m** (app AR do Alceu, parede de pedra) |
| Largura | **2,05 m** (faixa 2,00–2,10), da pedra até a parede da janela |
| Teto | reto, **2,97 m** (app AR) |
| Vão pra sala | **1,85 × 2,08**, rente à parede da janela, dente de ~0,20 do lado da pedra |
| Passagem da cozinha | **0,80 × ~2,04**, colada na pedra, sem porta, soleira de mármore branco |
| Parede branca ao lado | ~1,25 m, com espelho de 3 teclas a ~1,2 m |
| Janela | 1,00 de largura, centralizada, peitoril 0,98, verga 2,28 |
| Ventilador | a copa tem **ventilador de teto** próprio (4 pás de madeira, haste curta), não plafon |
| Cozinha, ao fundo | azulejo branco, bancada preta com gabinete branco, janela com grade e **porta dos fundos** (alumínio branco, vidro com grade em cima) na parede de lá |

### Câmeras das fotos (pra render "foto × 3D")

| foto | posição (X, Y, Z) | lente |
|---|---|---|
| P1 | 0,98 · −2,86 · 1,63 | 13,9 mm |
| L09 | 0,78 · −3,39 · 1,98 | 23,9 mm |
| L11 | 0,62 · +2,02 · 1,55 | 23,9 mm (em pé) |

## O que eu tinha errado

| | eu tinha | a foto mostra |
|---|---|---|
| Sala | 3,79 × 4,60 m (o 4,60 nunca foi medido) | **3,29 × 3,65 m** |
| Teto da sala | reto, 2,97 m | **inclinado, 3,71 → 2,88 m** |
| Linha da pintura | 1,18 m | **1,56 m** |
| Janela da sala | 1,50 de largura | **1,35 × 1,43** |
| Porta de entrada | em outra parede | **na mesma parede da janela**, 0,71 × 2,01 |
| Escada | vão de 1,40 m no meio da parede, 3 degraus | **no canto**, 4 espelhos, 0,86 de largura |
| Corrimão | não existia | tubo branco sobre 3 balaústres |
| Vão sala ↔ copa | 1,60 × 2,20, dente dos dois lados | **1,85 × 2,08**, dente só do lado da pedra |
| Copa | 2,22 × 2,22 (largura suposta) | **2,05 × 2,22** |
| Passagem da cozinha | com dente de 32 cm e porta entreaberta | **colada na pedra, sem porta** |
| Luz da sala e da copa | pendente / plafon | **ventilador de teto com globo** nos dois |

## O que continua pedindo trena

Em ordem de importância (a primeira escala todas as outras):

1. **Largura do vão sala ↔ copa** — hoje 1,85.
2. **Largura da copa** (pedra até a parede da janela) — hoje 2,05 (2,00–2,10).
3. **Comprimento da sala** — hoje 3,65 (3,55–3,70).
4. **Altura do teto da sala** nos quatro cantos — 3,71 e 2,88 saíram do lado do vão;
   o lado do fundo não foi medido direto.
5. **Largura da janela da sala** — hoje 1,35.
6. **Orientação solar** (pra que lado a parede da janela olha).

# Panorama — maquete 3D da casa nova

**Projeto na nuvem:** https://higgsfield.ai/3d-jutsu/00e66087-8f1b-4b29-b66b-0c88cb864ae3
**Revisão 92** · **créditos gastos: 0** · atualizado 09/12/2026

Para que serve: testar cor de parede, papel de parede e móvel **antes de gastar dinheiro**.
Tudo modelado em Blender, sem IA. O render final sai na sua RTX 3070.

---

## Os quatro cômodos

| Cômodo | Medidas no modelo | De onde vêm | Estado |
|---|---|---|---|
| **Sala** | **3,29 × 3,65**, teto inclinado de **3,71 a 2,88** | **5 fotos suas tratadas como câmera calibrada (±3%)** | bicolor com divisa a 1,56, piso de 61 cm, **escada de 4 espelhos no canto com corrimão**, janela 1,35 × 1,43 com grade losango, **porta de entrada âmbar na mesma parede**, ventilador de teto, o sofá preto e a estante que estavam lá |
| **Estúdio** (quarto do banheiro) | 3,40 × 3,60 × 2,97 | foto (±15%) | janela com grade vertical, vão de ar-condicionado com moldura de madeira, porta do banheiro |
| **Quarto** | 3,20 × 3,40 × 2,97 | foto (±15%) | janela, ar-condicionado de janela, viga, porta do corredor |
| **Copa** (área sala↔cozinha) | **2,05 × 2,22 × 2,97** | 2,22 e 2,97: **seu app AR** · 2,05: fotos calibradas (±3%) | janela 1,00 × 1,30 com peitoril a 0,98 e **grade de losango**, **pedra na parede oposta à janela**, **vão pra sala de 1,85 × 2,08**, passagem da cozinha de 0,80 colada na pedra, ventilador de teto, **a mesa de verdade modelada** |

O pé-direito de **2,97 m** é a sua medida da copa, levada para o estúdio e o quarto.
A sala não entra nessa conta: o teto dela é inclinado e sobe até 3,71 m.

### A sala estava errada, e foi refeita (09/12)

Eu tinha a sala com 3,79 × 4,60 m e teto reto. O 4,60 nunca tinha sido medido. Medi de
novo usando as suas fotos como câmera calibrada e refiz a sala e a copa do zero:

| | eu tinha | a foto mostra |
|---|---|---|
| Sala | 3,79 × 4,60 | **3,29 × 3,65** (~12 m²) |
| Teto da sala | reto, 2,97 | **inclinado, 3,71 → 2,88** |
| Linha da pintura | 1,18 | **1,56** |
| Porta de entrada | em outra parede | **na mesma parede da janela** |
| Escada | 3 degraus no meio da parede | **4 espelhos, no canto**, com corrimão |
| Vão sala ↔ copa | 1,60 × 2,20 | **1,85 × 2,08** |
| Copa | 2,22 × 2,22 | **2,05 × 2,22** |
| Luz da sala e da copa | pendente e plafon | **ventilador de teto com globo** |

Conferi renderizando do ponto de vista de três fotos e sobrepondo: paredes, linha da
pintura, vão, pedra, escada e janelas caem no lugar. Tudo em
[`levantamento/MEDICAO-SALA-COPA.md`](levantamento/MEDICAO-SALA-COPA.md).

A sala como está hoje: `renders/71-sala-atual.png` · olhando pra copa:
`renders/73-sala-atual-para-a-copa.png` · a escada: `renders/75-sala-atual-escada.png` ·
a copa: `renders/78-copa-medida-certa.png` · foto × 3D: `renders/67-conferencia-foto-x-3d.jpg`

---

## Black Nouveau — o projeto de interiores

Os três cômodos estão vestidos. Art Nouveau com a paleta invertida: preto fosco embaixo,
claro em cima, friso de latão na divisa, vitral âmbar e verde-garrafa, veludo verde e ébano.
Tudo reversível — é casa alugada, não tem obra.

| Cômodo | Dose | Render |
|---|---|---|
| **Estúdio** | preto nas 4 paredes até 2,10 | `renders/61-estudio-black-nouveau.png` |
| **Sala** | preto **só onde hoje é terracota** (até 1,56), o creme fica, friso de latão em cima da divisa que já existe, corrimão envelopado em latão | `renders/72-sala-black-nouveau.png` · antes e depois, três ângulos: `renders/77-sala-antes-depois.png`, `renders/79-sala-antes-depois-para-a-copa.png`, `renders/80-sala-antes-depois-escada.png` |
| **Quarto** | preto **só** na parede da cabeceira | `renders/63-quarto-black-nouveau.png` |

Projeto executável com orçamento: **`projeto/BLACK-NOUVEAU.md`**
Casa inteira: R$ 1.995 – 3.245 no mínimo, R$ 5.690 – 13.625 completo, mais R$ 470 – 770 pra
repintar na saída.

A sala ficou mais barata porque é menor do que eu achava e porque o creme de cima não
precisa de tinta. No modelo a sala troca de estado com um comando (`estado('atual')` /
`estado('nouveau')`), então o antes e o depois saem sempre da mesma câmera.

---

## O que já foi decidido

| Assunto | Decisão |
|---|---|
| Escopo | Estúdio/escritório + sala + quarto (+ a área, que apareceu depois) |
| Pipeline | 3D puro no Blender, sem IA |
| Onde roda | Blender grátis na nuvem · render final na sua RTX 3070 |
| Estúdio | O quarto colado no banheiro |
| Piso da sala | Bege polido (o vermelho dos vídeos é reflexo do terracota) |
| Quartos | 2 |
| Teste de pintura | Teto + metade de cima de 2 paredes na sua cor · papel de madeira no resto |
| Papel | Vinílico SHEIN "Estampa de Madeira Marrom", cor Café, R$20,39 |

---

## A mesa chegou — e era outra

As 8 fotos de 08/12 mostraram que o que eu tinha modelado estava errado no desenho.
Refiz do zero a partir delas:

| | Eu tinha feito | O que é de verdade |
|---|---|---|
| Base | 4 pés torneados | **mesa de cavalete**: dois painéis maciços com recorte em S, sapata no chão e travessa passante travada com cunha |
| Tampo | 4 tábuas com moldura | lâmina maciça com borda rebaixada e **friso** a 3,5 cm da beirada |
| Cadeiras | 3 fusos torneados, almofada escura | **coloniais**: bola no topo dos montantes, travessão de topo recortado, **5 tabuinhas chatas**, assento de madeira maciça recortado |
| Grade da janela | 10 barras verticais | **losango** (igual à da sala) |
| Fora da janela | muro e arbustos | beiral de telha com caibro aparente, mangueira, crótons e a cidade lá embaixo |

### E a própria janela mudou

A mesa virou **régua de 1,40 m** dentro da foto. Com ela medi a parede:

| | Antes (chute meu) | Agora (medido na foto) |
|---|---|---|
| Largura da janela | 1,00 | **1,00** ✅ você tinha acertado |
| Peitoril | 0,78 | **0,98** — 20 cm mais alto |
| Altura da janela | 1,15 | **≥ 1,30** (o topo não aparece em nenhuma foto) |

O tampo passa **23 cm abaixo do peitoril** — é por isso que ela encaixa ali embaixo.
A mesa é **40 cm mais larga que a janela** e está encostada no canto da sala:
sobram 7 cm desse lado e 75 cm do lado da cozinha.

Desenho com todas as cotas: `renders/55-elevacao-mesa-janela.png`
As 8 fotos: `renders/56-fotos-da-mesa.png` · O render: `renders/57-copa-mesa-cadeiras.png`
O detalhe do cavalete: `renders/58-copa-cavalete-cunha.png`
A mesma vista da sua foto, da sala pro vão: `renders/60-copa-vista-da-sala.png`

### Como fica o espaço

Refeito em 09/12 com a copa de 2,05 m de largura (antes eu contava 2,22):

- Sobram **1,21 m** de passagem entre a mesa e a pedra · **0,75 m** com as duas cadeiras
  do lado ocupadas
- A rota sala → cozinha **não cruza a mesa**: no vão sobram 1,01 m livres ao lado dela
- **Na ponta do lado da cozinha cabe cadeira** (0,75 m até a parede). **Na ponta do lado
  da sala não** (7 cm). Sentam bem **3**: duas no lado e uma na ponta da cozinha
- A quarta cadeira só entra afastando a mesa uns 60 cm da janela, e aí a passagem pra
  cozinha fecha enquanto estiver todo mundo sentado

---

## 🔴 O que falta pra isso virar medida de verdade

Sala e copa saíram de foto calibrada (**±3%**). Estúdio e quarto ainda são **estimativa
de foto, ±15%**. Em ordem de importância:

1. **Largura do vão sala ↔ copa** (hoje 1,85) — é a régua que escala a sala e a copa inteiras
2. **Largura da copa**, da pedra até a parede da janela (hoje 2,05)
3. **Comprimento da sala**, da parede do vão até a parede do fundo (hoje 3,65)
4. **Altura do teto da sala** nos quatro cantos (hoje 3,71 e 2,88)
5. **Largura da janela da sala** (hoje 1,35)
6–7. Estúdio: a parede da janela e uma perpendicular
8–9. Quarto: a parede da janela e uma perpendicular
10. **Piso ao teto** no estúdio ou no quarto — confirma se o 2,97 da copa vale pra eles

Detalhes em [`levantamento/FICHA-DE-MEDIDAS.md`](levantamento/FICHA-DE-MEDIDAS.md).

---

## Outras pendências

- [ ] Orientação solar de cada janela (bússola do celular) — hoje os ângulos são escolha
      estética, não geografia
- [x] Ventilador de teto da sala e da copa (feitos). Falta o dos quartos, que aparece no vídeo
- [x] Corrimão da escada da sala: é tubo branco sobre 3 balaústres, e está modelado
- [ ] **A parede verde**: modelei só o trecho que aparece na foto de 05/12 (barrado da
      parede do fundo, do canto até ~1,30 m). Se o barrado inteiro já está verde, me avisa
- [ ] Sofá e estante da sala têm tamanho estimado pela foto, não medido
- [ ] A cozinha que aparece pela passagem é esquemática (bancada, janela e porta dos fundos)
- [ ] Jardim do estúdio ainda lê como folhagem genérica
- [ ] A pedra do mosaico: refiz no módulo real de 4,8 cm com relevo por peça (foto 6).
      Melhorou, mas ainda não é pedra de verdade — isso pede textura de imagem
- [ ] Sua cor de tinta: medi `#4A422D` na foto, que é oliva/caqui. Você chamou de verde.
      Confirma se é essa mesmo
- [ ] Referências de cor e composição que você falou que ia trazer
- [ ] Planta baixa, quando chegar
- [ ] Móveis de biblioteca (Poly Haven / ambientCG, CC0) em vez de modelados à mão

---

## Arquivos

| Arquivo | O que é |
|---|---|
| `PANORAMA.md` | este resumo |
| `ESTADO-DO-PROJETO.md` | diário técnico em ordem cronológica, com os bugs e as soluções |
| `levantamento/A-CASA.md` | o levantamento cômodo a cômodo da casa inteira |
| `levantamento/MEDICAO-SALA-COPA.md` | **a medição da sala e da copa pelas fotos, com a planta cotada** |
| `levantamento/FICHA-DE-MEDIDAS.md` | o que medir com a trena |
| `projeto/BLACK-NOUVEAU.md` | o projeto de interiores executável, com orçamento por cômodo |
| `blender/` | o kit pro render final na sua RTX 3070, com teste de tinta por linha de comando (exemplo: `renders/81-teste-de-tinta-exemplo.png`) |
| `levantamento/DOSSIE-FOTOS.md` | leitura das 16 fotos |
| `levantamento/DOSSIE-VIDEOS.md` | leitura dos vídeos |
| `renders/` | imagens em ordem cronológica · a 55 é a elevação com as cotas da mesa × janela · **as de 50 a 65 que mostram sala ou copa são da geometria antiga**; valem as de 70 em diante |

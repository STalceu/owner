# Panorama — maquete 3D da casa nova

**Projeto na nuvem:** https://higgsfield.ai/3d-jutsu/00e66087-8f1b-4b29-b66b-0c88cb864ae3
**créditos gastos: 0** · atualizado 29/12/2026

**Arquivo que vale:** `blender/casa-nova.blend`. O projeto na nuvem parou na revisão 98: não tem o
chroma, o sofá nem a sala nova.

Para que serve: decidir móvel e prateleira **antes de gastar dinheiro**. Pintura vem depois.
Regra desde 29/12: só o que ele já tem ou consegue comprar. Sem Black Nouveau em nenhum cômodo.
Tudo modelado em Blender, sem IA. O render final sai na sua RTX 3070.

---

## Os quatro cômodos

| Cômodo | Medidas no modelo | De onde vêm | Estado |
|---|---|---|---|
| **Sala** | **3,29 × 3,80**, teto inclinado de **3,62 a 3,00** | **trena** (29/12) no comprimento e nas duas alturas, fotos calibradas na largura | **refeita em 29/12** com o rack, a TV, o sofá, o ventilador e as estantes de verdade, nos estados `hoje` e `proposta` |
| **Estúdio** (quarto do banheiro) | **2,88 × 5,10**, teto de **3,15** na entrada e **2,74** no fundo | **trena** na largura e na parede da porta, 6 fotos calibradas no resto (±5%) | **refeito em 29/12** com viga, pilares e os móveis de verdade, nos estados `hoje` e `proposta` |
| **Quarto** | 3,20 × 3,40 × 2,97 (**errado**: a trena dá uns 5,97 de comprimento) | foto (±15%) | janela, ar-condicionado de janela, viga, porta do corredor |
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

## Estúdio (29/12)

- Dia a dia × dia de gravar, de cima: `renders/86-estudio-dia-a-dia-x-gravacao.jpg`
- Por que os móveis saem dessa parede: `renders/87-chroma-moveis-na-parede-x-no-fundo.jpg`
- O que a câmera vê: `renders/88-chroma-visao-da-camera.png` e `renders/89-chroma-visao-da-camera-vertical.png`
- Por dentro: `renders/90-estudio-creme.png`, `renders/91-estudio-verde-musgo.png`,
  `renders/92-estudio-verde-musgo-da-entrada.png`
- Como está hoje: `renders/83-estudio-hoje.png`

O Alceu vai filmar com tecido verde de 3 × 5 m na parede da porta. Armário e estante vão pro fundo,
atrás dos pilares. O tecido fica enrolado numa barra a 2,50 m; esticado, faz a curva e chega na viga.
No dia de gravar o sofá, a cadeira e o tapete saem do quadro.

As imagens 82, 84 e 85 (armário e estante na parede da porta) foram substituídas por estas.

## Sala (29/12)

- Planta hoje × proposta: `renders/93-sala-planta-hoje-x-proposta.jpg`
- `renders/94-sala-hoje.png`, `renders/95-sala-proposta.png`, `renders/96-sala-proposta-sofa.png`

O que muda: uma estante de livros na parede do fundo no lugar da estante de plástico, tralha do rack
em caixas, fios da TV numa canaleta. O resto fica onde está. Na proposta as paredes são verde musgo e
a da TV leva papel de madeira (o da SHEIN, cor Café, que ele já tinha escolhido); teto claro.
Vista da copa: `renders/97-sala-proposta-vista-da-copa.png`

Lista de compras com links e quem chamar: [`projeto/COMPRAS.md`](projeto/COMPRAS.md)

O Black Nouveau foi arquivado ([`projeto/BLACK-NOUVEAU.md`](projeto/BLACK-NOUVEAU.md)); as imagens
61 a 81 que mostram ele são registro.

## Cozinha (29/12)

- Planta hoje × proposta: `renders/98-cozinha-planta-hoje-x-proposta.jpg`
- `renders/99-cozinha-pia-hoje.png`, `renders/100-cozinha-pia-proposta.png`,
  `renders/101-cozinha-janela-hoje.png`, `renders/102-cozinha-janela-proposta.png`

3,50 × 3,05 × 2,45 m, lidos nas 4 fotos com a passagem de 0,80 m como régua (±6%), sem trena.
Balcão com fruteira no lugar da estante de plástico, aéreo de 80 cm em cima da cuba (o registro de
água não deixa passar disso), mantimento em pote no nicho do armário preto.

**Próximos:** quarto e copa.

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

Sala e copa saíram de foto calibrada (**±3%**), o estúdio também (**±5%**). O quarto ainda é
**estimativa de foto, ±15%**. Em ordem de importância:

1. **Largura do vão sala ↔ copa** (hoje 1,85) — é a régua que escala a sala e a copa inteiras
2. **Largura da copa**, da pedra até a parede da janela (hoje 2,05)
3. ~~Comprimento e altura da sala~~: medidos na trena em 29/12
4. **Largura da porta do estúdio** (uns 60 cm nas fotos): define o sofá que passa
5. **Largura da janela da sala** (hoje 1,35)
6–7. Estúdio: o Alceu decidiu não remedir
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
| `projeto/COMPRAS.md` | **o que comprar, com link e preço, e quem chamar** |
| `projeto/BLACK-NOUVEAU.md` | arquivado |
| `blender/` | o kit pro render final na sua RTX 3070, com teste de tinta por linha de comando (exemplo: `renders/81-teste-de-tinta-exemplo.png`) |
| `levantamento/DOSSIE-FOTOS.md` | leitura das 16 fotos |
| `levantamento/DOSSIE-VIDEOS.md` | leitura dos vídeos |
| `renders/` | imagens em ordem cronológica · a 55 é a elevação com as cotas da mesa × janela · **as de 50 a 65 que mostram sala ou copa são da geometria antiga**; valem as de 70 em diante |

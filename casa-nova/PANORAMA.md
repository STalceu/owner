# Panorama — maquete 3D da casa nova

**Projeto na nuvem:** https://higgsfield.ai/3d-jutsu/00e66087-8f1b-4b29-b66b-0c88cb864ae3
**Revisão 85** · **créditos gastos: 0** · atualizado 08/12/2026

Para que serve: testar cor de parede, papel de parede e móvel **antes de gastar dinheiro**.
Tudo modelado em Blender, sem IA. O render final sai na sua RTX 3070.

---

## Os quatro cômodos

| Cômodo | Medidas no modelo | De onde vêm | Estado |
|---|---|---|---|
| **Sala** | 4,60 × 3,86 × 2,97 | foto (±15%) | bicolor, piso bege polido, escada, janela com grade losango |
| **Estúdio** (quarto do banheiro) | 3,40 × 3,60 × 2,97 | foto (±15%) | janela com grade vertical, vão de ar-condicionado com moldura de madeira, porta do banheiro |
| **Quarto** | 3,20 × 3,40 × 2,97 | foto (±15%) | janela, ar-condicionado de janela, viga, porta do corredor |
| **Copa** (área sala↔cozinha) | **2,22 × 2,22 × 2,97** | **sua trena + app AR + as 8 fotos da mesa** | janela 1,00 × 1,30 com peitoril a 0,98 e **grade de losango**, **pedra na parede oposta à janela**, **a mesa de verdade modelada** |

O pé-direito de **2,97 m** é a sua medida da área, levada para os outros três.
Antes eu tinha chutado 2,75 na sala e 2,60 nos outros.

---

## Black Nouveau — o projeto de interiores

Os três cômodos estão vestidos. Art Nouveau com a paleta invertida: preto fosco até 2,10 m,
osso acima, friso de latão na divisa, vitral âmbar e verde-garrafa, veludo verde e ébano.
Tudo reversível — é casa alugada, não tem obra.

| Cômodo | Dose | Render |
|---|---|---|
| **Estúdio** | preto nas 4 paredes até 2,10 | `renders/61-estudio-black-nouveau.png` |
| **Sala** | preto nas 4 paredes até 2,10 + escada preta com corrimão de latão | `renders/62-sala-black-nouveau.png` |
| **Quarto** | preto **só** na parede da cabeceira | `renders/63-quarto-black-nouveau.png` |

Projeto executável com orçamento: **`projeto/BLACK-NOUVEAU.md`**
Casa inteira: R$ 2.561 – 4.005 no mínimo, R$ 6.096 – 14.165 completo, mais R$ 600 – 950 pra
repintar de branco na saída.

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
sobram 7 cm desse lado e 54 cm do lado da cozinha.

Desenho com todas as cotas: `renders/55-elevacao-mesa-janela.png`
As 8 fotos: `renders/56-fotos-da-mesa.png` · O render: `renders/57-copa-mesa-cadeiras.png`
O detalhe do cavalete: `renders/58-copa-cavalete-cunha.png`
A mesma vista da sua foto, da sala pro vão: `renders/60-copa-vista-da-sala.png`

### Como fica o espaço

- Sobram **1,37 m** de passagem · **0,91 m** com as duas cadeiras do lado ocupadas
- A rota sala → cozinha **não cruza a mesa**
- **As cadeiras das pontas só cabem empurradas:** 0,40 m até a parede, contra os 0,75 m
  que se precisa pra sentar. Sentam bem 2; pra 4, puxa a mesa pro meio

---

## 🔴 O que falta pra isso virar medida de verdade

Três cômodos de quatro ainda são **estimativa de foto, ±15%**. Sete números resolvem:

1. **Piso ao teto** em qualquer parede da sala — confirma se 2,97 vale pra casa toda
2–3. Sala: a parede da janela e uma perpendicular
4–5. Estúdio: a parede da janela e uma perpendicular
6–7. Quarto: a parede da janela e uma perpendicular

Bônus: **a altura da janela da copa** — é a única medida dela que ainda é chute (1,30).
O peitoril (0,98) e a largura (1,00) já saíram das fotos. E a largura da abertura pra
sala (hoje 1,60 chutada).

Detalhes em [`levantamento/FICHA-DE-MEDIDAS.md`](levantamento/FICHA-DE-MEDIDAS.md).

---

## Outras pendências

- [ ] Orientação solar de cada janela (bússola do celular) — hoje os ângulos são escolha
      estética, não geografia
- [ ] Ventilador de teto com luminária (aparece no vídeo dos quartos)
- [ ] Corrimão branco de ferro da escada da sala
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
| `levantamento/FICHA-DE-MEDIDAS.md` | o que medir com a trena |
| `levantamento/DOSSIE-FOTOS.md` | leitura das 16 fotos |
| `levantamento/DOSSIE-VIDEOS.md` | leitura dos vídeos |
| `renders/` | imagens em ordem cronológica · a 55 é a elevação com as cotas da mesa × janela |

# Panorama — maquete 3D da casa nova

**Projeto na nuvem:** https://higgsfield.ai/3d-jutsu/00e66087-8f1b-4b29-b66b-0c88cb864ae3
**Revisão 43** · **créditos gastos: 0** · atualizado 06/12/2026

Para que serve: testar cor de parede, papel de parede e móvel **antes de gastar dinheiro**.
Tudo modelado em Blender, sem IA. O render final sai na sua RTX 3070.

---

## Os quatro cômodos

| Cômodo | Medidas no modelo | De onde vêm | Estado |
|---|---|---|---|
| **Sala** | 4,60 × 3,86 × 2,97 | foto (±15%) | bicolor, piso bege polido, escada, janela com grade losango |
| **Estúdio** (quarto do banheiro) | 3,40 × 3,60 × 2,97 | foto (±15%) | janela com grade vertical, vão de ar-condicionado com moldura de madeira, porta do banheiro |
| **Quarto** | 3,20 × 3,40 × 2,97 | foto (±15%) | janela, ar-condicionado de janela, viga, porta do corredor |
| **Área sala↔cozinha** | **2,22 × 2,22 × 2,97** | **sua trena + app AR** | passagem de 80 cm, janela de 1,00 m, parede de pedra, **mesa do OLX testada** |

O pé-direito de **2,97 m** é a sua medida da área, levada para os outros três.
Antes eu tinha chutado 2,75 na sala e 2,60 nos outros.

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

## A mesa de R$400 do OLX — veredito

**Cabe.** 1,40 × 0,81 encostada na parede da janela, tampo passando sob o peitoril.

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

Bônus: altura e peitoril da janela da área (hoje 1,15 e 0,78 chutados) e a largura da
abertura pra sala (hoje 1,60 chutada).

Detalhes em [`levantamento/FICHA-DE-MEDIDAS.md`](levantamento/FICHA-DE-MEDIDAS.md).

---

## Outras pendências

- [ ] Orientação solar de cada janela (bússola do celular) — hoje os ângulos são escolha
      estética, não geografia
- [ ] Ventilador de teto com luminária (aparece no vídeo dos quartos)
- [ ] Corrimão branco de ferro da escada da sala
- [ ] Jardim do estúdio ainda lê como folhagem genérica
- [ ] A pedra do mosaico ainda lê como ladrilho regular — resolver pede textura de imagem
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
| `renders/` | 48 imagens, em ordem cronológica |

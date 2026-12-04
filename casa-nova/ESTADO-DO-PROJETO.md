# Estado do projeto — maquete 3D da casa nº 10

**Projeto na nuvem:** https://higgsfield.ai/3d-jutsu/00e66087-8f1b-4b29-b66b-0c88cb864ae3
**Revisão atual:** 9 · **Créditos gastos: 0**
**Atualizado:** 04/12/2026

---

## Decisões fechadas

| Assunto | Decisão |
|---|---|
| Escopo | Estúdio + sala + quarto |
| Pipeline | 3D puro no Blender (sem IA) |
| Onde roda | Blender gratuito na nuvem → render final na RTX 3070 do Alceu |
| Estúdio/escritório | **O quarto colado no banheiro** |
| Primeiro ambiente a fazer bem | **A sala** |
| Piso da sala | Bege polido (o vermelho dos vídeos é reflexo do terracota) |
| Quartos | **2** |

---

## O que já está construído

### Quarto-estúdio (revisões 1–7) — blockout pronto
Casca métrica, paredes de 15 cm, pé-direito 2,60, viga baixando para 2,30 na entrada,
janela com peitoril e grade, porta do banheiro, rodapé, vão de ar-condicionado **com
moldura de madeira aparente** (corrigido pelo vídeo), exterior com muro e ixórias,
figura humana de 1,75 m como régua.

### Sala (revisões 8–9) — blockout em andamento
- Casca 4,20 × 3,60 × 2,70 (**estimativa**)
- **Pintura em placas separadas da estrutura** — a cor troca sem remodelar nada
- Bicolor: creme acima, terracota abaixo, divisão a 1,35 m, rodapé branco
- Piso bege polido espelhando
- Janela de alumínio 2 folhas + grade diamante
- Porta de madeira com vidro fantasia
- Exterior: muro, folhagem, árvore de tronco grosso, parede laranja da varanda
- Sol a 32° de altura, azimute 228° (**arbitrário — falta a bússola**)

---

## Bugs encontrados e corrigidos

| Problema | Causa | Correção |
|---|---|---|
| Luz vazando em cada junta | Chanfro de 4 mm abrindo fresta no encontro das caixas | Geometria sobreposta em vez de encostada |
| Sol não entrava no ambiente | **Inverti a fórmula**: altura solar é `90 − rotaçãoX`, não `rotaçãoX` | `rotation_euler.x = radians(90 − altura)` |
| Vidro barrando o sol | EEVEE tratando o vidro como opaco para sombra | `visible_shadow = False` |
| Grade enterrada na parede | Grade em Y 1,91 com parede até Y 1,95 | Deslocada 6 cm para fora |
| Cena lavada e uniforme | EEVEE sem raytracing ignora oclusão | `use_raytracing = True` |
| Parede lendo cinza-esverdeada | Céu azul puro dominando sob AgX | Céu aquecido e enfraquecido |
| Câmera da sala no canto cego | Rotação Z com sinal errado | Recalculada pela posição real da porta e da janela |

---

## Em aberto — depende do Alceu

- [ ] **Medidas reais** → `levantamento/FICHA-DE-MEDIDAS.md`. Hoje tudo é ±15% de vídeo.
- [ ] **Orientação solar** de cada janela (bússola do celular)
- [ ] **Planta baixa**
- [ ] Referências de pintura / papel de parede para testar
- [ ] O vídeo original tem **6min08** — os recortes cobrem só parte

## Em aberto — comigo

- [ ] Fechar os defeitos da sala: grade diamante, vidro transparente, vedação da porta
- [ ] Sombra de folhagem entrando pela janela (é o que faz parecer foto)
- [ ] Textura de verdade: piso polido, reboco com variação, madeira
- [ ] Mobília de biblioteca (nada de caixa e cilindro)
- [ ] Variações A/B de pintura
- [ ] Exportar `.blend` para render final em Cycles na RTX 3070

---

## Descoberta do primeiro teste A/B (revisões 12 e 13)

Rodei a mesma sala com duas pinturas. A geometria não mudou nada — só as placas.

**O piso bege polido espelha a parede.** Hoje ele reflete o terracota e devolve calor
para o ambiente inteiro. Tirando o terracota (versão B), a sala não fica só mais clara:
fica **mais fria**, e o piso passa a ler como **mais escuro**, porque perdeu o rebote
quente que o terracota dava.

Consequência prática: escolher tinta nessa sala olhando só a amostra na parede leva a
erro. O chão participa da decisão. Vale testar cada opção aqui antes de comprar lata.

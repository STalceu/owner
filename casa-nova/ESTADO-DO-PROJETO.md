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

---

## Rodada de 04/12 — planta corrigida + luz (revisões 14 a 20)

### A correção de planta
O Alceu apontou: **a sala tem uma janela só, ao lado da porta, na mesma parede.**
Eu tinha lido do vídeo "sala longa com três a quatro janelas" — estava somando a sala
com a **área entre sala e cozinha**, que é um ambiente separado que eu nem tinha
catalogado. Conferi no frame `sala_t1.5.jpg` antes de mexer: janela à esquerda, ~30 cm
de parede, porta. Modelo refeito.

Planta em uso (ainda estimativa, ±15%):
`4,60 × 3,80 × 2,75 m` · janela 1,50 m a 1,00–2,12 m · porta 0,80 m · divisão de cor a 1,35 m

### Os erros desta rodada, e o que cada um ensinou

| O que quebrou | Causa | Correção |
|---|---|---|
| `KeyError: SLA_sol` | Minha limpeza apagava tudo com prefixo `SLA_` — e o sol se chamava `SLA_sol` | Luzes renomeadas `LGT_*`, fora do prefixo que a reconstrução varre |
| `KeyError: SALA_folha_a` | Apagar os objetos do exterior deixou os materiais órfãos; o save purgou | Helper `mat()` que acha-ou-cria em todo acesso |
| `SCENE_MANIFEST_INVALID: repete id` | `objeto.copy()` carrega junto o id interno do scene builder | `D.objects.new(nome, src.data)` + limpar custom properties |
| Render lavado, sem sombra nenhuma | Ambiente demais (mundo 0,95 + 110 W + 55 W + 26 W) afogando o sol | Direcional forte, ambiente moderado |
| Terracota virando salmão | Superexposição dessaturando sob AgX | Base Color mais fechada + ambiente menor |
| **Sol não entrava** | A copa da árvore estava **a 1 cm da janela**, 8 esferas na linha do sol | Diagnóstico por raio no próprio script; árvore deslocada |
| Janela mostrando lajotas de cor chapada | Exterior modelado barato: muro cinza + parede laranja entupindo o vão | Exterior desligado, trocado por **fundo emissivo** |
| Mancha de sol fora do quadro | Azimute 199° jogava a mancha a 1–2 m da câmera, **abaixo da moldura** | Azimute 225°, altura 28° — mancha atravessa a sala na diagonal |

### O método que funcionou
Calcular **no script, antes de renderizar**, onde a mancha de sol pousa e comparar com
os limites da sala. Dois renders economizados logo de cara. O mesmo vale para o raio
que achou a árvore: o bug era invisível no resultado da operação e invisível na imagem
— só apareceu quando eu mandei o script responder "o que está na frente do sol".

### Exterior: decisão consciente
Os 37 objetos do exterior modelado (`SLE_*`) estão **escondidos, não apagados**.
Eles voltam quando houver medida e orientação solar reais. Enquanto isso, o que a janela
mostra é um **fundo de luz** — que é como se faz archviz quando não há HDRI, e é o que
uma janela realmente parece numa foto de interior bem exposta.

### Estado atual (revisão 20)
- Casca, janela, porta, grade diamante, rodapé, placas de pintura ✓
- Luz: sol 28°/225° + céu emissivo + duas áreas de preenchimento ✓
- **Mancha de sol atravessando a sala com o desenho da grade, espelhada no piso** ✓
- Duas câmeras: `CAM_sala` (da entrada) e `CAM_sala_b` (canto da janela, 24 mm)
- Créditos gastos até aqui: **zero**

---

## Teste de pintura do Alceu — tinta marrom-oliva + papel de madeira (rev. 21 e 22)

### O que ele pediu
Foto do WhatsApp com 3 X verdes: **teto** + **metade de cima de 2 paredes** (a da
janela/porta e a da direita). Tinta na cor da amostra que ele mandou. **Todo o resto
em papel de parede de madeira.**

### A cor
Amostrada da foto dele com PIL, média de 4 regiões da área chapada — bate em todas:

```
sRGB  #4A422D   rgb(74, 66, 45)   H 43°  S 39%  V 29%
```

Marrom-oliva escuro. Entrada no Blender em linear `(0.098, 0.077, 0.036)`,
rugosidade 0.88 (tinta fosca), com ruído fino de reboco.

> A tinta **renderiza mais escura que a amostra** (#232019 na parede, #302a21 no teto).
> Isso não é erro de cor: é a mesma refletância sob a luz desta sala, que é 2 a 3 pontos
> mais fraca do que a luz em que a amostra foi fotografada. Comparar pixel de render com
> pixel de amostra não vale — o que vale é a refletância, e essa está exata.

### Papel de madeira
Procedural, réguas verticais de 19 cm, com veio esticado na vertical, junta escura entre
réguas e **tom sorteado por régua** (nenhuma igual à vizinha). Funciona nas duas
orientações de parede porque a coordenada horizontal é `X + Y`, que varia em qualquer
uma delas. Dois tons prontos: `SALA_papel_madeira` (escura) e `SALA_papel_madeira_clara`.

### A conta da luz — medida, não opinião

Brilho médio do render, mesma câmera, mesma luz, mesma hora:

| | brilho | vs. hoje |
|---|---:|---:|
| Como está hoje (terracota + creme) | 90,4 | — |
| **A — plano do Alceu:** teto marrom + madeira escura | 55,6 | **−38,5 %** |
| C — teto marrom + madeira **clara** | 62,1 | −31,3 % |
| D — teto **branco** + madeira escura | 72,7 | −19,6 % |

**O teto é metade da conta.** Dos 35 pontos de luz que o plano A perde, o teto branco
devolve 17 sozinho. O tom da madeira devolve 7. A sala tem **uma janela só** — o teto é
a maior superfície de rebote que ela tem, e pintá-lo escuro desliga esse rebote.

Não é argumento contra o marrom. É o preço, medido, pra ele decidir sabendo.

### O que a foto do WhatsApp corrigiu / acrescentou
- ✓ Confirma janela e porta na mesma parede
- ⚠ **Vão de passagem na parede da esquerda** — não está no modelo. Entra luz por ali e
  some área de papel de parede. Muda os dois lados da conta.
- ⚠ **Ventilador de teto com luminária** — não modelado
- ⚠ **Guarda-corpo branco / escada** no canto direito — não modelado
- Piso: porcelanato grande assentado reto (não diagonal)

# Estado do projeto — maquete 3D da casa nº 10

**Projeto na nuvem:** https://higgsfield.ai/3d-jutsu/00e66087-8f1b-4b29-b66b-0c88cb864ae3
**Revisão na nuvem:** 98 (o arquivo que vale é `blender/casa-nova.blend`) · **Créditos gastos: 0**
**Atualizado:** 29/12/2026

> ⚠️ **Tudo o que este diário diz sobre a geometria da sala e da copa antes de 09/12 foi
> substituído.** A sala não tem 4,60 × 3,80: tem **3,29 × 3,65** com teto inclinado. Ver a
> rodada de 09/12 no fim do arquivo e [`levantamento/MEDICAO-SALA-COPA.md`](levantamento/MEDICAO-SALA-COPA.md).

> **Leia primeiro:** o resumo do estado de cada cômodo está em
> [`PANORAMA.md`](PANORAMA.md). Este arquivo é o diário técnico, em ordem cronológica.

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

## Papel de parede SHEIN real + teste do teto (rev. 23 e 24)

O papel que o Alceu vai comprar: SHEIN vinílico autoadesivo, "Estampa de Madeira Marrom",
cor Café, R$ 20,39. Medido direto da foto do anúncio, na região de sombra (fora do facho
do estúdio), pra não ler a luz do fotógrafo como cor do produto:

```
média   #5D463B  rgb(93,70,59)   H 19°  S 37%  V 36%
escuro  #422E25  rgb(66,46,37)     (percentil 10)
claro   #7C6050  rgb(124,96,80)    (percentil 90)
```

Largura da régua: as juntas no anúncio caem a cada 124 px (mediana de 9 vãos); o móvel ao
lado dá ~360 px pra ~0,80 m, ou seja ~420-450 px/m depois de corrigir perspectiva.
**Régua ≈ 0,30 m.** Foi esse valor que entrou no material.

Material `SALA_papel_madeira` reconstruído na rev. 23:

```python
c_esc=(0.054, 0.027, 0.019)   # linear de #422E25
c_med=(0.109, 0.061, 0.044)   # linear de #5D463B
c_cla=(0.202, 0.117, 0.080)   # linear de #7C6050
larg=0.30
rug_min=0.31, rug_max=0.45    # vinílico = acetinado, não fosco
var_regua=0.40, bump=0.20
```

### Custo de render do acetinado (lição que custou uma operação)

A primeira tentativa (`sala-papel-shein-cafe-20`) usou rug_min=0.26 e pediu **dois** renders
na mesma operação. Estourou os 300 s e não publicou nada. Rugosidade baixa em parede grande
com `use_raytracing=True` é caríssima no EEVEE. O que funciona:

- rug_min **não abaixo de ~0.31** em superfície de parede inteira
- `taa_render_samples` 16 (era 24)
- `shadow_ray_count` 2, `shadow_step_count` 10
- **um render por operação**

Com isso cada operação fecha em ~190 s, com folga.

### Tabela de brilho, agora com o material real

Luma média da imagem inteira, mesma câmera (CAM_sala), mesma luz, mesmo horário:

| cenário | luma | vs hoje |
|---|---|---|
| hoje (terracota + creme) | 90,4 | — |
| **plano do Alceu: teto marrom + papel SHEIN** | **54,8** | **−39,4%** |
| mesmo papel, **teto branco** | 71,1 | −21,4% |
| (teste antigo) madeira clara + teto marrom | 62,1 | −31,3% |

O papel real é mais claro e muito mais vermelho (H 19°) que a madeira escura que eu tinha
chutado — e mesmo assim a sala fica no mesmo nível de escuridão (54,8 contra 55,6). Motivo:
o acabamento acetinado do vinílico devolve a luz em reflexo especular, que vai embora da
sala, em vez de espalhar difusamente pelas paredes. Cor mais clara e brilho maior se anulam.

**O teto continua sendo metade da conta.** Trocar só o teto para branco-gelo devolve 30% da
luz perdida (54,8 → 71,1), sem mexer em mais nada do plano: as duas paredes de cima seguem
na tinta marrom-oliva e o resto segue no papel de madeira.

### Renders

- `renders/25-sala-E-papel-real.png` — plano do Alceu, papel real (rev. 23)
- `renders/26-conferencia-papel.png` — anúncio x render lado a lado
- `renders/27-sala-F-papel-real-teto-branco.png` — mesmo papel, teto branco (rev. 24)
- `renders/28-teto-marrom-x-teto-branco.png` — A/B montado

**Revisão viva: 24.** O material do teto salvo na cena é `SALA_tinta_marrom` (o plano do
Alceu); `SALA_teto_branco` existe na cena e é só trocar o slot pra voltar ao teste.

### Ainda não modelado e que muda essa conta

1. **O vão de passagem na parede esquerda** (aparece na foto do WhatsApp). Muda a área de
   papel e muda a luz dos dois lados. Falta largura, altura e a que distância do canto.
2. **Ventilador de teto com luminária**, bem no meio da superfície a pintar.
3. **Corrimão de ferro branco** no canto direito.
4. O piso é porcelanato de formato grande assentado reto, não na diagonal.

## Câmeras dos 4 cantos (rev. 25 a 27)

Faltavam as duas paredes 100% papel. Criadas duas câmeras novas, mesma convenção
(rotação X em 90°, lente 22 mm, altura 1,45 m, enquadramento por shift_y):

| câmera | posição | rz | o que vê |
|---|---|---|---|
| CAM_sala   | (20,55 · −1,60) | −26° | parede da janela/porta + parede direita |
| CAM_sala_b | (20,60 · +1,40) | 233° | parede direita + parede do fundo |
| CAM_sala_c | (24,15 · +1,45) | 135° | parede do fundo + parede esquerda |
| CAM_sala_d | (24,15 · −1,45) |  45° | parede esquerda + parede da janela |

O script passou a conferir o enquadramento **antes** de gastar render: projeta as 4
arestas verticais do canto da sala na câmera e devolve quais caem fora (lateral, atrás,
teto cortado, piso cortado). Num plano de canto é normal duas caírem fora — o que
importa é a aresta do canto oposto estar dentro.

Renders: `29-sala-canto-C.png`, `30-sala-canto-D.png`, `31-sala-canto-B.png`,
folha de contato em `32-sala-quatro-cantos.png`.

**Revisão viva: 27.**

### O que as vistas novas mostram

- O canto do fundo-esquerda (vista C) é papel em duas direções, do piso ao teto, sem
  nenhuma quebra. É o ponto mais fechado da sala.
- Na vista B o sol bate direto no papel e revela a cor real dele, bem mais quente e
  avermelhada do que o resto da sala sugere. O papel não é escuro; a sala é que tem
  pouca luz chegando nele.
- A vista D é a mais informativa: parede esquerda inteira de papel, a mancha de sol
  subindo nela, e a janela no quadro. **É nessa parede que falta o vão de passagem.**

## Passagem e escada modeladas (rev. 28 a 31)

O Alceu apontou que faltavam duas coisas que aparecem nos vídeos: a passagem na parede
esquerda e a escadinha na parede do fundo, que sobe para o banheiro, o estúdio e o quarto.

### De onde saíram os números

Frames achados nos vídeos do levantamento:
- `2698addb` (0 a 12 s) — a sala vista de dentro da passagem, com a coluna de ladrilho
  hidráulico à direita e o portãozinho branco de ferro no vão da escada
- `e794b73f` (0 a 3 s) — **o frame bom**: 3 degraus brancos subindo da sala, a parede
  bicolor terracota acompanhando a lateral da escada, e no alto do patamar uma porta
  dando num quarto creme com piso 45×45 na diagonal

A escala saiu da divisão bicolor: no frame da sala ela cai a 445 px do piso num trecho
de parede de 885 px para 2,75 m, ou seja 1,38 m — bate com os 1,35 m já usados no modelo.

### O que entrou no modelo

| | parede | medida | verga |
|---|---|---|---|
| passagem | esquerda, X = 20,00 | 1,60 m (Y de −1,35 a 0,25) | 2,30 m |
| escada | fundo, Y = −1,90 | 1,40 m (X de 20,90 a 22,30) | 2,45 m |

Escada: **3 degraus de 17 cm**, piso de 28 cm, patamar a **0,51 m**. O último degrau
atravessa a espessura da parede. Requadro branco (jamba + testeira) nos dois vãos.

⚠️ **Largura, altura e posição dos dois vãos são estimativa minha a partir dos frames.**
Em qual metade da parede do fundo fica a escada é a que tenho menos certeza.

### Erro de normal que custou três renders

As primeiras versões do "que se vê além" eram **caixas maciças**, com a câmera por dentro.
Normal apontando para fora, câmera do lado errado: o EEVEE sombreia aquilo chapado e o vão
vira uma placa branca estourada, sem canto e sem piso. Baixar emissão e luz não resolveu —
o problema nunca foi exposição.

A correção é montar cada cômodo vizinho como **casca de 5 lajes finas** (fundo, 2 laterais,
piso e teto), cada uma uma caixa sólida de verdade, com a face vista pelo lado certo.
Aí o canto aparece, o rodapé ancora o piso e o vão lê como ambiente.

### Luz ganha

| vista | sem os vãos | com os vãos | |
|---|---|---|---|
| canto C (fundo + esquerda) | 34,5 | 47,6 | **+38%** |
| canto D (esquerda + janela) | 49,4 | 56,3 | **+14%** |

Os vãos devolvem mais luz ao canto do fundo do que pintar o teto de branco devolve à sala
inteira. O canto que parecia caverna era, em boa parte, culpa de uma parede que não existe.

**Revisão viva: 31.**

### Para medir na fita quando ele for à casa

1. Largura e altura do vão da passagem, e a que distância do canto do fundo ele começa
2. Largura do vão da escada, e de que lado da parede do fundo ele fica
3. Quantos degraus, e a altura de um espelho
4. Altura do pé-direito e as duas dimensões do piso da sala (ainda são ±15%)

---

# Rodada 05/12 — estúdio e quarto refeitos

Com a sala aprovada ("essa imagem aí já é o suficiente"), os dois cômodos que faltavam
do escopo foram construídos no mesmo padrão. A cena agora tem **os três ambientes**,
afastados no eixo X para não se verem: sala em X ≈ 20, estúdio em X = 40, quarto em X = 50.

## O método que resolveu a cor

Eu estava errando a cor das paredes às cegas: o render saía cinza-esverdeado e eu ajustava
no olho. Três tentativas, nenhuma acertou. O que funcionou foi **medir os dois lados**:

1. Amostrar o frame do vídeo com PIL e anotar RGB + HSV
2. Renderizar, carregar o PNG **dentro do Blender** com `colorspace_settings.name = 'Non-Color'`,
   `img.reload()`, ler `img.pixels[:]` e tirar a mesma estatística
3. Mexer na luz até o V bater

| | vídeo | render final |
|---|---|---|
| parede do estúdio | H 20 S 9 **V 53** | H 42 **V 51** |
| parede do quarto | H 40 S 36 **V 47** | H 42 S 33 **V 55** |
| piso do quarto | V 48 | V 48 |
| vista da janela | — | V 49 (era 100, estourada) |

**Atenção:** `view_settings.use_white_balance` com temperatura baixa deixa a imagem **mais
azul**, não mais quente. Eu liguei a 5000 K achando que ia aquecer e piorei tudo (V caiu
para 29). Desliguei; a cor vem das luzes, cada uma com `light.color` em RGB explícito.

**`light.use_temperature` não faz nada nesta build do Blender.** Foi por isso que a primeira
passada de luz ficou fria. Sempre setar `light.color`.

## ESTÚDIO/ESCRITÓRIO — o quarto colado no banheiro

| | medida |
|---|---|
| cômodo | 3,40 × 3,60 × 2,60 m |
| janela | 1,40 × 1,10 m, peitoril 1,00 |
| vão de ar-condicionado | 0,55 × 0,44 m, base 2,08, moldura de madeira |
| porta do banheiro | 0,70 × 2,00 m, alumínio marrom, 2 vidros, travessa a 1,05 |
| porta do corredor | 0,80 × 2,10 m |
| viga | desce a 2,30 nos primeiros 1,05 m |

Piso mármore 45×45 **na diagonal**, bandô cinza, grade de 14 barras de 10 mm.
Renders: `renders/39-estudio-A.png` e `renders/40-estudio-C.png`.

## QUARTO

| | medida |
|---|---|
| cômodo | 3,20 × 3,40 × 2,60 m |
| janela | 1,20 × 1,07 m, peitoril 1,05, grade de 12 barras |
| ar-condicionado de janela | 0,62 × 0,44 m, base 1,68, **branco com veneziana** |
| porta do corredor | 0,80 × 2,10 m |
| viga | desce a 2,26 nos primeiros 0,42 m |

Piso mármore 45×45 **reto** (não diagonal — é o que o vídeo mostra).
Fora: muro de concreto a 2,12 m e sebe verde. Sem ixória (essa é do estúdio).

## A função `painel()`

A casca dos dois cômodos saiu de uma função só, que recorta uma parede em pedaços
em volta dos furos. Mesma chamada para estrutura (15 cm) e para a placa de pintura
(8 mm, do lado de dentro, para poder trocar a cor sem mexer na alvenaria):

```python
painel(nome, eixo, pos, lado, a0, a1, z0, z1, furos, faixas)
# furos: [(a0,a1,z0,z1), ...]   faixas: [(z0,z1,material,espessura), ...]
```

41 painéis no quarto, 44 no estúdio. É o que vai permitir testar pintura e papel
de parede trocando um material, sem reconstruir nada.

## Custo de render medido (EEVEE, nuvem, sem GPU)

| | tempo |
|---|---|
| 4 × 640×427, taa 8 | ~100 s |
| 4 × 700×467, taa 10 | ~115 s |
| 2 × 1000×667, taa 18 | ~200 s |
| 2 × 1000×667 taa 18 **+ medição em Python puro** | **300 s — no limite** |

**Regra:** render e medição de pixel vão em operações separadas. Juntos estouram.

**Créditos Higgsfield gastos até aqui: zero.** Construir e renderizar em Blender é grátis.

## Ainda pendente

- [ ] **Medidas reais** — tudo continua ±15% tirado de vídeo
- [ ] **Orientação solar** de cada janela (bússola do celular). O azimute de hoje
      (205° estúdio, 192° quarto) foi escolhido por estética, não por realidade
- [ ] Ventilador de teto com luminária (aparece nos frames 77–79 do vídeo dos quartos)
- [ ] Guarda-corpo de ferro branco da escada da sala
- [ ] O jardim além da janela do estúdio ainda é caixa verde com cubo vermelho — é o
      elemento menos convincente do render
- [ ] Confirmar de que lado da parede do fundo da sala fica a escada
- [ ] Mobília de biblioteca (a skill proíbe móvel de caixa e cilindro)
- [ ] Exportar `.blend` para render final em Cycles na RTX 3070

---

## Rodada 05/12 (noite) — área entre sala e cozinha + teste da mesa do OLX

### O cômodo, agora fechado
O Alceu mediu com app AR e fechou a última dúvida por voz: a parede lateral direita (a da
janela) tem a **mesma largura e altura da parede de pedra**. Logo:

| | |
|---|---|
| Largura | **2,22 m** (medida AR) |
| Profundidade | **2,22 m** (mesma da parede de pedra) |
| Pé-direito | **2,97 m** (medido AR) |
| Passagem pra cozinha | 0,80 × 2,10 m, na parede do fundo, à esquerda |
| Janela | ~1,00 m, centralizada na parede da direita |
| Abertura pra sala | 1,60 × 2,20 m — **estimada** |
| Peitoril | 0,78 m — **estimado** (faixa honesta 0,75–0,95) |
| Rodapé | 7 cm |

### A mesa (anúncio OLX, R$400, 1,40 × 0,81, 4 cadeiras, madeira maciça)
**Cabe.** Encostada na parede da janela, com o tampo (0,75 m) passando por baixo do
peitoril (~0,78 m).

- Sobram **1,37 m** de passagem livre — **0,91 m** com as duas cadeiras do lado ocupadas
- A rota sala → cozinha **não cruza a mesa**: a passagem de 80 cm está na parede do fundo
  e a mesa na parede da direita
- **As cadeiras das pontas só cabem empurradas:** 0,40 m da ponta da mesa até a parede,
  contra os ~0,75 m que uma pessoa precisa pra sentar. Sentam bem 2; pra 4, puxa a mesa

### Como a mesa foi modelada
Nada de caixa e cilindro: pés e fusos do encosto são **torneados de verdade**, por revolução
de um perfil (função `torneado(nome, perfil, segs, cx, cy, mat)` — lista de `(z, raio)`).
Tampo com perfil de borda em quatro lâminas (chanfro inferior, boleado, friso, boleado
superior) e chanfro de 3–5 mm em tudo. Madeira procedural: `ShaderNodeTexWave` em bandas,
distorção 16, mapeado com escala achatada no eixo do veio (`(1, 0.045, 1)` pro tampo,
`(1, 1, 0.055)` pros torneados).

### Armadilha nova: o nó de tijolo lê X e Y do vetor
`ShaderNodeTexBrick` monta o padrão no plano **XY** do vetor de entrada. Numa parede com
normal em Y (plano XZ), mandar `Geometry → Position` direto faz o padrão só variar em X:
sai **faixa vertical lisa**, não fiada de pedra. Correto é `Separate XYZ → Combine XYZ`
com `X=x, Y=z`. Mesmo problema valeria pra parede com normal em X (usar `X=y, Y=z`).

### Custo de render medido (continuação da escada)
- 3 renders 640×427 taa 8 + construção pesada: ~**150 s**
- 3 renders 900×600 taa 14 + ajustes: ~**250 s**
- 2 renders 900×600 taa 16 + refazer material: ~**120 s**

Com o limite de 300 s, **900×600 taa 16 em 2 câmeras** é o teto confortável por operação.

### Revisões
35 → 36 quarto → 37 ajuste do quarto → **38 casca da área** → **39 mesa e cadeiras** →
**40 pedra na face da sala, jardim, câmeras** → **41 remapeamento do tijolo** →
**42 pedra refeita com peça menor e relevo**

### Imagens
- `renders/45-area-mesa-sala.png` — quem entra da sala
- `renders/46-area-mesa-janela.png` — a mesa sob a janela
- `renders/48-mesa-planta.png` — planta cotada com as folgas

### Pendências que esta rodada abriu
- [ ] 🔴 **Pé-direito 2,97 m** confirmado nesta área. Sala, estúdio e quarto estão com
      2,60 m. Confirmar se 2,97 vale pra casa toda e, se valer, refazer os três
- [ ] Medir com trena: **altura e peitoril da janela** da área, e a **abertura pra sala**
- [ ] A pedra do mosaico ainda lê como ladrilho regular, não como pedra partida.
      Resolver de verdade pede textura de imagem, não procedural


---

## Rodada 05/12 (noite, parte 2) — pé-direito 2,97 propagado

O Alceu apontou que a medida da área deveria se propagar. Está certo, e o que ela atinge
é o **pé-direito**.

### Estado anterior (nenhum medido)
| Cômodo | Altura no modelo | Origem |
|---|---|---|
| Sala | 2,75 m | chute meu |
| Estúdio | 2,60 m | chute meu |
| Quarto | 2,60 m | chute meu |
| Área sala/cozinha | 2,97 m | **medido pelo Alceu** |

### O que foi feito (revisão 43)
Os três cômodos subiram para **2,97 m**, sem refazer a geometria: um script percorre os
objetos de cada cômodo por prefixo (`SL*`, `ES*`, `QT*`) e decide por objeto —

- `zmin` já perto do teto (laje, forro do corredor) → **move o objeto inteiro**
- nome com `viga`, `plafon`, `bulbo`, `ban` → **move o objeto inteiro** (pendura na laje)
- resto → **sobe só os vértices a menos de 5 mm do próprio topo**, e só se esse topo
  alcança o teto antigo (`zmax ≥ h0 − 0,02`)
- exterior (`ceu`, `muro`, `folha`, `tronco`, `esc`) → intocado

Esse limiar de −0,02 é o que impede o ar-condicionado do estúdio (topo em 2,57) de esticar
junto. Janelas, portas, rodapé e móveis ficam onde estavam, que é o correto: peitoril não
sobe quando o teto sobe.

Luzes de teto do cômodo (z entre 2,15 e 3,30) subiram junto; sol não, por ser direcional.

### O que isso custa de material

| Cômodo | Perímetro | Parede antes | Parede depois | A mais |
|---|---|---|---|---|
| Sala | 16,9 m | 46,5 m² | 50,3 m² | +3,7 m² |
| Estúdio | 14,0 m | 36,4 m² | 41,6 m² | +5,2 m² |
| Quarto | 13,2 m | 34,3 m² | 39,2 m² | +4,9 m² |
| **Total** | | **117,2 m²** | **131,0 m²** | **+13,8 m²** |

Papel de parede: **+13,8 m² ≈ 3 rolos a mais ≈ R$62** (rolo SHEIN de 45 cm × 10 m = 4,5 m²
— conferir na embalagem, pode ser outro tamanho).

Tinta: muda pouco. O teto não muda de área, e a faixa de cima de duas paredes vai de
30,4 m² para 34,5 m² nos três cômodos somados (+4,1 m²). Teto + faixa dá 75,3 m²;
a duas demãos, ~3,3 galões de 3,6 L.

### O que eu NÃO consegui confirmar
Se 2,97 vale pra casa toda. Tentei medir pelos frames do vídeo: o melhor frame (`q_03`)
dá a razão pé-direito / peitoril = **2,42**, o que significa 2,60 m se o peitoril for
1,08 e 2,97 m se o peitoril for 1,23. Os dois são plausíveis num quarto, e o frame é
borrado demais pra decidir. **Só a trena resolve** — ver `FICHA-DE-MEDIDAS.md`.

Vale lembrar que a casa tem dois pavimentos: o andar de cima pode ter outra altura.

### Imagem
- `renders/49-pe-direito-260-vs-297.png` — o mesmo quarto nas duas alturas

### Revisão
42 → **43 (`pe-direito-297`)**

---

## Rodada 08/12 — a mesa chegou, e era outra

O Alceu comprou a mesa do OLX, montou na **copa** (o cômodo entre a cozinha e a sala — ele
não sabia o nome) e mandou 8 fotos pedindo fidelidade de design e de material, posição
certa embaixo da janela, e a proporção mesa × janela.

As 8 fotos vieram do Galaxy S25 com **EXIF Orientation 6**: deitadas. Qualquer medição antes
de `ImageOps.exif_transpose` sai errada em 90°. Cópias corrigidas em `R_p1..R_p8`.

### A mesa virou régua

A borda do fundo do tampo encosta no plano da parede da janela. Então **uma única escala
horizontal (px/m) serve pra mesa e pra janela**. Varredura de gradiente em `R_p1.jpg`:

- borda do fundo do tampo: `y = −0,02425·x + 2410,72`
- cantos em x = 310 e x = 2430 → **2120 px = 1,40 m → 1514 px/m**
- peitoril em y = 2003

| Medida | Antes (chute de foto) | Agora (medida) |
|---|---|---|
| Largura da janela | 1,20 | **1,00 m** (vão interno 0,94, marco a marco 1,08) |
| Peitoril | 0,78 | **0,98 m** — eu estava 20 cm errado |
| Altura da janela | 1,15 | **≥ 1,30 m** — o topo está cortado nas 8 fotos |

Confere por EXIF: `FocalLengthIn35mmFilm: 23` → f = 4000 × 23 / 36 = **2555,6 px** →
câmera a 1,69 m da parede, a ~1,00 m de altura. Bate com a geometria da mesa.

**Posição real da mesa:** centro 0,29 m deslocado pro lado da sala; 7 cm do canto da sala,
54 cm do lado da cozinha; o tampo passa **23 cm por baixo do peitoril**.

### O que as fotos corrigiram no modelo

| Peça | Como eu tinha modelado | Como é de verdade |
|---|---|---|
| Base da mesa | 4 pernas torneadas | **cavalete**: dois painéis recortados em S, sapata, espiga passante travada com cunha horizontal |
| Cadeiras | 3 balaústres + almofada | **coloniais**: pináculo de bola, crista ondulada, 5 táboas chatas afiladas, assento maciço recortado |
| Grade da janela | 10 barras verticais | **losango** (30 barras, passo 0,19, inclinação 57,7°) |
| Fora da janela | muro de jardim + arbustos | beiral de telha, mangueira, crótons, encosta e cidade lá embaixo |

### Armadilhas desta rodada

**Madeira vira zebra.** O período do `BANDS` do Wave é `0,314 / escala` em metros. Escala 10
dá listra de 3 cm — código de barras. Madeira precisa de **duas ondas**: figura de catedral
larga (escala 5,5–7, distorção 6,5) pra cor, e veio fino (escala 40–56) multiplicado por
cima. E a rampa de cor tem que ser **de baixo contraste** — tampo colado não é zebra.
Primeira tentativa ficou listrada mesmo com as duas ondas, porque a rampa ia de 0,034 a
0,160 linear. Fechou em 0,052 → 0,122 com interpolação EASE.

**Cor de madeira sai da foto, não da cabeça.** Mediana por faixa de luminância nas 8 fotos:
escuro `#321e1d`, médio `#482c2b`, claro `#7c5d49` — matiz 10–26°, saturação 0,22–0,30.
Eu estava usando vermelho de saturação 0,33 e matiz 2°: virou mogno de novela.

**Distância de bump mata o normal.** 0,019–0,026 numa máscara de tijolo deixou a parede de
pedra **preta com linhas brancas**. Tem que ser 0,0012 / 0,0045 / 0,0060 encadeados.

**O plano de céu bloqueava a vista.** `ARX_ceu` estava em X 75,72 — na frente da cidade
(X 84–146). Virou X = 330, 9× em Y, 7× em Z, 22 m mais alto, com gradiente emissivo.

**Mapeamento de parede tem que valer pros dois normais.** A pedra está na **sala**, numa
placa com normal em **X**, vista pelo vão. O material mapeava assumindo normal em Y
(`Combine XYZ ← x, z`), e a textura degenerou em corduroy vertical. Solução que vale pras
duas orientações e é contínua entre placas coplanares:

```python
U = x + y     # numa parede de normal X, x é constante → U = const + y
V = z         # numa parede de normal Y, y é constante → U = x + const
```

Descoberto com raycast pela câmera, que é a forma honesta de saber o que está em cada pixel:

```python
ok,loc,nor,idx,obj,mw = S.ray_cast(dg, cam.matrix_world.translation, dw)
```

### Custo de render (cena de ~740 objetos + ~2000 quads de folha)

| Tentativa | Resultado |
|---|---|
| 2 renders 1000×667 taa 14 numa operação | **EXECUTION_TIMEOUT** (300 s) |
| 1 render 1000×667 taa 8 | ~3 min, passa |

Regra nova: **um render por operação**.

### Revisões
45 → 46 (`mesa-cavalete-01`) → 47 (`janela-losango-01`) → 48 (`cadeira-colonial-01`)
→ 49 (`copa-madeira-pedra-vista-01`) → 51 (`copa-vista-pedra-02`) → 53 (`copa-ceu-pedra-03`)
→ 55 (`copa-mad-pedra-04`) → **57 (`copa-mad-contraste-01`)**

### Pendência que sobrou
🔴 **Altura da janela da copa** — trena do peitoril ao topo do vão. É a única medida que
falta neste cômodo. Está modelada em 1,30.

### Correção da noite de 08/12 — duas fotos do Alceu mudaram três acabamentos

Ele mandou duas fotos noturnas: a sala inteira, e a copa vista da sala pelo vão.

| O que eu tinha | O que é |
|---|---|
| Pedra na parede da sala | **Pedra na parede X = 60,00, em frente à janela** |
| Pedra na parede da cozinha | Cozinha é reboco branco com rodapé |
| Sala verde inteira | Sala **bicolor**: creme em cima, terracota embaixo, divisa a 1,18 m |
| Espessura do vão laranja | Espessura do vão **branca**, igual à copa |
| Madeira marrom | **Mogno vermelho envernizado** |
| Piso cinza fosco | **Porcelanato creme polido**, espelhado |

A pedra fecha com o que ele tinha dito em texto: *"a parede onde a janela se encontra tem a
mesma largura que a parede de pedra, e altura também"*. São as duas paredes paralelas de
2,22 × 2,97. Olhando da sala pelo vão, a pedra aparece **à esquerda**, correndo pro fundo
até a porta da cozinha — exatamente como na foto.

Lição: **duas respostas em texto não substituem uma foto do espaço.** Eu perguntei
"onde fica a pedra" com três opções e nenhuma era a certa; a foto resolveu em 10 segundos.

Câmera nova `CAM_copa_vao` em (61,10, −2,60, 1,55), lente 24, rz 0 — repete o enquadramento
da foto dele, pra poder comparar lado a lado.

Material novo `ARE_sala_bicolor`: `Geometry.Position → Separate XYZ → Z → Greater Than(1,18)
→ Mix` entre terracota (0,520 0,210 0,125) e creme (0,720 0,620 0,530). Resolve pintura em
faixa sem cortar a malha.

### Revisões
62 → 63 → 64 → 65 → 66 → 67 → 68 → **69**

---

## Rodada 08/12 (noite) — Black Nouveau nos três cômodos

Pedido do Alceu: *"faça um design de interiores nessa casa no Black Noveau"*, com as escolhas
dele: os três em sequência, direção preto e latão com vitral âmbar, só o executável com
orçamento, e mantendo a mesa de mogno com as 4 cadeiras, a parede de pedra e o piso creme.

Revisões 70 → 80. Zero crédito.

### O que o 3D ganhou

| Rev | O que entrou |
|---|---|
| 70-72 | estúdio: casca preto/osso/latão, chicotes, vitral, mesa, Thonet, aparador, pendente |
| 73-75 | correção do vitral e da cúpula |
| 76-77 | sala: casca, escada preta com corrimão, namoradeira, mesa oval, abajur, cortinas |
| 78-80 | quarto: cabeceira preta, cama de ripas com crista de latão, criados, arandelas |

### Três erros e o que eles ensinaram

**1. Os discos do vitral saíram pretos — e não eram os discos.**
Troquei o material duas vezes, subi emissão até 3,4, e continuavam pretos. O raycast mostrou
que o que estava no pixel era `NVE_vit_aro_0/1/2`: eu tinha feito os aros de latão como
**discos cheios**, não como anéis, e eles cobriam o vidro inteiro. Metal escuro na frente de
uma janela estourada = preto.
→ *Antes de mexer no material pela terceira vez, perguntar ao raycast o que está no pixel.*
É a terceira vez neste projeto que o raycast resolve em 10 segundos o que duas rodadas de
palpite não resolveram.

**2. A cúpula do pendente saía branca com emissão 3,6.**
Emissão acima de 1,0 satura o canal vermelho e o view transform devolve branco. Com 0,85 e a
cor (0,92 / 0,33 / 0,045) ela lê âmbar.
→ *Pra cor de luz emissiva, força abaixo de 1,0 e deixa a luz de verdade iluminar.*

**3. `EST_nv_osso` tinha sumido.** Material sem usuário é limpo no checkpoint. Agora todo
script cria o material se ele não existir, em vez de buscar pelo nome e quebrar.

### A decisão de projeto que carrega tudo

**Preto só até 2,10 m**, na linha da verga da porta, com osso acima e um friso de latão de
2 cm na divisa. Um cômodo de 2,97 m pintado de preto do chão ao teto fecha. A faixa clara em
cima é o que deixa respirar — e a linha de latão é o movimento de maior efeito por real gasto
do projeto inteiro.

No quarto a dose cai de novo: preto **só** na parede da cabeceira.

### O que ficou de fora

- Painéis acústicos do estúdio (estão no orçamento, não no 3D)
- A pedra da copa ainda lê como tijolinho, não como pedra empilhada
- A porta da cozinha no fim da passagem da copa continua um vão vazio
- Altura da janela da copa: ainda a única medida que falta naquele cômodo

---

## Rodada 08/12 (fim da noite) — fechando as pendências

Revisões 81 → 85.

| O que estava pendente | O que foi feito |
|---|---|
| Pedra da copa lia como tijolinho | refeita: era **9,8 × 4,8 cm** (isso é pastilha). Agora 47 × 16,8 com uma segunda fiada de 31,5 × 11,2 misturada **em manchas** por ruído, não meio a meio |
| Porta da cozinha era um vão vazio | porta com batente, guarnição, soleira, folha entreaberta a 30° com duas almofadas e maçaneta dos dois lados; e um pedaço de cozinha atrás (bancada, armário, aéreo) pra não ser um buraco preto |
| Painéis acústicos "faltando" no estúdio | **já estavam lá** desde a revisão 71. A câmera é que nunca olhou pra aquela parede. Erro meu de leitura, não do modelo |
| Escada da sala nunca apareceu | câmera nova `CAM_sala_esc` |

### O erro que eu cometi duas vezes na mesma noite

Fiz **moldura como chapa cheia**. Duas vezes:

1. `NVE_vit_aro_0/1/2` — os aros de latão do vitral eram discos cheios cobrindo o vidro.
   Resultado: três círculos pretos na janela. Gastei dois renders mexendo no material do
   vidro antes de dar um raycast e descobrir que o vidro nem estava no pixel.
2. `NVE_panq_0/1/2` — as molduras dos painéis acústicos eram chapas cheias cobrindo o feltro.
   Resultado: três retângulos dourados no lugar de três painéis verdes.

→ **Regra: anel, aro, moldura e caixilho se constroem vazados desde o primeiro vértice.**
Desenhar a chapa cheia e contar que o que está atrás apareça não funciona — e o sintoma
(uma cor errada numa superfície) parece problema de material, que é justamente o lugar
errado pra procurar.

### Ainda em aberto

- 🔴 **Altura da janela da copa** — do peitoril ao topo do vão. É a única medida que falta
  naquele cômodo, e só sai com a sua trena.
- 🔴 **Confirmar o pé-direito de 2,97** numa medida na sala.
- As outras 6 medidas da `FICHA-DE-MEDIDAS.md`, e a orientação solar de cada janela.
- Ventilador de teto da sala.

---

## Rodada 09/12 — a sala estava errada: medição por foto calibrada e reconstrução

Revisões 85 → 92.

### O erro

A sala estava no modelo com **3,79 × 4,60 m e teto reto de 2,97**. O 4,60 vinha de uma
estimativa de vídeo de 04/12 e nunca foi medido; o 2,97 era da copa. Com as duas fotos
noturnas de 08/12 lado a lado com o render, a escada não fechava com o vão. Em vez de
empurrar parede no olho, medi.

### O método

Cinco fotos do Galaxy S25 tratadas como câmera calibrada:

1. Segmentos de reta → três pontos de fuga → rotação da câmera por mínimos quadrados.
2. Posição da câmera pela régua do vão sala ↔ copa.
3. Cada ponto medido é um raio da câmera cortando um plano conhecido.
4. Foco da câmera principal: 2650 px em 4000 px. Duas fontes independentes concordam
   (sensor e o piso da foto L11, que só fica quadrado nesse valor).

O que fechou sem forçar: a parede da janela em três fotos independentes (2,565 · 2,58 ·
2,58), a linha da pintura em quatro (1,555 a 1,57), o ventilador triangulado por duas
(4 cm entre os raios), o piso quadrado (61,3 × 61,4).

### O que mudou

| | antes | medido |
|---|---|---|
| Sala | 3,79 × 4,60, teto 2,97 | **3,29 × 3,65**, teto inclinado **3,71 → 2,88** |
| Linha da pintura | 1,18 | **1,56** |
| Janela da sala | 1,50 | **1,35 × 1,43**, peitoril 0,985 |
| Porta de entrada | em outra parede | **mesma parede da janela**, 0,71 × 2,01, abre pra dentro |
| Escada | 3 degraus no meio da parede | **4 espelhos de 17,25 cm no canto**, 0,86 de largura, corrimão de tubo sobre 3 balaústres |
| Vão sala ↔ copa | 1,60 × 2,20 | **1,85 × 2,08** |
| Copa | 2,22 × 2,22 | **2,05 × 2,22** |
| Passagem da cozinha | com dente e porta entreaberta | **colada na pedra, sem porta** |
| Luz | pendente e plafon | **ventilador de teto com globo**, na sala e na copa |

### Como foi reconstruído

| Revisão | O quê |
|---|---|
| 86 | casca nova da sala e da copa em cima das medidas: paredes, teto inclinado, vãos, escada, corrimão, piso de 61,4 cm contínuo |
| 87 | 147 objetos do que existe lá: janela de correr com grade de losango, porta de entrada com vidro âmbar e grade, interfone com fio, campainha, tomadas, dois ventiladores, sofá preto, estante, o teste de tinta verde, cozinha ao fundo (bancada, janela, porta dos fundos) |
| 88 | Black Nouveau da sala em cima da casca certa, 92 objetos `SNV_` |
| 89 | ajuste depois do primeiro render em Cycles: película da janela removida, almofadas refeitas, abajur e LED em 2700 K, sofá sem véu cinza |
| 90 | TV 34 cm pro lado da escada (mais de frente pro sofá), abajur no canto, verde do teste igual ao da foto de dia |
| 91 | câmera `CAM_sala_a` tirada de trás do abajur, `CAM_sala_b` como câmera ativa do arquivo, almofadas mais cheias, sofá com menos véu, função `tinta()` na `CASA_lib` |
| 92 | `tinta(linha=…)` leva junto o friso de latão, os chicotes e as sementes (antes o friso ficava parado em 1,56). Nada visível muda: os renders 67 e 71 a 80 são da revisão 91 e continuam valendo |

**Conferência:** render do ponto de vista das fotos P1, L09 e L11, com as arestas do
render desenhadas em cima da foto. Paredes, linha da pintura, vão, quina da pedra, janela
da copa, escada, corrimão, balaústres e as duas aberturas da sala caem no lugar.
Ver `renders/67-conferencia-foto-x-3d.jpg` (a foto P1, refeita na revisão 91 já com o sofá,
a estante e o interfone de hoje).

### O interruptor antes/depois

A sala tem dois estados no mesmo arquivo, trocados por uma função guardada na própria cena
(bloco de texto `CASA_lib`):

```python
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
estado('atual')     # como está hoje: terracota, corrimão branco, estante, teste verde
estado('nouveau')   # o projeto: barrado preto, friso, chicotes, móveis, corrimão latão
```

Prefixo `SNV_` = só existe no Nouveau. Prefixo `ATU_` = só existe no estado atual.
O sofá `SOF_` existe nos dois e anda 12 cm pra frente no Nouveau.
O estado salvo na revisão 92 é o **nouveau**.

Teste de tinta, na mesma biblioteca (cor em hexadecimal, sempre **depois** do `estado()`):

```python
tinta(baixo='1E5A33')    # barrado
tinta(cima='EAE2D4')     # parte de cima e teto
tinta(linha=1.20)        # altura da divisa, em metros (o friso e os chicotes vão junto)
tinta(linha=1.56)        # volta pra divisa que existe na casa
```

### O que o render mostrou sobre o projeto

- **O barrado preto tira luz.** Medido nos pares finais da revisão 91 (câmeras B e A, sete
  regiões de parede clara e teto, luminância linear), com a mesma luz de dia e a mesma
  exposição: **13% mais escuro em média**, de 3% na parede que recebe a janela de frente a
  19–22% no teto e nos cantos que só têm luz rebatida, já com o abajur e a fita de LED
  acesos. Com a película âmbar na faixa de cima da janela a perda passava de 25%: por isso
  a janela **não** leva película.
- **O vitral da sala já existe: é a porta de entrada.** A película âmbar na janela, que eu
  tinha posto, competia com ela. Saiu.
- **O corrimão envelopado em latão** aparece em primeiro plano de quem entra pela copa.
  É o gesto mais barato da sala (R$ 40 a 90).

### Três coisas que aprendi sobre a ferramenta

1. **EEVEE ficou lento demais** com 970 objetos: 960 × 640 com 8 amostras levou 202 e 290 s,
   no limite de 300 s por operação. **Cycles com tempo fixo** (`render_c`, 95 a 170 s,
   denoise) é previsível e mais fiel.
2. **Operação na fila expira em ~8 min.** No máximo dois renders na fila por vez.
3. `bound_box` de objeto **não atualiza** depois de mexer nos vértices dentro do mesmo
   script. Pra conferir posição depois de deslocar malha, ler os vértices.

### Ainda em aberto

- 🔴 **Largura do vão sala ↔ copa** com trena (hoje 1,85). É a régua de tudo.
- 🔴 Largura da copa (2,05), comprimento da sala (3,65), teto nos quatro cantos, janela (1,35).
- Estúdio e quarto continuam em estimativa de ±15%.
- Sofá e estante com tamanho estimado pela foto.
- A cozinha ao fundo é esquemática.
- O teste de tinta verde foi modelado só no trecho que aparece na foto de 05/12.
- Orientação solar: o ângulo do sol ainda é escolha estética.

---

## 29/12/2026 — estúdio refeito, Black Nouveau fora (revisões 93 a 98)

O Alceu mudou a direção: nada de decoração agora, a casa inteira só com o que ele tem ou
consegue comprar, construída em cima das fotos reais. O estúdio veio primeiro.

- **Geometria nova.** A antiga (3,40 × 3,60, teto reto) estava errada. As fotos mostram dois
  trechos separados por viga e pilares: 2,88 × 5,10. Régua: o ladrilho de 36 cm a 45°, aferido
  com as duas medidas de trena. Números e fontes em `levantamento/FICHA-DE-MEDIDAS.md`.
- **Dois estados**, na `CASA_lib`: `estudio('hoje')` e `estudio('proposta')`. Prefixo `ES_` =
  sempre, `EH_` = só hoje, `EP_` = só proposta. `planta(True)` tira teto e viga pra ver de cima.
  `so_luz('LGT_est')` deixa acesas só as luzes do estúdio.
- **Paramétrico.** O bloco de texto `ES_build` tem a tabela `MED` no topo. Pra corrigir uma medida:

```python
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
exec(bpy.data.texts['ES_build'].as_string(), globals())
constroi_estudio({**MED, 'HE': 3.70})
```

- **Black Nouveau removido** da casa inteira: 226 objetos. Volta pela revisão 92 ou pelo commit
  `a5d9f2e`. O barrado da sala voltou pro terracota.

### Em aberto

- 🔴 **Pé-direito do estúdio**: ele mediu 3,70, as fotos dão 3,15. Ficou 3,15.
- 🔴 **Quarto**: a lateral é 0,87 maior que a do estúdio; o modelo tem 3,40. Refazer.
- Sala: ajustar pra 3,80 × 3,30 e teto 3,62 → 3,00, e trocar os móveis pelos das fotos novas.
- Cozinha: 4 fotos recebidas, ainda esquemática no modelo.
- Mesa, armário e as prateleiras que ele já tem: tamanho estimado, não medido.

## 29/12/2026: chroma no estúdio e sala com as coisas de verdade

- Estúdio ganhou o estado `gravacao`: tecido 3 × 5 m, sofá e cadeira fora do quadro, câmera em
  `CAM_est_filma` (24 mm, 1,43 m) e duas figuras de 1,75 m em profundidades diferentes.
- Armário e estante foram pro fundo. Testei também com eles na parede da porta: o tecido perde 42 cm
  de profundidade e tapa o acesso aos dois.
- Sala passou pras medidas de trena (3,80 de comprimento, teto de 3,62 a 3,00) com os móveis das fotos.
- A pedido dele, sala proposta em verde musgo com papel de madeira na parede da TV
  (`tinta_sala('musgo')`; `'atual'` volta a cor de hoje). Os renders da proposta têm +0,45 de exposição
  pra compensar as paredes escuras: a sala de verdade fica mais escura que hoje.
- Montado e salvo no Blender 5.2 local, sem passar pela nuvem.

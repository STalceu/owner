# Render final na sua placa (RTX 3070)

Na nuvem não tem placa de vídeo: os renders de `renders/` são prévias de 1000 px feitas em
CPU. A imagem final sai aqui.

## O que tem nesta pasta

| Arquivo | O que é |
|---|---|
| `casa-nova.blend` | a casa inteira (971 objetos), revisão 92 da nuvem, salva no **Blender 5.2** |
| `render_final.py` | liga o Cycles na GPU e renderiza a sala antes e depois |
| `construcao/` | os 7 scripts que montaram a sala e a copa em 09/12 (registro, não precisa rodar) |

## O que precisa no seu PC

Só o **Blender 5.2 ou mais novo**. Arquivo de 5.2 não abre em Blender mais antigo.
Nada mais: sem add-on, sem HDRI, sem textura baixada.

**Se o seu Blender for mais antigo, me fala antes de instalar.**

## Como rodar

Abre o terminal na pasta `blender/` e roda, nesta ordem:

**1. Teste rápido** (960 px, 64 amostras). Serve pra ver se a placa está sendo usada: a
primeira linha do resultado tem que dizer `OPTIX: ... RTX 3070`.

```
blender casa-nova.blend -b -P render_final.py -- --teste --cam CAM_sala_b
```

**2. A sala inteira**: 3 câmeras × antes e depois, mais a copa. São 7 imagens de
3000 × 2000.

```
blender casa-nova.blend -b -P render_final.py
```

As imagens caem em `blender/render-final/`. No fim o script lista o tempo de cada uma.
Não rodei na sua placa, então não sei o tempo; o teste do passo 1 dá a medida.

Se `blender` não for reconhecido no terminal, usa o caminho completo, por exemplo
`"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`.

## Testar tinta antes de comprar

O barrado da sala, a parte de cima e a altura da divisa trocam por linha de comando.
A cor vai em hexadecimal, sem o `#`:

```
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sala_b --barrado 1E5A33
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sala_b --barrado 16130F --cima EAE2D4
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sala_b --estado atual --barrado ABD98F
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sala_b --barrado 1E5A33 --linha 1.20
```

O terceiro exemplo pinta o barrado inteiro com o verde do teste que já está na parede,
mantendo os móveis de hoje. O quarto baixa a divisa pra 1,20 m com barrado verde-garrafa:
a prévia dele está em `../renders/81-teste-de-tinta-exemplo.png`.

Cada teste sai com a cor no nome do arquivo (`01-sala_b-nouveau-b1E5A33-l1.2.png`), então
dá pra rodar vários e comparar depois.

Dentro do Blender (aba Scripting) é a mesma coisa, com a cor em hexadecimal:

```python
import bpy
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
estado('nouveau')              # ou estado('atual'): troca os móveis e a tinta de uma vez
tinta(baixo='1E5A33')          # só o barrado
tinta(cima='EAE2D4')           # parte de cima e teto
tinta(linha=1.20)              # altura da divisa, em metros
```

O `estado()` repõe a cor do barrado daquele estado, então chama o `tinta()` depois dele.
Mudar a divisa leva junto o friso de latão e os chicotes, que nascem dela; o espelho e os
móveis ficam onde estão. `tinta(linha=1.56)` devolve a divisa pra altura que existe na casa.
Pra ver a cor na hora, liga a vista renderizada (tecla Z, opção Rendered) com a câmera
`CAM_sala_b`, que já vem ativa no arquivo.

## Câmeras da sala

| Câmera | De onde olha |
|---|---|
| `CAM_sala_b` | do vão da copa pra parede do fundo: espelho, console, porta âmbar (a vista principal) |
| `CAM_sala_a` | da parede do fundo pra copa e pra janela: sofá, cortina, mesa ao fundo |
| `CAM_sala_c` | do outro canto do fundo pra escada: aparador, TV, corrimão |
| `CAM_copa_a` | da sala pra copa, do ponto da sua foto |
| `CAM_foto_P1`, `CAM_foto_L09`, `CAM_foto_L11` | os pontos exatos de três fotos suas, pra comparar foto × 3D |

Todas niveladas (verticais retas), lente de 21 a 24 mm, a 1,42–1,45 m do piso.

## Opções

| Opção | Padrão | Pra quê |
|---|---|---|
| `--lista sala` / `tudo` | `sala` | `tudo` inclui estúdio e quarto |
| `--cam NOME` | — | uma câmera só |
| `--estado atual` / `nouveau` | os dois | só o antes ou só o depois |
| `--largura` | 3000 | largura em pixels (a altura é 2/3) |
| `--amostras` | 1500 | teto de amostras |
| `--ruido` | 0.01 | o Cycles para quando o ruído cai abaixo disso |
| `--exposicao` | 0 | pontos de exposição, pra clarear ou escurecer |
| `--falsas` | 0.35 | força das luzes de preenchimento (ver abaixo) |
| `--agx` | desligado | troca a gestão de cor pra AgX |
| `--exr` | desligado | salva EXR multicamada com Cryptomatte pra pós |
| `--cpu` | desligado | força CPU |

## Três coisas pra saber

- **Gestão de cor.** A cena foi afinada em *Khronos PBR Neutral*, que mostra a cor da
  tinta como ela é. Pra teste de tinta é o certo. `--agx` dá um resultado mais de foto,
  com as cores um pouco mais lavadas.
- **Luzes de preenchimento.** A cena tem luzes de apoio (`*_reb`, `*_teto`, `*_piso`) que
  serviam pra prévia rápida. No Cycles o rebote é calculado de verdade, então o script
  baixa essas luzes pra 35%. Se a imagem final ficar escura, sobe `--exposicao` em vez de
  mexer nelas.
- **Sol.** O ângulo do sol é escolha minha, não a orientação real da casa. Quando você
  medir com a bússola do celular pra que lado a janela da sala olha, eu acerto.

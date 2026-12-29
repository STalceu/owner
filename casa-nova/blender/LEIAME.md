# Render final na sua placa (RTX 3070)

Na nuvem não tem placa de vídeo: os renders de `renders/` são prévias de 1000 px feitas em
CPU. A imagem final sai aqui.

## O que tem nesta pasta

| Arquivo | O que é |
|---|---|
| `casa-nova.blend` | a casa inteira (estúdio, sala e cozinha com as coisas de verdade), salva no **Blender 5.2** |
| `render_final.py` | liga o Cycles na GPU e renderiza o estúdio (hoje, proposta e dia de gravar) e a sala (hoje e proposta) |
| `construcao/` | os scripts que montaram a sala, a copa e o estúdio (registro, não precisa rodar) |

## O que precisa no seu PC

Só o **Blender 5.2 ou mais novo**. Arquivo de 5.2 não abre em Blender mais antigo.
Nada mais: sem add-on, sem HDRI, sem textura baixada.

**Se o seu Blender for mais antigo, me fala antes de instalar.**

## Como rodar

Abre o terminal na pasta `blender/` e roda, nesta ordem:

**1. Teste rápido** (960 px, 64 amostras). Serve pra ver se a placa está sendo usada: a
primeira linha do resultado tem que dizer `OPTIX: ... RTX 3070`.

```
blender casa-nova.blend -b -P render_final.py -- --teste --cam CAM_est_porta
```

**2. O estúdio**: planta e 3 vistas de dentro, hoje e proposta, mais o dia de gravar. São 10 imagens de 3000 px.

```
blender casa-nova.blend -b -P render_final.py
```

As imagens caem em `blender/render-final/`. No fim o script lista o tempo de cada uma.
Não rodei na sua placa, então não sei o tempo; o teste do passo 1 dá a medida.

Se `blender` não for reconhecido no terminal, usa o caminho completo, por exemplo
`"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`.

**3. A sala** (6 imagens), **a cozinha** (6 imagens) e **o estúdio em verde musgo**:

```
blender casa-nova.blend -b -P render_final.py -- --lista cozinha
blender casa-nova.blend -b -P render_final.py -- --lista sala
blender casa-nova.blend -b -P render_final.py -- --estado proposta --estudio musgo
```

## Testar tinta antes de comprar

O barrado da sala, a parte de cima e a altura da divisa trocam por linha de comando.
A cor vai em hexadecimal, sem o `#`:

```
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sal_tv --barrado 1E5A33
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sal_tv --barrado 16130F --cima EAE2D4
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sal_tv --barrado ABD98F
blender casa-nova.blend -b -P render_final.py -- --cam CAM_sal_tv --barrado 1E5A33 --linha 1.20
```

O terceiro exemplo pinta o barrado inteiro com o verde do teste que já está na parede,
mantendo os móveis de hoje. O quarto baixa a divisa pra 1,20 m com barrado verde-garrafa:
a prévia dele está em `../renders/81-teste-de-tinta-exemplo.png`.

Cada teste sai com a cor no nome do arquivo (`01-sal_tv-hoje-b1E5A33-l1.2.png`), então
dá pra rodar vários e comparar depois.

Dentro do Blender (aba Scripting) é a mesma coisa, com a cor em hexadecimal:

```python
import bpy
exec(bpy.data.texts['CASA_lib'].as_string(), globals())
estudio('proposta')            # ou 'hoje', ou 'gravacao' (tecido verde esticado): estúdio e sala
tinta_estudio('musgo')         # ou 'creme'
tinta_sala('musgo')            # verde musgo + papel de madeira na TV; 'atual' = cor de hoje
tinta(baixo='1E5A33')          # só o barrado
tinta(cima='EAE2D4')           # parte de cima e teto
tinta(linha=1.20)              # altura da divisa, em metros
```

`tinta(linha=1.56)` devolve a divisa pra altura que existe na casa.
Pra ver a cor na hora, liga a vista renderizada (tecla Z, opção Rendered) com a câmera
`CAM_sal_tv`, que já vem ativa no arquivo.

## Câmeras do estúdio

| Câmera | De onde olha |
|---|---|
| `CAM_est_planta` | de cima, sem teto |
| `CAM_est_porta` | do fundo pra porta (a mesma vista da sua foto) |
| `CAM_est_entrada` | da porta pro fundo |
| `CAM_est_mesa` | da entrada pra mesa |

## Câmeras da sala

| Câmera | De onde olha |
|---|---|
| `CAM_sal_tv` | do vão da copa pra parede do fundo |
| `CAM_sala_a` | da parede do fundo pra copa e pra janela |
| `CAM_sala_c` | do outro canto do fundo pra escada |
| `CAM_copa_a` | da sala pra copa, do ponto da sua foto |
| `CAM_foto_P1`, `CAM_foto_L09`, `CAM_foto_L11` | os pontos exatos de três fotos suas, pra comparar foto × 3D |

Todas niveladas (verticais retas), lente de 21 a 24 mm, a 1,42–1,45 m do piso.

## Opções

| Opção | Padrão | Pra quê |
|---|---|---|
| `--lista estudio` / `sala` / `tudo` | `estudio` | qual cômodo |
| `--cam NOME` | — | uma câmera só |
| `--estado hoje` / `proposta` | os dois | só no estúdio |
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

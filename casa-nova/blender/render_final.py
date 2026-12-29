"""
Render final da casa nova em Cycles, na GPU.

Precisa so do Blender 5.2 ou mais novo e deste arquivo. Nao baixa nem instala nada.

Na pasta onde estao este script e o casa-nova.blend:

  blender casa-nova.blend -b -P render_final.py -- --teste
      teste rapido (960 px, 64 amostras) so pra ver se a placa esta sendo usada

  blender casa-nova.blend -b -P render_final.py
      o estudio: planta e 3 vistas de dentro, hoje e proposta, mais o dia de gravar (10 imagens, 3000 px)

  blender casa-nova.blend -b -P render_final.py -- --cam CAM_est_porta --estado proposta
      uma imagem so

  blender casa-nova.blend -b -P render_final.py -- --lista tudo
      todas as cameras da casa

  blender casa-nova.blend -b -P render_final.py -- --cam CAM_sal_tv --barrado 1E5A33
      testa outra tinta no barrado da sala (cor em hexadecimal, sem o #)

  blender casa-nova.blend -b -P render_final.py -- --cam CAM_est_filma --estado gravacao
      o tecido verde visto pela camera

Opcoes: --estudio musgo (tinta do estudio)
        --largura 3000  --amostras 1500  --ruido 0.01  --exposicao 0.0
        --falsas 0.35 (forca das luzes de preenchimento)  --agx  --exr  --cpu
        --saida PASTA (padrao: pasta render-final ao lado do .blend)
        --barrado HEX  --cima HEX  --linha 1.56   (teste de tinta na sala)
"""
import argparse
import os
import sys
import time

import bpy

ESTUDIO = [(c, e) for c in ("CAM_est_planta", "CAM_est_porta", "CAM_est_entrada", "CAM_est_mesa")
           for e in ("hoje", "proposta")]
ESTUDIO += [("CAM_est_planta", "gravacao"), ("CAM_est_filma", "gravacao")]
SALA = [(c, e) for c in ("CAM_sal_planta", "CAM_sal_tv", "CAM_sal_sofa") for e in ("hoje", "proposta")]
COZINHA = [(c, e) for c in ("CAM_coz_planta", "CAM_coz_pia", "CAM_coz_janela") for e in ("hoje", "proposta")]
SUFIXO_FALSAS = ("_reb", "_piso", "_teto", "_rebote")
VIDROS_DE_JANELA = ("EST_vidro", "EST_vidro_marrom")


def ler_opcoes():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(prog="render_final.py")
    p.add_argument("--lista", default="estudio", choices=["estudio", "sala", "cozinha", "tudo"])
    p.add_argument("--cam", default=None, help="uma camera so, ex.: CAM_sal_tv")
    p.add_argument("--estado", default=None, choices=["hoje", "proposta", "gravacao"],
                   help="gravacao = estudio com o tecido verde esticado")
    p.add_argument("--estudio", default="creme", choices=["creme", "musgo"], help="tinta do estudio")
    p.add_argument("--largura", type=int, default=3000)
    p.add_argument("--amostras", type=int, default=1500)
    p.add_argument("--ruido", type=float, default=0.01)
    p.add_argument("--exposicao", type=float, default=0.0)
    p.add_argument("--falsas", type=float, default=0.35)
    p.add_argument("--agx", action="store_true")
    p.add_argument("--exr", action="store_true")
    p.add_argument("--cpu", action="store_true")
    p.add_argument("--teste", action="store_true")
    p.add_argument("--saida", default=None)
    p.add_argument("--barrado", default=None, help="cor da parte de baixo da sala, ex.: 16130F")
    p.add_argument("--cima", default=None, help="cor da parte de cima e do teto da sala")
    p.add_argument("--linha", type=float, default=None, help="altura da divisa, em metros")
    return p.parse_args(argv)


def cor_hex(texto):
    """'#16130F' -> cor linear do Blender."""
    h = texto.strip().lstrip("#")
    if len(h) != 6:
        raise SystemExit(f"cor invalida: {texto!r} (use 6 digitos, ex.: 16130F)")

    def linear(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return tuple(linear(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4)) + (1.0,)


def testar_tinta(op):
    """Troca a tinta da sala sem mexer em mais nada. Roda depois do estado()."""
    mat = bpy.data.materials.get("SAL_bicolor")
    if mat is None:
        return
    nos = mat.node_tree.nodes
    if op.barrado:
        nos["BICOLOR"].inputs[6].default_value = cor_hex(op.barrado)
    if op.cima:
        nos["BICOLOR"].inputs[7].default_value = cor_hex(op.cima)
        teto = bpy.data.materials.get("SAL_teto")
        if teto is not None and teto.node_tree is not None:
            for no in teto.node_tree.nodes:
                if no.type == "BSDF_PRINCIPLED" and not no.inputs["Base Color"].is_linked:
                    no.inputs["Base Color"].default_value = cor_hex(op.cima)
    if op.linha:
        nos["CORTE"].inputs[1].default_value = op.linha


def tenta(obj, prop, valor):
    """Nome de propriedade muda entre versoes do Blender: avisa e segue."""
    try:
        setattr(obj, prop, valor)
        return True
    except Exception as erro:
        print(f"[aviso] {prop} = {valor!r} nao aplicou: {erro}")
        return False


def ligar_gpu(cena, forcar_cpu):
    cena.render.engine = "CYCLES"
    if forcar_cpu:
        cena.cycles.device = "CPU"
        return "CPU (pedido)"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except Exception as erro:
        print(f"[aviso] preferencias do Cycles indisponiveis: {erro}")
        cena.cycles.device = "CPU"
        return "CPU"
    for tipo in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
        try:
            prefs.compute_device_type = tipo
        except Exception:
            continue
        try:
            prefs.refresh_devices()
        except Exception:
            try:
                prefs.get_devices()
            except Exception:
                pass
        placas = [d for d in prefs.devices if d.type == tipo]
        if placas:
            for d in prefs.devices:
                d.use = d.type == tipo
            cena.cycles.device = "GPU"
            return f"{tipo}: " + ", ".join(d.name for d in placas)
    try:
        prefs.compute_device_type = "NONE"
    except Exception:
        pass
    cena.cycles.device = "CPU"
    return "CPU (nenhuma placa encontrada)"


def configurar(cena, op):
    c = cena.cycles
    tenta(c, "use_adaptive_sampling", True)
    tenta(c, "adaptive_threshold", op.ruido)
    tenta(c, "samples", op.amostras)
    tenta(c, "time_limit", 0.0)
    tenta(c, "use_denoising", True)
    tenta(c, "denoiser", "OPENIMAGEDENOISE")
    tenta(c, "denoising_input_passes", "RGB_ALBEDO_NORMAL")
    if cena.cycles.device == "GPU":
        tenta(c, "denoising_use_gpu", True)
    for prop, valor in (
        ("max_bounces", 12), ("diffuse_bounces", 6), ("glossy_bounces", 6),
        ("transmission_bounces", 12), ("transparent_max_bounces", 32),
        ("caustics_reflective", False), ("caustics_refractive", False),
        ("sample_clamp_indirect", 8.0),
    ):
        tenta(c, prop, valor)
    tenta(cena.render, "use_persistent_data", True)

    # A cena foi afinada em Khronos PBR Neutral, que preserva a cor da tinta.
    if op.agx:
        tenta(cena.view_settings, "view_transform", "AgX")
        tenta(cena.view_settings, "look", "None")
    cena.view_settings.exposure = op.exposicao

    altura = int(round(op.largura * 2 / 3))
    cena.render.resolution_x = op.largura
    cena.render.resolution_y = altura
    cena.render.resolution_percentage = 100

    img = cena.render.image_settings
    tenta(img, "media_type", "IMAGE")
    if op.exr:
        tenta(img, "file_format", "OPEN_EXR_MULTILAYER")
        tenta(img, "color_depth", "16")
        camada = cena.view_layers[0]
        tenta(camada.cycles, "denoising_store_passes", True)
        tenta(camada, "use_pass_cryptomatte_object", True)
        tenta(camada, "use_pass_cryptomatte_material", True)
    else:
        tenta(img, "file_format", "PNG")
        tenta(img, "color_mode", "RGB")
        tenta(img, "color_depth", "16")


def acertar_luzes(biblioteca, op):
    """O mesmo tratamento da previa: luz nao aparece na camera, preenchimento
    reduzido (o Cycles calcula o rebote de verdade) e vidro de janela que deixa
    a luz passar."""
    for o in bpy.data.objects:
        if o.type != "LIGHT":
            continue
        tenta(o, "visible_camera", False)
        if o.name.endswith(SUFIXO_FALSAS):
            o.data.energy *= op.falsas
    vidro_sombra = biblioteca.get("vidro_sombra")
    for nome in VIDROS_DE_JANELA:
        m = bpy.data.materials.get(nome)
        if m is None or m.node_tree is None or vidro_sombra is None:
            continue
        if m.node_tree.nodes.get("SOMBRA_MIX") is None:
            vidro_sombra(m)


def montar_lista(op):
    def dois(cam):
        return [(cam, op.estado)] if op.estado else [(cam, "hoje"), (cam, "proposta")]

    if op.cam:
        return dois(op.cam) if op.cam.startswith(("CAM_est", "CAM_sal_", "CAM_coz_")) else [(op.cam, None)]
    if op.lista == "estudio":
        return [j for j in ESTUDIO if op.estado in (None, j[1])]
    if op.lista == "sala":
        return [j for j in SALA if op.estado in (None, j[1])]
    if op.lista == "cozinha":
        return [j for j in COZINHA if op.estado in (None, j[1])]
    lista = []
    for o in sorted(bpy.data.objects, key=lambda x: x.name):
        if o.type != "CAMERA" or o.name.startswith("CAM_foto"):
            continue
        lista += dois(o.name) if o.name.startswith(("CAM_est", "CAM_sal_", "CAM_coz_")) else [(o.name, None)]
    return lista


def main():
    op = ler_opcoes()
    if op.teste:
        op.largura, op.amostras, op.ruido = 960, 64, 0.05
    cena = bpy.context.scene

    texto = bpy.data.texts.get("CASA_lib")
    if texto is None:
        raise SystemExit("Este script roda em cima do casa-nova.blend (falta o bloco CASA_lib).")
    biblioteca = {}
    exec(texto.as_string(), biblioteca)
    exec(bpy.data.texts["SA_build"].as_string(), biblioteca)
    exec(bpy.data.texts["CZ_build"].as_string(), biblioteca)
    estudio, planta, planta_sala = biblioteca["estudio"], biblioteca["planta"], biblioteca["planta_sala"]
    biblioteca["tinta_estudio"](op.estudio)

    placa = ligar_gpu(cena, op.cpu)
    configurar(cena, op)
    acertar_luzes(biblioteca, op)

    pasta = op.saida or bpy.path.abspath("//render-final")
    os.makedirs(pasta, exist_ok=True)
    lista = montar_lista(op)
    ext = "exr" if op.exr else "png"
    print(f"\n== render final: {len(lista)} imagem(ns), {cena.render.resolution_x} x "
          f"{cena.render.resolution_y}, {op.amostras} amostras, {placa}")
    print(f"== saida: {pasta}\n")

    feitos = []
    for n, (cam, est) in enumerate(lista, 1):
        ob = bpy.data.objects.get(cam)
        if ob is None or ob.type != "CAMERA":
            print(f"[pulei] camera {cam} nao existe")
            continue
        if est:
            estudio(est)
        # cada comodo com as luzes dele: o sol do estudio nao entra nos outros
        no_estudio = cam.startswith("CAM_est")
        for o in bpy.data.objects:
            if o.type == "LIGHT":
                o.hide_render = o.name.startswith("LGT_est") != no_estudio
        de_cima = cam.endswith("_planta")
        planta(cam == "CAM_est_planta")
        planta_sala(cam == "CAM_sal_planta")
        if cam.startswith("CAM_coz_"):
            biblioteca["so_luz"](biblioteca["LUZ_COZ"])
            biblioteca["planta_coz"](cam == "CAM_coz_planta")
        else:
            biblioteca["planta_coz"](False)
            for o in bpy.data.objects:
                if o.name.startswith("LGT_czs_"):
                    o.hide_render = True
        if no_estudio:
            for o in bpy.data.objects:
                if o.type == "LIGHT" and not o.name.startswith("LGT_est"):
                    o.hide_render = True
        estreito = 0.6 if no_estudio else (1.07 if cam.startswith("CAM_coz_") else 0.88)
        cena.render.resolution_x = int(op.largura * estreito) if de_cima else op.largura
        cena.render.resolution_y = op.largura if de_cima else int(round(op.largura * 2 / 3))
        testar_tinta(op)
        cena.camera = ob
        marca = "".join(f"-{r}{str(v).lstrip('#')}" for r, v in
                        (("b", op.barrado), ("c", op.cima), ("l", op.linha)) if v)
        nome = f"{n:02d}-{cam[4:]}" + (f"-{est}" if est else "") + marca + f".{ext}"
        cena.render.filepath = os.path.join(pasta, nome)
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        dt = time.time() - t0
        feitos.append((nome, dt))
        print(f"[ok] {nome}  {dt / 60:.1f} min  (lente {ob.data.lens:.0f} mm, "
              f"camera a {ob.location.z:.2f} m)")

    print("\n== pronto")
    for nome, dt in feitos:
        print(f"   {nome:40s} {dt / 60:5.1f} min")
    return feitos


RESULTADO = main()

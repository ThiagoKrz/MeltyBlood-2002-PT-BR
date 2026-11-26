"""Gera as imagens traduzidas em PT-BR (Lote 8) em workflow/editavel/imagens/.

Preserva 100% os quadros, molduras, logos e subtitulos originais, substituindo
apenas as areas de texto ingles pelas equivalentes em PT-BR com fontes nitidas
e mascaras _M sincronizadas.
"""
from __future__ import annotations

import io
import sys
import tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
INTERNAL_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(INTERNAL_DIR))
import melty_archive as ma  # noqa: E402
import melty_ex3 as mx  # noqa: E402

SRC_DIR = ROOT / "imagens_para_traduzir"
OUT_DIR = ROOT / "editavel" / "imagens"
TEMPLATE_P = INTERNAL_DIR / "data04_template.p"
FATE_CAFE_LOGO = INTERNAL_DIR / "assets" / "fate_cafe_logo.png"

FONT_NARROW = r"C:\Windows\Fonts\ARIALN.TTF"
FONT_NARROW_BI = r"C:\Windows\Fonts\ARIALNBI.TTF"
FONT_NARROW_I = r"C:\Windows\Fonts\ARIALNI.TTF"
FONT_NARROW_B = r"C:\Windows\Fonts\ARIALNB.TTF"
FONT_GEORGIA = r"C:\Windows\Fonts\georgia.ttf"
FONT_GEORGIA_B = r"C:\Windows\Fonts\georgiab.ttf"
FONT_GEORGIA_BI = r"C:\Windows\Fonts\georgiaz.ttf"
FONT_TIMES = r"C:\Windows\Fonts\times.ttf"
FONT_TIMES_B = r"C:\Windows\Fonts\timesbd.ttf"
FONT_TIMES_BI = r"C:\Windows\Fonts\timesbi.ttf"

# Lote 8C: 22 telas de titulo de capitulo do Modo Historia (BG77..BG98)
BG_TITLES: list[tuple[str, str, str]] = [
    ("BG77", "Encontro e Retorno", "regular"),
    ("BG78", "A Filha de Atlas", "regular"),
    ("BG79", "A Alquimista de Atlas", "regular"),
    ("BG80", "Calor Intenso, Mentiras Espalhadas", "regular"),
    ("BG81", "Clamem, Suas Moscas", "regular"),
    ("BG82", "As Damas em Batalha", "regular"),
    ("BG83", "O Que É Isso?", "italic"),
    ("BG84", "Despedida Distante", "regular"),
    ("BG85", "Pecado Remanescente", "regular"),
    ("BG86", "Se Chamar Esse Nome à Noite", "regular"),
    ("BG87", "Aquele Chamado Caos", "regular"),
    ("BG88", "Aquele Chamado Nanaya", "regular"),
    ("BG89", "Na Cidade das Sombras", "regular"),
    ("BG90", "Avante, Nossa ○○○○ HISUI", "bold_italic"),
    ("BG91", "Verão Holográfico, Senhor das Mentiras", "regular"),
    ("BG92", "Senhor das Mentiras", "regular"),
    ("BG93", "Se o Amanhecer Despontar", "regular"),
    ("BG94", "Verão Holográfico", "regular"),
    ("BG95", "A Noite de TATARI", "regular"),
    ("BG96", "Conversa Fiada Tsukihime", "regular"),
    ("BG97", "O Inimigo Mais Forte", "regular"),
    ("BG98", "O Verdadeiro Inimigo Mais Forte", "regular"),
]


def _pick_font(style: str, size: int) -> ImageFont.FreeTypeFont:
    path = {
        "regular": FONT_NARROW,
        "italic": FONT_NARROW_I,
        "bold": FONT_NARROW_B,
        "bold_italic": FONT_NARROW_BI,
    }[style]
    return ImageFont.truetype(path, size)


def _max_horizontal_run(row: np.ndarray) -> int:
    best = cur = 0
    for v in row:
        if v:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


def _load_from_template(td: Path, ex3_name: str) -> Image.Image:
    _, bmp = mx.decode_ex3_to_bmp((td / ex3_name).read_bytes())
    return Image.open(io.BytesIO(bmp)).convert("RGB")


def _draw_shadowed_text(
    draw_main: ImageDraw.ImageDraw,
    draw_mask: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    font: ImageFont.FreeTypeFont,
    fg: tuple[int, int, int] = (255, 255, 255),
    shadow: tuple[int, int, int] = (0, 0, 0),
) -> None:
    x, y = xy
    # Thick outline/shadow matching Melty Blood's OPTION/WIN_MES style
    for dx in (-1, 0, 1, 2):
        for dy in (-1, 0, 1, 2):
            if dx == 0 and dy == 0:
                continue
            draw_main.text((x + dx, y + dy), text, fill=shadow, font=font)
            draw_mask.text((x + dx, y + dy), text, fill=(255, 255, 255), font=font)
    draw_main.text((x, y), text, fill=fg, font=font)
    draw_mask.text((x, y), text, fill=(255, 255, 255), font=font)


def build_bg_title_cards() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for stem, title_pt, style in BG_TITLES:
        src = SRC_DIR / "8C_historia_textos" / f"{stem}.png"
        im = Image.open(src).convert("RGB")
        arr = np.array(im)
        is_white_bg = bool(arr[10, 10, 0] > 128)
        bg_color = (255, 255, 255) if is_white_bg else (0, 0, 0)
        fg_color = (0, 0, 0) if is_white_bg else (255, 255, 255)

        fg = (arr.mean(axis=2) < 128) if is_white_bg else (arr.mean(axis=2) > 40)

        box_top = None
        for y in range(235, 280):
            if _max_horizontal_run(fg[y]) >= 90:
                box_top = y
                break
        if box_top is None:
            box_top = 252

        band = fg[box_top - 42 : box_top - 3, :]
        col_any = band.any(axis=0)
        runs: list[tuple[int, int]] = []
        in_run = False
        s = 0
        for x, v in enumerate(col_any):
            if v and not in_run:
                s = x
                in_run = True
            elif not v and in_run:
                runs.append((s, x - 1))
                in_run = False
        if in_run:
            runs.append((s, len(col_any) - 1))

        slash_end = 356 if stem == "BG90" else runs[1][1]
        erase_x0 = slash_end + 2
        draw = ImageDraw.Draw(im)
        draw.rectangle([erase_x0, box_top - 48, 639, box_top - 2], fill=bg_color)

        max_w = 630 - (slash_end + 4)
        font_size = 28 if style != "bold_italic" else 26
        while font_size >= 15:
            font = _pick_font(style, font_size)
            bbox = draw.textbbox((0, 0), title_pt, font=font)
            if (bbox[2] - bbox[0]) <= max_w:
                break
            font_size -= 1

        bbox = draw.textbbox((0, 0), title_pt, font=font)
        tx = slash_end + 4
        ty = box_top - 6 - bbox[3]
        draw.text((tx, ty), title_pt, fill=fg_color, font=font)

        im.save(OUT_DIR / f"{stem}.png")
        count += 1
    return count


def build_novel_opt_m(td: Path) -> None:
    im = _load_from_template(td, "NOVEL_OPT_M.EX3")
    draw = ImageDraw.Draw(im)

    draw.rectangle([0, 0, 511, 385], fill=(0, 0, 0))
    draw.rectangle([385, 480, 511, 511], fill=(0, 0, 0))

    f_menu = ImageFont.truetype(FONT_TIMES, 21)
    f_body = ImageFont.truetype(FONT_TIMES, 19)
    f_small = ImageFont.truetype(FONT_TIMES, 14)
    f_yn = ImageFont.truetype(FONT_TIMES, 21)

    draw.text((145, 7), "Pular para a próxima luta", fill=(255, 255, 255), font=f_menu)
    draw.text((145, 29), "Parar de jogar", fill=(255, 255, 255), font=f_menu)
    draw.text((145, 51), "Voltar à Tela Título", fill=(255, 255, 255), font=f_menu)

    def center(y: int, text: str, font: ImageFont.FreeTypeFont) -> None:
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text(((512 - tw) // 2, y), text, fill=(255, 255, 255), font=font)

    center(95, "Não é possível pular trechos não lidos", f_body)
    center(139, "Parar o jogo e voltar à Tela Título.", f_body)
    center(161, "Você pode retomar do início desta cena.", f_body)
    center(185, "(Ao retomar, seu arquivo de save será sobrescrito)", f_small)
    center(204, "Tudo bem?", f_body)

    center(256, "Voltar à Tela Título. Tudo bem?", f_body)

    draw.text((112, 299), "Tentar novamente? (Restam:     )", fill=(255, 255, 255), font=f_body)
    center(322, "(Confirmar continua; cancelar volta à Tela Título)", f_small)
    center(355, "* Ao continuar, seu save será reiniciado", f_small)

    draw.text((402, 486), "Sim", fill=(255, 255, 255), font=f_yn)
    draw.text((466, 486), "Não", fill=(255, 255, 255), font=f_yn)

    im.save(OUT_DIR / "NOVEL_OPT_M.png")


def build_title(td: Path) -> None:
    im = _load_from_template(td, "TITLE.EX3")
    mask = _load_from_template(td, "TITLE_M.EX3")

    descriptions = [
        (124, "Modo para um jogador; a história principal."),
        (156, "Lute contra oponentes controlados pelo PC."),
        (187, 'Lute contra humanos ou PC; grave "Replays".'),
        (220, "Pratique golpes e combos com os personagens."),
        (252, "Altere as configurações do jogo."),
        (284, "Encerra o jogo e volta ao sistema."),
        (316, "Para sair do jogo, pressione novamente."),
        (394, "Lute contra um oponente humano."),
        (426, "Lute contra um oponente controlado pelo PC."),
        (456, 'Assista aos "Replays" que você gravou.'),
    ]
    font_desc = ImageFont.truetype(FONT_NARROW_B, 14)
    font_info = ImageFont.truetype(FONT_TIMES_B, 14)
    font_copy = ImageFont.truetype(FONT_TIMES_BI, 11)

    for target in (im, mask):
        draw = ImageDraw.Draw(target)
        # Replace '2003-2008  MIRROR MOON' copyright line (x=285..475, y=96..110) with Fate Café
        draw.rectangle([285, 96, 480, 110], fill=(0, 0, 0))
        draw.text((287, 96), "2026", fill=(255, 255, 255), font=font_copy)
        draw.text((352, 96), "FATE CAFÉ", fill=(255, 255, 255), font=font_copy)

        draw.rectangle([185, 118, 511, 340], fill=(0, 0, 0))
        draw.rectangle([185, 388, 511, 476], fill=(0, 0, 0))
        for y, text in descriptions:
            draw.text((188, y - 2), text, fill=(255, 255, 255), font=font_desc)
        draw.rectangle([24, 312, 120, 332], fill=(0, 0, 0))
        draw.text((26, 313), "Informação", fill=(255, 255, 255), font=font_info)

    im.save(OUT_DIR / "TITLE.png")
    mask.save(OUT_DIR / "TITLE_M.png")


def build_nor_mode_mes(td: Path) -> None:
    im = _load_from_template(td, "NOR_MODE_MES.EX3")
    mask = _load_from_template(td, "NOR_MODE_MES_M.EX3")
    font = ImageFont.truetype(FONT_TIMES, 10)
    text = "— PRESSIONE UM BOTÃO PARA VOLTAR AO TÍTULO —"
    for target in (im, mask):
        draw = ImageDraw.Draw(target)
        draw.rectangle([12, 50, 360, 68], fill=(0, 0, 0))
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text((185 - tw // 2, 53), text, fill=(255, 255, 255), font=font)
    im.save(OUT_DIR / "NOR_MODE_MES.png")
    mask.save(OUT_DIR / "NOR_MODE_MES_M.png")


def build_demo(td: Path) -> None:
    im = _load_from_template(td, "DEMO.EX3")
    mask = _load_from_template(td, "DEMO_M.EX3")
    f_demo = ImageFont.truetype(FONT_TIMES, 13)
    f_key = ImageFont.truetype(FONT_TIMES, 9)
    for target in (im, mask):
        draw = ImageDraw.Draw(target)
        draw.rectangle([15, 89, 235, 126], fill=(0, 0, 0))
        t1 = "DEMONSTRAÇÃO"
        b1 = draw.textbbox((0, 0), t1, font=f_demo)
        draw.text((120 - (b1[2] - b1[0]) // 2, 91), t1, fill=(255, 255, 255), font=f_demo)
        t2 = "PRESSIONE QUALQUER TECLA"
        b2 = draw.textbbox((0, 0), t2, font=f_key)
        draw.text((120 - (b2[2] - b2[0]) // 2, 110), t2, fill=(255, 255, 255), font=f_key)
    im.save(OUT_DIR / "DEMO.png")
    mask.save(OUT_DIR / "DEMO_M.png")


def build_warning(td: Path) -> None:
    im = _load_from_template(td, "WARNING.EX3")
    out = im.copy()
    draw = ImageDraw.Draw(out)

    # Header: "Aviso" + crisp horizontal rule matching y=46
    draw.rectangle([28, 22, 612, 72], fill=(11, 14, 21))
    f_title = ImageFont.truetype(FONT_GEORGIA, 34)
    draw.line([(28, 46), (48, 46)], fill=(210, 215, 225), width=2)
    draw.text((54, 23), "Aviso", fill=(235, 238, 245), font=f_title)
    draw.line([(152, 46), (612, 46)], fill=(210, 215, 225), width=2)

    # Clean dark panel over English bullets (y=74..394, leaving bottom credits y=400..480 intact)
    draw.rectangle([28, 74, 612, 394], fill=(11, 14, 21))

    f_body = ImageFont.truetype(FONT_GEORGIA, 16)
    bullets = [
        "● Este jogo foi produzido pelo círculo Watanabe Productions\n   em parceria com a TYPE-MOON. É proibida qualquer\n   reprodução, venda ou revenda não autorizada.",
        "● Os produtores não se responsabilizam por eventuais danos\n   decorrentes do uso deste software. O usuário assume\n   total responsabilidade ao utilizá-lo.",
        "● Leia o manual com atenção antes de jogar. Esta é uma\n   tradução de fãs sem fins lucrativos feita pela\n   comunidade Fate Café (fatecafe.com).",
        "● Este patch em PT-BR não possui vínculo oficial com a\n   TYPE-MOON. Dúvidas, suporte e atualizações estão\n   disponíveis em fatecafe.com.",
    ]
    y = 80
    for b in bullets:
        draw.multiline_text((42, y), b, fill=(232, 235, 242), font=f_body, spacing=4)
        y += 74

    # Replace bottom '2003-2008  MIRROR MOON  http://mirrormoon.org/' row (y=396..420) with Fate Café
    draw.rectangle([45, 396, 620, 421], fill=(11, 14, 21))
    f_cred = ImageFont.truetype(FONT_TIMES, 15)
    draw.text((98, 400), "2026", fill=(232, 235, 242), font=f_cred)
    draw.text((148, 400), "FATE CAFÉ", fill=(232, 235, 242), font=f_cred)
    draw.text((333, 400), "https://fatecafe.com/", fill=(232, 235, 242), font=f_cred)

    # Composite circular Fate Café logo cleanly in the bottom-right corner of the panel
    if FATE_CAFE_LOGO.is_file():
        logo = Image.open(FATE_CAFE_LOGO).convert("RGBA")
        logo_size = 92
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        # Apply smooth circular alpha mask so corners are 100% clean
        circle_mask = Image.new("L", (logo_size, logo_size), 0)
        ImageDraw.Draw(circle_mask).ellipse((0, 0, logo_size - 1, logo_size - 1), fill=255)
        alpha = Image.fromarray(np.minimum(np.array(logo.split()[3]), np.array(circle_mask)))
        out.paste(logo.convert("RGB"), (512, 294), alpha)

    out.save(OUT_DIR / "WARNING.png")


def build_pause(td: Path) -> None:
    im = _load_from_template(td, "PAUSE.EX3")
    mask = _load_from_template(td, "PAUSE_M.EX3")

    dm = ImageDraw.Draw(im)
    dk = ImageDraw.Draw(mask)

    f_hdr = ImageFont.truetype(FONT_TIMES, 15)
    f_sub = ImageFont.truetype(FONT_TIMES, 10)
    f_opt = ImageFont.truetype(FONT_TIMES, 13)
    f_msg = ImageFont.truetype(FONT_TIMES, 14)

    def clear_box(x0: int, y0: int, x1: int, y1: int) -> None:
        dm.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
        dk.rectangle([x0, y0, x1, y1], fill=(0, 0, 0))

    def draw_text(xy: tuple[int, int], text: str, font: ImageFont.FreeTypeFont) -> None:
        dm.text(xy, text, fill=(0, 0, 0), font=font)
        dk.text(xy, text, fill=(255, 255, 255), font=font)

    # PAUSE MENU (x=216..316, y=8..28)
    clear_box(216, 8, 316, 28)
    draw_text((216, 10), "MENU PAUSA", f_hdr)

    # (1P PAUSE) (x=325..385, y=10..26) & (2P PAUSE) (x=390..448, y=10..26)
    clear_box(325, 10, 384, 26)
    draw_text((326, 12), "(PAUSA 1P)", f_sub)
    clear_box(390, 10, 446, 26)
    draw_text((391, 12), "(PAUSA 2P)", f_sub)

    # CONTINUE (x=216..286, y=42..58) | VIEW SCREEN (x=296..396, y=42..58) | RETURN TITLE (x=406..508, y=42..58)
    clear_box(216, 42, 286, 58)
    draw_text((215, 43), "CONTINUAR", f_opt)
    clear_box(296, 42, 396, 58)
    draw_text((312, 43), "VER TELA", f_opt)
    clear_box(406, 42, 508, 58)
    draw_text((412, 43), "TELA TÍTULO", f_opt)

    # Confirmation message (x=216..506, y=72..106)
    clear_box(216, 72, 506, 106)
    m1 = "Voltar à Tela Título. Tudo bem?"
    m2 = "(Isso encerrará a partida atual.)"
    b1 = dm.textbbox((0, 0), m1, font=f_msg)
    b2 = dm.textbbox((0, 0), m2, font=f_msg)
    draw_text((361 - (b1[2] - b1[0]) // 2, 73), m1, f_msg)
    draw_text((361 - (b2[2] - b2[0]) // 2, 90), m2, f_msg)

    # Yes (x=216..252, y=120..138) | No (x=264..300, y=120..138)
    clear_box(216, 120, 252, 138)
    draw_text((222, 122), "Sim", f_opt)
    clear_box(264, 120, 300, 138)
    draw_text((270, 122), "Não", f_opt)

    im.save(OUT_DIR / "PAUSE.png")
    mask.save(OUT_DIR / "PAUSE_M.png")


def build_option(td: Path) -> None:
    im = _load_from_template(td, "OPTION.EX3")
    mask = _load_from_template(td, "OPTION_M.EX3")

    dm = ImageDraw.Draw(im)
    dk = ImageDraw.Draw(mask)

    # Clear left labels (keep white square at x=0..24, y=0..32 and bottom digits y=424..448)
    dm.rectangle([25, 4, 145, 35], fill=(255, 255, 255))
    dk.rectangle([25, 4, 145, 35], fill=(0, 0, 0))
    dm.rectangle([0, 42, 158, 418], fill=(255, 255, 255))
    dk.rectangle([0, 42, 158, 418], fill=(0, 0, 0))
    # Clear 'Total Play Time' (x=0..110, y=450..470), keep 'y d h m 0..9' at x>=114!
    dm.rectangle([0, 450, 112, 472], fill=(255, 255, 255))
    dk.rectangle([0, 450, 112, 472], fill=(0, 0, 0))

    # Clear right descriptions (keep top purple bar at x>360, y<28!)
    dm.rectangle([140, 10, 358, 35], fill=(255, 255, 255))
    dk.rectangle([140, 10, 358, 35], fill=(0, 0, 0))
    dm.rectangle([162, 40, 511, 390], fill=(255, 255, 255))
    dk.rectangle([162, 40, 511, 390], fill=(0, 0, 0))

    f_title = ImageFont.truetype(FONT_TIMES_BI, 22)
    f_sub = ImageFont.truetype(FONT_TIMES_BI, 13)
    f_left = ImageFont.truetype(FONT_TIMES_BI, 14)
    f_right = ImageFont.truetype(FONT_NARROW_BI, 14)
    f_small = ImageFont.truetype(FONT_NARROW_BI, 13)

    _draw_shadowed_text(dm, dk, (28, 7), "Opções", f_title)
    _draw_shadowed_text(dm, dk, (146, 13), "Configurações do Jogo", f_sub)

    left_rows = [
        (45, "-Parte de Ação-"),
        (77, "Dificuldade"),
        (108, "Nº de Rounds"),
        (140, "Render. Fundo"),
        (173, "-Modo História-"),
        (204, "Tentativas"),
        (236, "Veloc. Texto"),
        (269, "-Ajustar Volume-"),
        (301, "BGM"),
        (333, "SE"),
        (365, "Padrão"),
        (397, "Voltar ao Título"),
    ]
    for y, text in left_rows:
        _draw_shadowed_text(dm, dk, (4, y), text, f_left)

    _draw_shadowed_text(dm, dk, (4, 451), "Tempo Total", f_small)

    # Top row action buttons at exact original x positions: Execute(172), Cancel(219), Yes(274), No(320)
    _draw_shadowed_text(dm, dk, (166, 44), "Confirmar", f_small)
    _draw_shadowed_text(dm, dk, (226, 44), "Cancelar", f_small)
    _draw_shadowed_text(dm, dk, (278, 44), "Sim", f_small)
    _draw_shadowed_text(dm, dk, (320, 44), "Não", f_small)

    right_rows = [
        (76, "Define o nível de dificuldade do jogo"),
        (108, "Define quantos rounds são necessários para vencer"),
        (140, "* Altere esta opção se o jogo rodar lento"),
        (172, "Define o número de tentativas (continues)"),
        (204, "Define a velocidade de exibição dos textos"),
        (236, "Ajusta o volume da música (BGM) ou efeitos (SE)"),
        (268, "Restaurar configurações padrão. Tudo bem?"),
        (300, "Concluir ajustes e voltar à Tela Título"),
    ]
    for y, text in right_rows:
        _draw_shadowed_text(dm, dk, (170, y), text, f_right)

    # Speed options row (y=332): Instant(172), Fast(266), Normal(342)
    _draw_shadowed_text(dm, dk, (170, 332), "Instantâneo", f_right)
    _draw_shadowed_text(dm, dk, (266, 332), "Rápido", f_right)
    _draw_shadowed_text(dm, dk, (342, 332), "Normal", f_right)

    # BG rendering options row (y=364): Normal(236), Simple(340)
    _draw_shadowed_text(dm, dk, (236, 364), "Normal", f_right)
    _draw_shadowed_text(dm, dk, (340, 364), "Simples (PCs mais fracos)", f_small)

    im.save(OUT_DIR / "OPTION.png")
    mask.save(OUT_DIR / "OPTION_M.png")


def build_select(td: Path) -> None:
    im = _load_from_template(td, "SELECT.EX3")
    mask = _load_from_template(td, "SELECT_M.EX3")

    dm = ImageDraw.Draw(im)
    dk = ImageDraw.Draw(mask)

    # Replace 'NOW LOADING  Please wait... / (Push Button to skip sound)' in x=98..334, y=462..508
    dm.rectangle([98, 462, 334, 508], fill=(255, 255, 255))
    dk.rectangle([98, 462, 334, 508], fill=(0, 0, 0))

    f_load = ImageFont.truetype(FONT_NARROW, 22)
    f_wait = ImageFont.truetype(FONT_TIMES, 15)
    f_skip = ImageFont.truetype(FONT_TIMES, 11)

    for draw, col in ((dm, (0, 0, 0)), (dk, (255, 255, 255))):
        draw.text((100, 464), "CARREGANDO", fill=col, font=f_load)
        draw.text((230, 470), "Aguarde...", fill=col, font=f_wait)
        draw.text((132, 492), "(Pressione um botão para pular)", fill=col, font=f_skip)

    im.save(OUT_DIR / "SELECT.png")
    mask.save(OUT_DIR / "SELECT_M.png")


def build_win_mes(td: Path) -> None:
    im = _load_from_template(td, "WIN_MES.EX3")
    mask = _load_from_template(td, "WIN_MES_M.EX3")

    dm = ImageDraw.Draw(im)
    dk = ImageDraw.Draw(mask)

    # 1. Fix character names in right list (x=322..511, y=0..260) to match Fate Café glossary
    # Row y-coords from scan: Akiha(51), Shiki(115), Miyako(131), Walachia(147), Akiha(211), Nanaya(243)
    f_name = ImageFont.truetype(FONT_TIMES_B, 14)
    name_fixes = [
        (50, 66, "Tohno Akiha"),
        (114, 130, "Tohno Shiki"),
        (130, 146, "Arima Miyako"),
        (146, 162, "Wallachia"),
        (210, 226, "Tohno Akiha"),
        (242, 260, "Nanaya Shiki"),
    ]
    for y0, y1, name in name_fixes:
        dm.rectangle([322, y0, 511, y1], fill=(255, 255, 255))
        dk.rectangle([322, y0, 511, y1], fill=(0, 0, 0))
        _draw_shadowed_text(dm, dk, (325, y0), name, f_name)

    # 2. Translate 'Try Next Scene...' (x=372..511, y=412..426)
    dm.rectangle([372, 412, 511, 427], fill=(0, 0, 0))
    dk.rectangle([372, 412, 511, 427], fill=(0, 0, 0))
    f_next = ImageFont.truetype(FONT_TIMES, 12)
    dm.text((396, 413), "Próxima Cena...", fill=(255, 255, 255), font=f_next)
    dk.text((396, 413), "Próxima Cena...", fill=(255, 255, 255), font=f_next)

    # 3. Translate post-match menu (x=322..495, y=448..496 inside black rounded box)
    dm.rectangle([322, 448, 498, 498], fill=(0, 0, 0))
    dk.rectangle([322, 448, 498, 498], fill=(255, 255, 255))
    f_post = ImageFont.truetype(FONT_NARROW, 12)
    dm.text((328, 449), "SELEÇÃO DE PERSONAGEM", fill=(255, 255, 255), font=f_post)
    dm.text((328, 465), "JOGAR NOVAMENTE", fill=(255, 255, 255), font=f_post)
    dm.text((328, 481), "SALVAR REPLAY", fill=(255, 255, 255), font=f_post)

    im.save(OUT_DIR / "WIN_MES.png")
    mask.save(OUT_DIR / "WIN_MES_M.png")


def build_sel_warakia_name(td: Path) -> None:
    im = _load_from_template(td, "SEL_WARAKIA_NAME.EX3")
    mask = _load_from_template(td, "SEL_WARAKIA_NAME_M.EX3")

    f_sub = ImageFont.truetype(FONT_TIMES, 11)
    for target in (im, mask):
        draw = ImageDraw.Draw(target)
        # Left 'Walachia' (y=34..48, x=0..90)
        draw.rectangle([0, 34, 90, 48], fill=(0, 0, 0))
        draw.text((4, 34), "Wallachia", fill=(255, 255, 255), font=f_sub)
        # Right 'Walachia' (y=82..96, x=150..255)
        draw.rectangle([150, 82, 255, 96], fill=(0, 0, 0))
        bbox = draw.textbbox((0, 0), "Wallachia", font=f_sub)
        draw.text((250 - (bbox[2] - bbox[0]), 82), "Wallachia", fill=(255, 255, 255), font=f_sub)

    im.save(OUT_DIR / "SEL_WARAKIA_NAME.png")
    mask.save(OUT_DIR / "SEL_WARAKIA_NAME_M.png")


def build_true_ed06(td: Path) -> None:
    im = _load_from_template(td, "TRUE_ED06.EX3")
    draw = ImageDraw.Draw(im)
    # Replace '2003-2008   mirror moon' line (y=42..62) with Fate Café
    draw.rectangle([10, 42, 495, 62], fill=(0, 0, 0))
    f_ed = ImageFont.truetype(FONT_TIMES, 14)
    draw.text((22, 44), "2026", fill=(220, 220, 220), font=f_ed)
    t_right = "Fate Café (fatecafe.com)"
    bbox = draw.textbbox((0, 0), t_right, font=f_ed)
    draw.text((488 - (bbox[2] - bbox[0]), 44), t_right, fill=(220, 220, 220), font=f_ed)
    im.save(OUT_DIR / "TRUE_ED06.png")


def build_all() -> list[str]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    n_bg = build_bg_title_cards()
    with tempfile.TemporaryDirectory() as td:
        ma.extract_archive(TEMPLATE_P, td)
        tdp = Path(td)
        build_novel_opt_m(tdp)
        build_title(tdp)
        build_nor_mode_mes(tdp)
        build_demo(tdp)
        build_warning(tdp)
        build_pause(tdp)
        build_option(tdp)
        build_select(tdp)
        build_win_mes(tdp)
        build_sel_warakia_name(tdp)
        build_true_ed06(tdp)
    generated = sorted(p.name for p in OUT_DIR.glob("*.png"))
    print(f"[OK] Total de imagens PT-BR geradas em {OUT_DIR}: {len(generated)} ({n_bg} BG77..BG98 + {len(generated) - n_bg} UI/Menus/Mascaras)")
    return generated


if __name__ == "__main__":
    build_all()

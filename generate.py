#!/usr/bin/env python3
"""
Gerador do carrossel — Pilar "Estratégia Visível".
Reproduz o estilo dos modelos do Instagram:
  - Capa: foto com texto em destaque (imagem fornecida)
  - Slides internos: fundo cheio + texto centralizado em negrito,
    alternando bege (texto azul) e azul (texto branco), com tracinho
    coral separando blocos quando há duas ideias.
Saída: 1080x1350 (formato 4:5 do Instagram).
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os

W, H = 1080, 1350
# Fonte "Classic / Clássica" do Instagram = grotesca neutra (Helvetica/Arial).
# Liberation Sans é o equivalente métrico livre da Arial.
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
OUT = "slides"
os.makedirs(OUT, exist_ok=True)

# Paleta extraída dos modelos
BEIGE = (239, 235, 233)
BLUE  = (20, 40, 173)
BLUE_TEXT = (13, 40, 154)   # azul do texto sobre bege (levemente mais escuro)
WHITE = (255, 255, 255)
CORAL = (218, 77, 71)


def load_font(size, weight=None):
    return ImageFont.truetype(FONT, size)


def wrap(draw, text, font, max_w):
    """Quebra o texto em linhas que cabem em max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=font) <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block_metrics(draw, blocks, font, max_w, line_gap, para_gap):
    """Mede largura/altura de uma lista de blocos (parágrafos) renderizados."""
    asc, desc = font.getmetrics()
    lh = asc + desc
    total_h = 0
    max_line_w = 0
    rendered = []
    for i, b in enumerate(blocks):
        lines = wrap(draw, b, font, max_w)
        rendered.append(lines)
        bh = len(lines) * lh + (len(lines) - 1) * line_gap
        total_h += bh
        for ln in lines:
            max_line_w = max(max_line_w, draw.textlength(ln, font=font))
    total_h += para_gap * (len(blocks) - 1)
    return rendered, total_h, max_line_w, lh


def fit_font(draw, blocks, max_w, max_h, hi=60, lo=30):
    """Acha o maior tamanho de fonte que cabe na caixa."""
    best = lo
    while lo <= hi:
        mid = (lo + hi) // 2
        font = load_font(mid)
        line_gap = int(mid * 0.16)
        para_gap = int(mid * 0.55)
        _, th, mw, _ = block_metrics(draw, blocks, font, max_w, line_gap, para_gap)
        if th <= max_h and mw <= max_w:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def render_slide(blocks, bg, fg, filename, divider=False,
                 cta=None, side_margin=150, top_room=0.48, max_size=58):
    img = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(img)
    max_w = W - 2 * side_margin
    cx = W // 2

    # O texto ocupa só a faixa central do slide -> bastante respiro em volta.
    # Se houver CTA, deixamos a parte de baixo reservada pra ele.
    band_top = 70
    band_bottom = H - (250 if cta else 70)
    max_h = int(H * top_room)

    size = fit_font(draw, blocks, max_w, max_h, hi=max_size)
    font = load_font(size)
    line_gap = int(size * 0.20)
    para_gap = int(size * 0.62)
    rendered, total_h, _, lh = block_metrics(
        draw, blocks, font, max_w, line_gap, para_gap)

    div_h = 0
    if divider and len(blocks) > 1:
        div_h = para_gap  # espaço extra ocupado pelo tracinho
    total_with_div = total_h + div_h

    # centraliza o bloco verticalmente dentro da faixa disponível
    y = band_top + ((band_bottom - band_top) - total_with_div) // 2

    for bi, lines in enumerate(rendered):
        for ln in lines:
            draw.text((cx, y), ln, font=font, fill=fg, anchor="ma")
            y += lh + line_gap
        y -= line_gap
        if bi < len(rendered) - 1:
            if divider:
                gap = para_gap + div_h // 2
                dy = y + gap // 2
                dw = 64
                draw.rounded_rectangle(
                    [cx - dw // 2, dy - 4, cx + dw // 2, dy + 4],
                    radius=4, fill=CORAL)
                y += para_gap + div_h
            else:
                y += para_gap

    # CTA opcional (rodapé) com tracinho coral acima, separado do texto
    if cta:
        # tracinho coral
        draw.rounded_rectangle([cx - 32, H - 188, cx + 32, H - 180],
                               radius=4, fill=CORAL)
        cfont = load_font(34, weight=700)
        lines = wrap(draw, cta, cfont, max_w)
        casc, cdesc = cfont.getmetrics()
        clh = casc + cdesc
        cy = H - 150
        for ln in lines:
            draw.text((cx, cy), ln, font=cfont, fill=fg, anchor="ma")
            cy += clh + 4

    img.save(os.path.join(OUT, filename))
    print("salvo", filename, "fonte", size)


def render_cover():
    src = Image.open("assets/cover_source.png").convert("RGB")
    cover = ImageOps.fit(src, (W, H), method=Image.LANCZOS, centering=(0.5, 0.42))
    cover.save(os.path.join(OUT, "slide-1.png"))
    print("salvo slide-1.png (capa)")


# ---------------- CONTEÚDO ----------------
render_cover()

# Slide 2 — azul, dois blocos com tracinho
render_slide(
    ["Antes de procurar você, a pessoa passa um tempo observando como você se comunica.",
     "E é aí que ela decide se vale a pena ou não."],
    BLUE, WHITE, "slide-2.png", divider=True)

# Slide 3 — bege, texto azul
render_slide(
    ["Nessa observação, ela quer saber três coisas: se você entende o problema dela, "
     "se fala de um jeito que ela acompanha, e se passa segurança."],
    BEIGE, BLUE_TEXT, "slide-3.png")

# Slide 4 — azul, dois blocos com tracinho
render_slide(
    ["Cada post que você publica responde alguma dessas perguntas. Ou aproxima a pessoa, ou afasta.",
     "Quando se vende serviço, não existe post neutro."],
    BLUE, WHITE, "slide-4.png", divider=True)

# Slide 5 — bege, texto azul
render_slide(
    ["Por isso conteúdo bom não existe só pra preencher feed. Ele conduz a pessoa por um "
     "caminho, do “não te conheço” até o “é com essa pessoa que eu quero resolver isso”."],
    BEIGE, BLUE_TEXT, "slide-5.png")

# Slide 6 — azul, texto branco
render_slide(
    ["E esse caminho se constrói com coisas simples. Uma dúvida respondida, uma prova de que "
     "o seu trabalho funciona, um bastidor que mostra como você pensa."],
    BLUE, WHITE, "slide-6.png")

# Slide 7 — bege, texto azul + CTA salvar
render_slide(
    ["Quando o conteúdo faz esse trabalho, a pessoa chega até você já convencida. "
     "A parte difícil já aconteceu antes de qualquer conversa."],
    BEIGE, BLUE_TEXT, "slide-7.png",
    cta="Salva esse aqui pra lembrar disso no próximo post.")

print("OK")

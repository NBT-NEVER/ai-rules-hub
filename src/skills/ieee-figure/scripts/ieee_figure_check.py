#!/usr/bin/env python3
"""Check a rendered figure (PDF/PNG) against IEEE Transactions figure rules.

Usage:
    python ieee_figure_check.py <file.pdf|file.png>

Checks (each printed as PASS / WARN / INFO):
  - output size in inches (target: 3.5 in single column or 7.16 in double column)
  - effective DPI (raster targets: 300 dpi photos, 600 dpi line art / mixed)
  - minimum font size, when the text layer can be parsed (PDF + pypdf only)
  - vector vs raster content
  - grayscale distinguishability: a simple luminance-separation statistic
    over the distinct fill colors / pixels (rule: pairwise lightness gap >= 0.2)

Dependencies: standard library only. If `pypdf` is installed, PDF text and
content streams are parsed directly; otherwise the script falls back to a
regex scan of the raw PDF bytes and marks the degraded checks as INFO.
PNG parsing (IHDR/pHYs/IDAT + unfiltering) is pure standard library.

Exit code 0 always; read the report instead.
"""

import math
import re
import struct
import sys
import zlib

SINGLE_COL_IN = 3.5
DOUBLE_COL_IN = 7.16
SIZE_TOL_IN = 0.20          # tolerance when matching a known column width
MIN_FONT_PT = 8.0
MIN_LUM_GAP = 0.20          # required pairwise lightness gap (0..1 scale)
DPI_PHOTO = 300
DPI_LINE = 600


def fmt(name, status, detail):
    print("  {0:<28} [{1:^5}] {2}".format(name, status, detail))


def header(path, kind):
    print("=" * 72)
    print("IEEE figure check: {0}  (type: {1})".format(path, kind))
    print("=" * 72)


def footer(n_pass, n_warn):
    print("-" * 72)
    print("Summary: {0} pass, {1} warn. WARN items must be fixed or justified"
          " before submission.".format(n_pass, n_warn))
    print("=" * 72)


def size_verdict(w_in, h_in):
    if w_in <= 0 or h_in <= 0:
        return "WARN", "size unreadable"
    for target, label in ((SINGLE_COL_IN, "single column"),
                          (DOUBLE_COL_IN, "double column")):
        if abs(w_in - target) <= SIZE_TOL_IN:
            return "PASS", "{0:.2f} x {1:.2f} in -> matches {2} ({3} in)".format(
                w_in, h_in, label, target)
    return ("WARN", "{0:.2f} x {1:.2f} in -> not within {2} in of 3.5 "
            "(single) or 7.16 (double); redraw at final size, do not scale"
            " in LaTeX".format(w_in, h_in, SIZE_TOL_IN))


def dpi_verdict(dpi):
    if dpi is None:
        return "INFO", "effective DPI unknown (no embedded image metadata)"
    if dpi >= DPI_LINE - 0.05:
        return "PASS", "{0:.0f} dpi >= {1} (line art / mixed)".format(dpi, DPI_LINE)
    if dpi >= DPI_PHOTO - 0.05:
        return ("WARN", "{0:.0f} dpi: ok for photos ({1}) but line art and mixed"
                " need {2}".format(dpi, DPI_PHOTO, DPI_LINE))
    return "WARN", "{0:.0f} dpi < {1} minimum for photos".format(dpi, DPI_PHOTO)


def lum(rgb):
    r, g, b = rgb
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def grayscale_verdict(colors):
    """colors: iterable of (r, g, b) 0..255. Returns (status, detail)."""
    uniq = sorted(set(colors))
    if len(uniq) < 2:
        return ("INFO", "fewer than 2 distinct colors found; separation not"
                " assessable")
    lums = [lum(c) / 255.0 for c in uniq]
    worst = min(abs(a - b) for i, a in enumerate(lums) for b in lums[i + 1:])
    if worst >= MIN_LUM_GAP:
        return ("PASS", "{0} distinct colors, min pairwise lightness gap"
                " {1:.2f} >= {2}".format(len(uniq), worst, MIN_LUM_GAP))
    return ("WARN", "{0} distinct colors, min pairwise lightness gap {1:.2f} <"
            " {2}: two colors may collapse in grayscale; add marker/linestyle"
            " difference".format(len(uniq), worst, MIN_LUM_GAP))


# --------------------------------------------------------------------------
# PDF path
# --------------------------------------------------------------------------

def check_pdf(path):
    header(path, "PDF")
    n_pass = n_warn = 0

    try:
        import pypdf  # noqa: F401
        have_pypdf = True
    except ImportError:
        have_pypdf = False

    raw = open(path, "rb").read()

    w_pt = h_pt = None
    if have_pypdf:
        try:
            reader = pypdf.PdfReader(path)
            box = reader.pages[0].mediabox
            w_pt, h_pt = float(box.width), float(box.height)
        except Exception as exc:  # corrupted or encrypted file
            fmt("page box", "WARN", "pypdf failed: {0}".format(exc))
            n_warn += 1
            have_pypdf = False
    if w_pt is None:
        m = re.search(rb"/MediaBox\s*\[\s*([\d.+-]+)\s+([\d.+-]+)\s+"
                      rb"([\d.+-]+)\s+([\d.+-]+)", raw)
        if m:
            x0, y0, x1, y1 = (float(v) for v in m.groups())
            w_pt, h_pt = abs(x1 - x0), abs(y1 - y0)

    if w_pt is not None:
        w_in, h_in = w_pt / 72.0, h_pt / 72.0
        status, detail = size_verdict(w_in, h_in)
        fmt("output size", status, detail)
        n_pass, n_warn = tally(status, n_pass, n_warn)
    else:
        fmt("output size", "WARN", "no /MediaBox found; file may be corrupted")
        n_warn += 1

    # ---- vector vs raster -------------------------------------------------
    n_images = len(re.findall(rb"/Subtype\s*/Image", raw))
    has_fonts = b"/Font" in raw
    if n_images == 0 and has_fonts:
        fmt("vector or raster", "PASS", "no image XObjects; text and vector"
            " operators present (vector PDF)")
        n_pass += 1
    elif n_images == 0:
        fmt("vector or raster", "WARN", "no images but no fonts either;"
            " verify the file is not a flattened bitmap")
        n_warn += 1
    else:
        fmt("vector or raster", "WARN", "{0} image XObject(s) embedded; if"
            " this is a photo OK at 300 dpi, otherwise redraw as vector"
            .format(n_images))
        n_warn += 1

    # ---- effective DPI of embedded images --------------------------------
    dpi = None
    if have_pypdf:
        dpi = pdf_image_dpi(path)
    status, detail = dpi_verdict(dpi)
    fmt("effective DPI", status, detail)
    n_pass, n_warn = tally(status, n_pass, n_warn)

    # ---- minimum font size -------------------------------------------------
    if have_pypdf:
        sizes = pdf_min_font_size(path)
        if sizes:
            status = "PASS" if min(sizes) >= MIN_FONT_PT else "WARN"
            detail = ("min font {0:.1f} pt (>= {1} required); all sampled:"
                      " {2}".format(min(sizes), MIN_FONT_PT,
                                    ", ".join("{0:.1f}".format(s)
                                              for s in sorted(sizes)[:5])))
            fmt("min font size", status, detail)
            n_pass, n_warn = tally(status, n_pass, n_warn)
        else:
            fmt("min font size", "INFO", "no extractable text (figure may be"
                " pure graphics or use outlined fonts)")
    else:
        fmt("min font size", "INFO", "pypdf not installed; install it"
            " (pip install pypdf) to parse font sizes from the text layer")

    # ---- grayscale distinguishability --------------------------------------
    colors = pdf_fill_colors(path) if have_pypdf else []
    if colors:
        status, detail = grayscale_verdict(colors)
        fmt("grayscale separation", status, detail + " (fill colors in"
            " content stream)")
        n_pass, n_warn = tally(status, n_pass, n_warn)
    else:
        fmt("grayscale separation", "INFO",
            "not assessable here; convert to a grayscale PNG or print test")

    if not have_pypdf:
        print("  note: pypdf missing - DPI, font size and color statistics"
              " were skipped or approximated from raw bytes.")
    footer(n_pass, n_warn)


def pdf_image_dpi(path):
    """Effective dpi = pixel width / displayed width (inches), first image."""
    try:
        import pypdf
        reader = pypdf.PdfReader(path)
        page = reader.pages[0]
        for name, obj in (page.get("/Resources") or {}).get(
                "/XObject", pypdf.generic.DictionaryObject()).items():
            obj = obj.get_object()
            if obj.get("/Subtype") == "/Image":
                pw = float(obj.get("/Width", 0))
                ph = float(obj.get("/Height", 0))
                if not pw or not ph:
                    return None
                # displayed size: scan content stream for the last cm before Do
                data = b""
                try:
                    cont = page.get_contents()
                    data = cont.get_data() if cont else b""
                except Exception:
                    data = b""
                disp_w_pt = None
                if data:
                    tail = data[: data.rfind(name.encode() + b" Do")]
                    cms = re.findall(
                        rb"([\d.+-]+)\s+([\d.+-]+)\s+([\d.+-]+)\s+([\d.+-]+)"
                        rb"\s+[\d.+-]+\s+[\d.+-]+\s+cm", tail)
                    if cms:
                        a, b_, _, d = (float(v) for v in cms[-1])
                        scale_x = math.hypot(a, b_)
                        if scale_x > 1e-6:
                            disp_w_pt = pw * scale_x
                if disp_w_pt is None:
                    # assume the image spans the page width as a common default
                    box = page.mediabox
                    disp_w_pt = float(box.width)
                return pw / (disp_w_pt / 72.0)
    except Exception:
        return None
    return None


def pdf_min_font_size(path):
    """Sample font sizes via the extract-text visitor (sizes are estimates)."""
    sizes = set()
    try:
        import pypdf
        reader = pypdf.PdfReader(path)
        for page in reader.pages:
            def visitor(text, cm, tm, font_dict, font_size):
                if font_size:
                    scale = 1.0
                    if cm:
                        s = math.sqrt(abs(cm[0] * cm[3] - cm[1] * cm[2]))
                        if s > 1e-6:
                            scale = s
                    sizes.add(round(font_size * scale, 2))
            page.extract_text(visitor_text=visitor)
    except Exception:
        return sizes
    return sizes


def pdf_fill_colors(path):
    """Distinct RGB fill colors from decompressed content streams."""
    colors = set()
    try:
        import pypdf
        reader = pypdf.PdfReader(path)
        for page in reader.pages:
            try:
                cont = page.get_contents()
                data = cont.get_data() if cont else b""
            except Exception:
                continue
            for m in re.finditer(
                    rb"([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(?:rg|SC|sc)\b", data):
                rgb = tuple(
                    min(255, max(0, int(round(float(v) * 255))))
                    for v in m.groups())
                colors.add(rgb)
    except Exception:
        return colors
    return colors


# --------------------------------------------------------------------------
# PNG path (pure standard library)
# --------------------------------------------------------------------------

PNG_SIG = b"\x89PNG\r\n\x1a\n"
COLOR_TYPES = {0: "gray", 2: "RGB", 3: "palette", 4: "gray+alpha", 6: "RGBA"}
CH_T = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}


def check_png(path):
    header(path, "PNG")
    n_pass = n_warn = 0
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != PNG_SIG:
        fmt("file signature", "WARN", "not a valid PNG file")
        footer(n_pass, n_warn + 1)
        return

    width = height = bit_depth = color_type = interlace = None
    phys = None          # pixels per metre
    palette = []
    idat = bytearray()
    pos = 8
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, _, _, interlace = \
                struct.unpack(">IIBBBBB", chunk)
        elif ctype == b"pHYs":
            x_ppm, _y, _unit = struct.unpack(">IIB", chunk)
            phys = x_ppm
        elif ctype == b"PLTE":
            palette = [tuple(chunk[i:i + 3]) for i in range(0, len(chunk), 3)]
        elif ctype == b"IDAT":
            idat.extend(chunk)
        elif ctype == b"IEND":
            break
        pos += 12 + length

    if width is None:
        fmt("file structure", "WARN", "missing IHDR chunk")
        footer(n_pass, n_warn + 1)
        return
    fmt("file structure", "PASS", "{0}x{1} px, {2}-bit {3}{4}".format(
        width, height, bit_depth, COLOR_TYPES.get(color_type, "?"),
        ", interlaced" if interlace else ""))

    # ---- size & DPI ---------------------------------------------------------
    dpi = phys * 0.0254 if phys else None
    if dpi:
        w_in = width / dpi
        h_in = height / dpi
        status, detail = size_verdict(w_in, h_in)
        fmt("output size", status, detail)
        n_pass, n_warn = tally(status, n_pass, n_warn)
        status, detail = dpi_verdict(dpi)
        fmt("effective DPI", status, detail)
        n_pass, n_warn = tally(status, n_pass, n_warn)
    else:
        fmt("output size / DPI", "INFO", "no pHYs chunk; DPI unknown. Re-export"
            " with the intended print size so pixel/dpi is meaningful")

    # ---- vector or raster ---------------------------------------------------
    fmt("vector or raster", "WARN", "PNG is a raster format; IEEE prefers"
        " vector PDF for any drawn figure. Acceptable only for photos"
        " (300 dpi) or line art (600 dpi)")
    n_warn += 1

    # ---- font size ----------------------------------------------------------
    fmt("min font size", "INFO", "not parseable from raster pixels; verify"
        " 8 pt at final size by printing at 100%")

    # ---- grayscale separation ------------------------------------------------
    if bit_depth != 8 or interlace != 0:
        fmt("grayscale separation", "INFO", "unsupported PNG variant"
            " (bit depth {0}, interlace {1}); convert to 8-bit non-interlaced"
            " to enable this check".format(bit_depth, interlace))
    else:
        try:
            colors = png_dominant_colors(idat, width, height, color_type,
                                         palette)
            status, detail = grayscale_verdict(colors)
            fmt("grayscale separation", status, detail + " (dominant pixels)")
            n_pass, n_warn = tally(status, n_pass, n_warn)
        except Exception as exc:
            fmt("grayscale separation", "INFO",
                "pixel decode failed ({0})".format(exc))

    footer(n_pass, n_warn)


def png_dominant_colors(idat, width, height, color_type, palette):
    """Decode IDAT, unfilter, return dominant colors by luminance bucket."""
    channels = CH_T[color_type]
    raw = zlib.decompress(bytes(idat))
    stride = width * channels
    out = bytearray(height * stride)
    prev = bytearray(stride)
    pos = 0
    for y in range(height):
        ftype = raw[pos]
        pos += 1
        line = bytearray(raw[pos:pos + stride])
        pos += stride
        bpp = channels
        if ftype == 1:      # Sub
            for i in range(bpp, stride):
                line[i] = (line[i] + line[i - bpp]) & 0xFF
        elif ftype == 2:    # Up
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif ftype == 3:    # Average
            for i in range(stride):
                left = line[i - bpp] if i >= bpp else 0
                line[i] = (line[i] + ((left + prev[i]) >> 1)) & 0xFF
        elif ftype == 4:    # Paeth
            for i in range(stride):
                a = line[i - bpp] if i >= bpp else 0
                b = prev[i]
                c = prev[i - bpp] if i >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 0xFF
        out[y * stride:(y + 1) * stride] = line
        prev = line

    # sample every few pixels for speed
    step = max(1, (width * height) // 20000)
    colors = {}
    idx = 0
    for y in range(height):
        base = y * stride
        for x in range(width):
            o = base + x * channels
            if color_type == 0:
                rgb = (out[o], out[o], out[o])
            elif color_type == 4:
                rgb = (out[o], out[o], out[o])
            elif color_type == 2 or color_type == 6:
                rgb = (out[o], out[o + 1], out[o + 2])
            else:  # palette
                rgb = palette[out[o]] if out[o] < len(palette) else (0, 0, 0)
            idx += 1
            if idx % step:
                continue
            colors[rgb] = colors.get(rgb, 0) + 1
    top = sorted(colors, key=colors.get, reverse=True)[:12]
    return top


# --------------------------------------------------------------------------

def tally(status, n_pass, n_warn):
    if status == "PASS":
        return n_pass + 1, n_warn
    if status == "WARN":
        return n_pass, n_warn + 1
    return n_pass, n_warn


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    path = argv[1]
    lower = path.lower()
    try:
        if lower.endswith(".pdf"):
            check_pdf(path)
        elif lower.endswith(".png"):
            check_png(path)
        else:
            print("Unsupported file type: {0}. Use PDF or PNG.".format(path))
            print("For TIFF, convert: png via image tool, then rerun.")
            return 2
    except FileNotFoundError:
        print("File not found: {0}".format(path))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

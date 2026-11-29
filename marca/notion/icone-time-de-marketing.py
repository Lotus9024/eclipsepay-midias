# Ícone Notion do Time de marketing da EclipSePay: glifo de compartilhar em branco sobre preto (mesmo padrão do ícone do Time de discord).
import sys, importlib.util
from PIL import Image
spec = importlib.util.spec_from_file_location('g', sys.argv[1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
m = g.glyph().resize((1024, 1024))
m = m.resize((860, 860), Image.LANCZOS); full = Image.new("L", (1024, 1024), 0); full.paste(m, (82, 82))
img = Image.composite(Image.new('RGB', (1024, 1024), (255, 255, 255)), Image.new('RGB', (1024, 1024), (0, 0, 0)), full)
img.save(sys.argv[2] + '/icone-time-de-marketing.png'); img.resize((280, 280), Image.LANCZOS).save(sys.argv[2] + '/icone-time-de-marketing-280.png')

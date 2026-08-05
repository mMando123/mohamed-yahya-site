"""
يبني صورة المشاركة الاجتماعية (Open Graph) من خلفية Higgsfield.

النص لاتيني بالكامل عمدًا — الاسم والمسمى — فلا نحتاج تشكيل
حروف عربية ولا مكتبة bidi، وهي أكثر ما يفسد النصوص المركّبة برمجيًا.
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")

W, H = 1200, 630
CYAN = (34, 211, 238)
MUTED = (143, 163, 196)
WHITE = (234, 241, 255)

# ── الخلفية: قصّ مركزي إلى 1200×630 ──
bg = Image.open(os.path.join(A, "og-raw.png")).convert("RGB")
scale = max(W / bg.width, H / bg.height)
bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
left = (bg.width - W) // 2
top = (bg.height - H) // 2
bg = bg.crop((left, top, left + W, top + H))

# ── تعتيم متدرّج من الأسفل ليقرأ النص ──
scrim = Image.new("L", (W, H), 0)
sd = ImageDraw.Draw(scrim)
for y in range(H):
    sd.line([(0, y), (W, y)], fill=int(215 * (y / H) ** 1.35))
bg = Image.composite(Image.new("RGB", (W, H), (4, 7, 15)), bg, scrim)

# تعتيم عام خفيف يرفع التباين
bg = Image.blend(bg, Image.new("RGB", (W, H), (4, 7, 15)), 0.22)

d = ImageDraw.Draw(bg)

f_name = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 74)
f_role = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", 33)
f_tag = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", 24)

x = 74
d.text((x, 300), "Mohammed Yahya", font=f_name, fill=WHITE)
d.text((x, 398), "AI Automation & Integration Specialist", font=f_role, fill=CYAN)

# خط ذهبي فاصل
d.rounded_rectangle([x, 460, x + 120, 465], radius=3, fill=CYAN)

d.text((x, 495), "ERP & ECM background  ·  Automation  ·  WhatsApp bots  ·  Dashboards",
       font=f_tag, fill=MUTED)

# ── الشعار أعلى اليمين ──
# خلفية ملف الشعار سوداء محروقة لا شفافة، فاللصق العادي يترك مربّعًا داكنًا.
# دمج screen يُسقط الأسود ويُبقي الأشكال المضيئة فقط — نفس مبدأ mix-blend-mode.
try:
    logo = Image.open(os.path.join(A, "logo.png")).convert("RGB")
    logo.thumbnail((112, 112), Image.LANCZOS)
    px, py = W - logo.width - 64, 52
    region = bg.crop((px, py, px + logo.width, py + logo.height))
    bg.paste(ImageChops.screen(region, logo), (px, py))
except Exception as e:
    print("logo skipped:", e)

bg.save(os.path.join(A, "og.jpg"), "JPEG", quality=88, optimize=True)
print("og.jpg:", os.path.getsize(os.path.join(A, "og.jpg")) // 1024, "KB")

# ── نسخة خفيفة من الخلفية لاستخدامها في الصفحة ──
hero = Image.open(os.path.join(A, "og-raw.png")).convert("RGB")
hero.thumbnail((1920, 1920), Image.LANCZOS)
hero = hero.filter(ImageFilter.GaussianBlur(0.4))
hero.save(os.path.join(A, "hero-bg.jpg"), "JPEG", quality=80, optimize=True)
print("hero-bg.jpg:", os.path.getsize(os.path.join(A, "hero-bg.jpg")) // 1024, "KB")

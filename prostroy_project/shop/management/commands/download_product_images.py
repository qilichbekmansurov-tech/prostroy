"""
Mahsulotlarga kategoriyaga mos professional rasmlar yuklovchi command.
Ishlatish: python manage.py download_product_images
Majburiy qayta yuklash: python manage.py download_product_images --force
"""
import os
import urllib.request
import urllib.error
from pathlib import Path
from django.core.management.base import BaseCommand
from django.conf import settings
from shop.models import Product

# ─────────────────────────────────────────────────────────────────────────────
# Har bir mahsulot slug'iga mos KATEGORIYAGA MOS rasmlar
# Picsum o'rniga to'g'ridan-to'g'ri konstruksiya sanoatiga oid rasmlar
# ─────────────────────────────────────────────────────────────────────────────
PRODUCT_IMAGES = {

    # ══════════════════════════════════════════
    # 🏗️ QURILISH MATERIALLARI
    # ══════════════════════════════════════════
    'sement-m400-50kg': [
        'https://images.unsplash.com/photo-1567684014761-b65e2e59b9eb?w=800&q=85',   # cement bags
        'https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=85',   # construction site
    ],
    'sement-m500-50kg': [
        'https://images.unsplash.com/photo-1567684014761-b65e2e59b9eb?w=800&q=85',
        'https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=85',
    ],
    'gisht-qizil': [
        'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&q=85',      # red bricks wall
        'https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=85',   # brick stack
    ],
    'gisht-oq-silikatsit': [
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',   # white wall bricks
        'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&q=85',
    ],
    'qum-1-tonna': [
        'https://images.unsplash.com/photo-1622547748225-3fc4abd2cca0?w=800&q=85',   # sand pile
        'https://images.unsplash.com/photo-1567224046537-8ec99f50a7f1?w=800&q=85',
    ],
    'shagal-1-tonna': [
        'https://images.unsplash.com/photo-1567224046537-8ec99f50a7f1?w=800&q=85',   # gravel
        'https://images.unsplash.com/photo-1622547748225-3fc4abd2cca0?w=800&q=85',
    ],
    'armatura-d12-1m': [
        'https://images.unsplash.com/photo-1587293852726-70cdb56c2866?w=800&q=85',   # rebar steel
        'https://images.unsplash.com/photo-1568435363862-e45d3bf1abb5?w=800&q=85',
    ],
    'armatura-d8-1m': [
        'https://images.unsplash.com/photo-1587293852726-70cdb56c2866?w=800&q=85',
    ],
    'profil-metall-60x40x2': [
        'https://images.unsplash.com/photo-1568435363862-e45d3bf1abb5?w=800&q=85',   # metal profiles
        'https://images.unsplash.com/photo-1587293852726-70cdb56c2866?w=800&q=85',
    ],
    'gidroizolyatsiya-penetron-25kg': [
        'https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=85',
        'https://images.unsplash.com/photo-1567684014761-b65e2e59b9eb?w=800&q=85',
    ],
    'penoplast-5sm': [
        'https://images.unsplash.com/photo-1600210492493-0946911123ea?w=800&q=85',   # insulation foam
        'https://images.unsplash.com/photo-1621274216324-b6b2e73eef6e?w=800&q=85',
    ],
    'mineral-paxta-rockwool-5sm': [
        'https://images.unsplash.com/photo-1621274216324-b6b2e73eef6e?w=800&q=85',   # mineral wool insulation
        'https://images.unsplash.com/photo-1600210492493-0946911123ea?w=800&q=85',
    ],

    # ══════════════════════════════════
    # 🚿 SANTEXNIKA
    # ══════════════════════════════════
    'truba-ppr-20mm': [
        'https://images.unsplash.com/photo-1581094794329-c8112a89af12?w=800&q=85',   # pipes plumbing
        'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&q=85',
    ],
    'truba-ppr-25mm': [
        'https://images.unsplash.com/photo-1581094794329-c8112a89af12?w=800&q=85',
    ],
    'kran-tor-filtri-05': [
        'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=800&q=85',   # plumbing valves
    ],
    'kran-uch-tomonlama': [
        'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=800&q=85',
        'https://images.unsplash.com/photo-1581094794329-c8112a89af12?w=800&q=85',
    ],
    'aralashtirlich-lavabo-xrom': [
        'https://images.unsplash.com/photo-1584622650111-993a426fbf0a?w=800&q=85',   # chrome faucet bathroom
        'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?w=800&q=85',
    ],
    'aralashtirgich-vanna-xrom': [
        'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?w=800&q=85',      # bathtub faucet
        'https://images.unsplash.com/photo-1584622650111-993a426fbf0a?w=800&q=85',
    ],
    'vanna-akril-150': [
        'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?w=800&q=85',      # acrylic bathtub
        'https://images.unsplash.com/photo-1620626011761-996317702519?w=800&q=85',
    ],
    'unitaz-oq-komplekt': [
        'https://images.unsplash.com/photo-1575373254614-c6d25284c01c?w=800&q=85',   # white toilet
        'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?w=800&q=85',
    ],
    'dush-kabinasi-80x80': [
        'https://images.unsplash.com/photo-1620626011761-996317702519?w=800&q=85',   # shower cabin glass
        'https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?w=800&q=85',
    ],
    'termometr-quvur': [
        'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=800&q=85',
    ],

    # ══════════════════════════════════════════
    # ⚡ ELEKTR MATERIALLARI
    # ══════════════════════════════════════════
    'kabel-nym-3x25': [
        'https://images.unsplash.com/photo-1601598851547-4302969d0614?w=800&q=85',   # electrical cables coil
        'https://images.unsplash.com/photo-1558618047-3c7f84a1e56e?w=800&q=85',
    ],
    'kabel-vvg-2x15': [
        'https://images.unsplash.com/photo-1558618047-3c7f84a1e56e?w=800&q=85',      # wire cable
        'https://images.unsplash.com/photo-1601598851547-4302969d0614?w=800&q=85',
    ],
    'rozetka-schuko-oq': [
        'https://images.unsplash.com/photo-1558002038-1055907df827?w=800&q=85',      # white wall socket
        'https://images.unsplash.com/photo-1601598851547-4302969d0614?w=800&q=85',
    ],
    'kalit-bir-kanallik-oq': [
        'https://images.unsplash.com/photo-1558002038-1055907df827?w=800&q=85',      # light switch
    ],
    'elektr-paneli-12modulli': [
        'https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=800&q=85',   # electrical panel breaker
        'https://images.unsplash.com/photo-1601598851547-4302969d0614?w=800&q=85',
    ],
    'avtomat-16a-1p-c16': [
        'https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=800&q=85',   # circuit breaker
        'https://images.unsplash.com/photo-1558618047-3c7f84a1e56e?w=800&q=85',
    ],
    'led-chiroq-10w-e27': [
        'https://images.unsplash.com/photo-1535813547-99c456a41d4a?w=800&q=85',      # LED bulb E27
        'https://images.unsplash.com/photo-1558002038-1055907df827?w=800&q=85',
    ],
    'kabel-kanali-25x16': [
        'https://images.unsplash.com/photo-1558618047-3c7f84a1e56e?w=800&q=85',
        'https://images.unsplash.com/photo-1601598851547-4302969d0614?w=800&q=85',
    ],
    'elektr-olchagich-1-fazali': [
        'https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=800&q=85',
    ],
    'ups-650va': [
        'https://images.unsplash.com/photo-1601598851547-4302969d0614?w=800&q=85',
        'https://images.unsplash.com/photo-1565193566173-7a0ee3dbe261?w=800&q=85',
    ],

    # ══════════════════════════════════════
    # 🪵 YOG'OCH MAHSULOTLAR
    # ══════════════════════════════════════
    'taxta-25x150x6000': [
        'https://images.unsplash.com/photo-1542621334-a254cf47733d?w=800&q=85',      # wood planks lumber
        'https://images.unsplash.com/photo-1541123437800-1bb1317badc2?w=800&q=85',
    ],
    'fanera-9mm': [
        'https://images.unsplash.com/photo-1541123437800-1bb1317badc2?w=800&q=85',   # plywood sheets
        'https://images.unsplash.com/photo-1542621334-a254cf47733d?w=800&q=85',
    ],
    'osb-plita-12mm': [
        'https://images.unsplash.com/photo-1541123437800-1bb1317badc2?w=800&q=85',   # OSB board
        'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=85',
    ],
    'dsp-plita-12mm': [
        'https://images.unsplash.com/photo-1541123437800-1bb1317badc2?w=800&q=85',
    ],
    'mdf-boyoqli-16mm': [
        'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=85',   # MDF panel white
        'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=800&q=85',
    ],
    'yogoch-himoya-vosku-1l': [
        'https://images.unsplash.com/photo-1530103862676-de8c9debad1d?w=800&q=85',   # wood oil wax can
        'https://images.unsplash.com/photo-1542621334-a254cf47733d?w=800&q=85',
    ],
    'profil-alyuminiy-30x30': [
        'https://images.unsplash.com/photo-1568435363862-e45d3bf1abb5?w=800&q=85',   # aluminum profiles
    ],
    'yogoch-parket-14mm': [
        'https://images.unsplash.com/photo-1581858726788-75bc0f6a952d?w=800&q=85',   # oak parquet floor
        'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=85',
    ],

    # ══════════════════════════════════════════
    # 🎨 BO'YOQ VA QOPLAMA
    # ══════════════════════════════════════════
    'boyoq-dulux-oq-3kg': [
        'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=800&q=85',      # paint cans white
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',
    ],
    'boyoq-caparol-fasad-15kg': [
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',   # facade paint bucket
        'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=800&q=85',
    ],
    'shtukaturka-knauf-rotband-30kg': [
        'https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=85',   # plaster bag
        'https://images.unsplash.com/photo-1590697442725-c7a2dfed1b6b?w=800&q=85',
    ],
    'shtukaturka-weber-25kg': [
        'https://images.unsplash.com/photo-1590697442725-c7a2dfed1b6b?w=800&q=85',
        'https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=85',
    ],
    'shipakle-vetonit-lr-20kg': [
        'https://images.unsplash.com/photo-1590697442725-c7a2dfed1b6b?w=800&q=85',
    ],
    'grunt-caparol-tiefengrund-10l': [
        'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=800&q=85',      # primer can
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',
    ],
    'epoksid-boyoq-2kg': [
        'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=800&q=85',
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',
    ],
    'silikon-germetik-oq-310ml': [
        'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&q=85',      # silicone sealant tube
    ],
    'yogoch-lak-yarim-mat-1l': [
        'https://images.unsplash.com/photo-1530103862676-de8c9debad1d?w=800&q=85',   # lacquer can wood
        'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=800&q=85',
    ],
    'dekorativ-shtukaturka-baumit-25kg': [
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',
        'https://images.unsplash.com/photo-1562259949-e8e7689d7828?w=800&q=85',
    ],

    # ══════════════════════════════════
    # 🔧 ASBOBLAR
    # ══════════════════════════════════
    'bolga-stanley-fatmax-500g': [
        'https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=85',   # hammer tool
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',
    ],
    'burgu-bosch-gsb-16re': [
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',   # power drill Bosch
        'https://images.unsplash.com/photo-1566385101042-1a0aa0c1268c?w=800&q=85',
    ],
    'perforator-makita-hr2470': [
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',   # perforator drill
        'https://images.unsplash.com/photo-1566385101042-1a0aa0c1268c?w=800&q=85',
    ],
    'ushm-bosch-gws7-125': [
        'https://images.unsplash.com/photo-1566385101042-1a0aa0c1268c?w=800&q=85',   # angle grinder
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',
    ],
    'parket-bolga-3kg': [
        'https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=85',
    ],
    'kafel-kesish-dewalt': [
        'https://images.unsplash.com/photo-1566385101042-1a0aa0c1268c?w=800&q=85',   # tile cutter machine
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',
    ],
    'roulette-stanley-5m': [
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',   # tape measure
        'https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=85',
    ],
    'gaz-quvur-kaliti-300mm': [
        'https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=85',   # pipe wrench
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',
    ],
    'lazer-nivelirovka-bosch-gll380': [
        'https://images.unsplash.com/photo-1504148455328-c376907d081c?w=800&q=85',   # laser level
        'https://images.unsplash.com/photo-1566385101042-1a0aa0c1268c?w=800&q=85',
    ],
    'gajus-toplam-no3': [
        'https://images.unsplash.com/photo-1572981779307-38b8cabb2407?w=800&q=85',
    ],

    # ══════════════════════════════════════════
    # 🚪 DERAZALAR VA ESHIKLAR
    # ══════════════════════════════════════════
    'plastik-deraza-1000x1200': [
        'https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800&q=85',   # PVC window modern
        'https://images.unsplash.com/photo-1558048853-3a6dec50becc?w=800&q=85',
    ],
    'ichki-eshik-mdf-oq-200x80': [
        'https://images.unsplash.com/photo-1558048853-3a6dec50becc?w=800&q=85',      # interior white door
        'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=800&q=85',
    ],
    'tashqi-metall-eshik-2000x900': [
        'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=800&q=85',      # metal front door
        'https://images.unsplash.com/photo-1558048853-3a6dec50becc?w=800&q=85',
    ],
    'eshik-tutqichi-nikel': [
        'https://images.unsplash.com/photo-1558048853-3a6dec50becc?w=800&q=85',      # door handle nickel
        'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=800&q=85',
    ],
    'deraza-tirkagichi-roto-nt': [
        'https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800&q=85',
    ],
    'balkon-eshigi-pvc-2100x700': [
        'https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=800&q=85',   # balcony door PVC
        'https://images.unsplash.com/photo-1558048853-3a6dec50becc?w=800&q=85',
    ],
    'mezanin-eshik-yogoch-200x60': [
        'https://images.unsplash.com/photo-1558048853-3a6dec50becc?w=800&q=85',
    ],
    'deraza-germetigi-akril-310ml': [
        'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800&q=85',
    ],

    # ══════════════════════════════════
    # 🪟 QOPLAMALAR
    # ══════════════════════════════════
    'kafel-30x60-oq-mat': [
        'https://images.unsplash.com/photo-1620626011761-996317702519?w=800&q=85',   # white bathroom tiles
        'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&q=85',
    ],
    'granit-kafel-60x60-bej': [
        'https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800&q=85',   # beige granite floor tiles
        'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&q=85',
    ],
    'laminat-8mm-kaindl-1quti': [
        'https://images.unsplash.com/photo-1581858726788-75bc0f6a952d?w=800&q=85',   # laminate floor oak
        'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=85',
    ],
    'podlozhka-isoplaat-5mm': [
        'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=85',
    ],
    'linoleum-3mm-kommersial': [
        'https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800&q=85',   # commercial floor covering
        'https://images.unsplash.com/photo-1581858726788-75bc0f6a952d?w=800&q=85',
    ],
    'spc-vinil-pol-4mm': [
        'https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800&q=85',   # vinyl plank SPC
        'https://images.unsplash.com/photo-1581858726788-75bc0f6a952d?w=800&q=85',
    ],
    'kafel-elim-ceresit-cm11-25kg': [
        'https://images.unsplash.com/photo-1567684014761-b65e2e59b9eb?w=800&q=85',   # tile adhesive bag
        'https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&q=85',
    ],
    'kafel-fuga-keracolor-5kg': [
        'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=800&q=85',      # tile grouting
        'https://images.unsplash.com/photo-1620626011761-996317702519?w=800&q=85',
    ],
    'oboi-vinil-10x053m': [
        'https://images.unsplash.com/photo-1615529162924-f8605388461d?w=800&q=85',   # wallpaper roll
        'https://images.unsplash.com/photo-1589939705384-5185137a7f0f?w=800&q=85',
    ],
    'dekor-panel-3d-gips-60x60': [
        'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=800&q=85',   # 3D decorative wall panel
        'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=800&q=85',
    ],
}


class Command(BaseCommand):
    help = "Mahsulotlarga kategoriyaga mos professional rasmlar yuklab olish"

    def add_arguments(self, parser):
        parser.add_argument('--force', action='store_true',
                            help="Mavjud rasmlarni ham qayta yuklash")
        parser.add_argument('--slug', type=str, default='',
                            help="Faqat shu slug uchun yuklash")

    def handle(self, *args, **options):
        force    = options.get('force', False)
        only_slug = options.get('slug', '').strip()

        media_root   = Path(settings.MEDIA_ROOT)
        products_dir = media_root / 'products'
        products_dir.mkdir(parents=True, exist_ok=True)

        self.stdout.write(self.style.SUCCESS(
            f"\n{'='*60}\n"
            f"🖼️  Kategoriyaga mos rasmlar yuklanmoqda...\n"
            f"{'='*60}"
        ))

        targets = {only_slug: PRODUCT_IMAGES[only_slug]} if only_slug and only_slug in PRODUCT_IMAGES else PRODUCT_IMAGES

        success_count = skip_count = error_count = not_found = 0
        image_fields = ['image', 'image2', 'image3', 'image4']

        for slug, urls in targets.items():
            try:
                product = Product.objects.get(slug=slug)
            except Product.DoesNotExist:
                self.stdout.write(f"  ⚠️  DB da yo'q: {slug}")
                not_found += 1
                continue

            self.stdout.write(f"\n  📦 {product.name[:50]}")

            for i, url in enumerate(urls[:4]):
                field = image_fields[i]
                current = getattr(product, field)

                if current and not force:
                    self.stdout.write(f"       [{field}] ➡️  Mavjud — o'tkazildi")
                    skip_count += 1
                    continue

                ext      = '.jpg'
                fname    = f"{slug}{ext}" if i == 0 else f"{slug}_{i+1}{ext}"
                savepath = products_dir / fname
                relpath  = f"products/{fname}"

                try:
                    self.stdout.write(f"       [{field}] ⬇️  {url[:65]}...", ending='')

                    req = urllib.request.Request(url, headers={
                        'User-Agent': (
                            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                            'AppleWebKit/537.36 (KHTML, like Gecko) '
                            'Chrome/124.0.0.0 Safari/537.36'
                        )
                    })

                    with urllib.request.urlopen(req, timeout=20) as resp:
                        data = resp.read()

                    with open(savepath, 'wb') as f:
                        f.write(data)

                    setattr(product, field, relpath)
                    product.save(update_fields=[field])

                    self.stdout.write(self.style.SUCCESS(f" ✅ {len(data)//1024} KB"))
                    success_count += 1

                except urllib.error.HTTPError as e:
                    self.stdout.write(self.style.ERROR(f" ❌ HTTP {e.code}"))
                    error_count += 1
                except urllib.error.URLError as e:
                    self.stdout.write(self.style.ERROR(f" ❌ URL: {e.reason}"))
                    error_count += 1
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f" ❌ {str(e)[:60]}"))
                    error_count += 1

        self.stdout.write(self.style.SUCCESS(
            f"\n{'='*60}\n"
            f"✅ Yuklandi  : {success_count} ta rasm\n"
            f"➡️  O'tkazildi: {skip_count} ta (allaqachon bor)\n"
            f"❌ Xato      : {error_count} ta\n"
            f"⚠️  DB da yo'q : {not_found} ta slug\n"
            f"{'='*60}\n"
            f"💡 Qayta yuklash: python manage.py download_product_images --force\n"
            f"💡 Bitta mahsulot: python manage.py download_product_images --slug sement-m400-50kg\n"
        ))

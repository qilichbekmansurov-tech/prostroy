from django.core.management.base import BaseCommand
from shop.models import Product
import os


class Command(BaseCommand):
    help = "Mahsulot sluglariga mos rasmlarni biriktirish"

    # Slug → (asosiy rasm, 2-rasm) xaritalash
    IMAGE_MAP = {
        'sement-m400-50kg':               ('sement-m400-50kg.jpg', None),
        'sement-m500-50kg':               ('sement-m500-50kg.jpg', None),
        'gisht-qizil':                    ('gisht-qizil.jpg', 'gisht-qizil_2.jpg'),
        'gisht-oq-silikatsit':            ('gisht-oq-silikatsit.jpg', None),
        'qum-1-tonna':                    ('qum-1-tonna.jpg', None),
        'shagal-1-tonna':                 ('shagal-1-tonna.jpg', None),
        'armatura-d12-1m':                ('armatura-d12-1m.jpg', None),
        'armatura-d8-1m':                 ('armatura-d8-1m.jpg', None),
        'gidroizolyatsiya-penetron-25kg': ('gidroizolyatsiya-penetron-25kg.jpg', None),
        'penoplast-5sm':                  ('osb-plita-12mm.jpg', None),
        'mineral-paxta-rockwool-5sm':     ('dsp-plita-12mm.jpg', None),
        'profil-metall-60x40x2':          ('armatura-d12-1m.jpg', None),
        'kran-uch-tomonlama':             ('kran-tor-filtri-05.jpg', None),
        'kabel-vvg-2x15':                 ('kabel-nym-3x25_2.jpg', None),
        'kabel-kanali-25x16':             ('kabel-nym-3x25_2.jpg', None),
        'profil-alyuminiy-30x30':         ('taxta-25x150x6000.jpg', None),
        'shipakle-vetonit-lr-20kg':       ('shtukaturka-knauf-rotband-30kg.jpg', None),
        'truba-ppr-20mm':                 ('truba-ppr-20mm.jpg', 'truba-ppr-20mm_2.jpg'),
        'truba-ppr-25mm':                 ('truba-ppr-25mm.jpg', None),
        'kran-tor-filtri-05':             ('kran-tor-filtri-05.jpg', None),
        'aralashtirlich-lavabo-xrom':     ('aralashtirlich-lavabo-xrom.jpg', 'aralashtirlich-lavabo-xrom_2.jpg'),
        'aralashtirgich-vanna-xrom':      ('aralashtirgich-vanna-xrom.jpg', 'aralashtirgich-vanna-xrom_2.jpg'),
        'vanna-akril-150':                ('vanna-akril-150.jpg', None),
        'unitaz-oq-komplekt':             ('unitaz-oq-komplekt.jpg', 'unitaz-oq-komplekt_2.jpg'),
        'dush-kabinasi-80x80':            ('dush-kabinasi-80x80.jpg', None),
        'termometr-quvur':                ('termometr-quvur.jpg', None),
        'kabel-nym-3x25':                 ('kabel-nym-3x25_2.jpg', None),
        'rozetka-schuko-oq':              ('rozetka-schuko-oq.jpg', 'rozetka-schuko-oq_2.jpg'),
        'kalit-bir-kanallik-oq':          ('kalit-bir-kanallik-oq.jpg', None),
        'elektr-paneli-12modulli':        ('elektr-paneli-12modulli.jpg', None),
        'avtomat-16a-1p-c16':             ('avtomat-16a-1p-c16.jpg', None),
        'led-chiroq-10w-e27':             ('led-chiroq-10w-e27.jpg', 'led-chiroq-10w-e27_2.jpg'),
        'elektr-olchagich-1-fazali':      ('elektr-olchagich-1-fazali.jpg', None),
        'ups-650va':                      ('ups-650va.jpg', None),
        'taxta-25x150x6000':              ('taxta-25x150x6000.jpg', 'taxta-25x150x6000_2.jpg'),
        'fanera-9mm':                     ('fanera-9mm.jpg', None),
        'osb-plita-12mm':                 ('osb-plita-12mm.jpg', 'osb-plita-12mm_2.jpg'),
        'dsp-plita-12mm':                 ('dsp-plita-12mm.jpg', None),
        'mdf-boyoqli-16mm':               ('mdf-boyoqli-16mm.jpg', None),
        'yogoch-himoya-vosku-1l':         ('yogoch-himoya-vosku-1l.jpg', None),
        'yogoch-parket-14mm':             ('yogoch-parket-14mm.jpg', 'yogoch-parket-14mm_2.jpg'),
        'boyoq-dulux-oq-3kg':             ('boyoq-dulux-oq-3kg.jpg', 'boyoq-dulux-oq-3kg_2.jpg'),
        'boyoq-caparol-fasad-15kg':       ('boyoq-caparol-fasad-15kg.jpg', None),
        'shtukaturka-knauf-rotband-30kg': ('shtukaturka-knauf-rotband-30kg.jpg', None),
        'shtukaturka-weber-25kg':         ('shtukaturka-weber-25kg.jpg', None),
        'grunt-caparol-tiefengrund-10l':  ('grunt-caparol-tiefengrund-10l.jpg', None),
        'epoksid-boyoq-2kg':              ('epoksid-boyoq-2kg.jpg', None),
        'silikon-germetik-oq-310ml':      ('silikon-germetik-oq-310ml.jpg', None),
        'yogoch-lak-yarim-mat-1l':        ('yogoch-lak-yarim-mat-1l.jpg', None),
        'dekorativ-shtukaturka-baumit-25kg': ('dekorativ-shtukaturka-baumit-25kg.jpg', 'dekorativ-shtukaturka-baumit-25kg_2.jpg'),
        'bolga-stanley-fatmax-500g':      ('bolga-stanley-fatmax-500g.jpg', 'bolga-stanley-fatmax-500g_2.jpg'),
        'burgu-bosch-gsb-16re':           ('burgu-bosch-gsb-16re.jpg', 'burgu-bosch-gsb-16re_2.jpg'),
        'perforator-makita-hr2470':       ('perforator-makita-hr2470.jpg', 'perforator-makita-hr2470_2.jpg'),
        'ushm-bosch-gws7-125':            ('ushm-bosch-gws7-125.jpg', 'ushm-bosch-gws7-125_2.jpg'),
        'parket-bolga-3kg':               ('parket-bolga-3kg.jpg', None),
        'kafel-kesish-dewalt':            ('kafel-kesish-dewalt.jpg', 'kafel-kesish-dewalt_2.jpg'),
        'roulette-stanley-5m':            ('roulette-stanley-5m.jpg', None),
        'gaz-quvur-kaliti-300mm':         ('gaz-quvur-kaliti-300mm.jpg', None),
        'lazer-nivelirovka-bosch-gll380': ('lazer-nivelirovka-bosch-gll380.jpg', 'lazer-nivelirovka-bosch-gll380_2.jpg'),
        'gajus-toplam-no3':               ('gajus-toplam-no3.jpg', None),
        'plastik-deraza-1000x1200':       ('plastik-deraza-1000x1200.jpg', 'plastik-deraza-1000x1200_2.jpg'),
        'ichki-eshik-mdf-oq-200x80':      ('ichki-eshik-mdf-oq-200x80_2.jpg', None),
        'tashqi-metall-eshik-2000x900':   ('tashqi-metall-eshik-2000x900.jpg', 'tashqi-metall-eshik-2000x900_2.jpg'),
        'deraza-tirkagichi-roto-nt':      ('deraza-tirkagichi-roto-nt.jpg', None),
        'eshik-tutqichi-nikel':            ('deraza-tirkagichi-roto-nt.jpg', None),
        'balkon-eshigi-pvc-2100x700':     ('balkon-eshigi-pvc-2100x700.jpg', 'balkon-eshigi-pvc-2100x700_2.jpg'),
        'mezanin-eshik-yogoch-200x60':    ('mezanin-eshik-yogoch-200x60.jpg', None),
        'deraza-germetigi-akril-310ml':   ('deraza-germetigi-akril-310ml.jpg', None),
        'kafel-30x60-oq-mat':             ('kafel-30x60-oq-mat.jpg', 'kafel-30x60-oq-mat_2.jpg'),
        'granit-kafel-60x60-bej':         ('granit-kafel-60x60-bej.jpg', 'granit-kafel-60x60-bej_2.jpg'),
        'laminat-8mm-kaindl-1quti':       ('laminat-8mm-kaindl-1quti.jpg', 'laminat-8mm-kaindl-1quti_2.jpg'),
        'podlozhka-isoplaat-5mm':         ('podlozhka-isoplaat-5mm.jpg', None),
        'linoleum-3mm-kommersial':        ('linoleum-3mm-kommersial.jpg', None),
        'spc-vinil-pol-4mm':              ('spc-vinil-pol-4mm.jpg', 'spc-vinil-pol-4mm_2.jpg'),
        'kafel-elim-ceresit-cm11-25kg':   ('kafel-elim-ceresit-cm11-25kg.jpg', None),
        'kafel-fuga-keracolor-5kg':       ('kafel-fuga-keracolor-5kg.jpg', None),
        'oboi-vinil-10x053m':             ('oboi-vinil-10x053m.jpg', 'oboi-vinil-10x053m_2.jpg'),
        'dekor-panel-3d-gips-60x60':      ('dekor-panel-3d-gips-60x60.jpg', 'dekor-panel-3d-gips-60x60_2.jpg'),
    }

    def handle(self, *args, **kwargs):
        updated = 0
        skipped = 0
        not_found = 0

        self.stdout.write("🖼️  Mahsulot rasmlarini biriktirish boshlandi...\n")

        for slug, (img1, img2) in self.IMAGE_MAP.items():
            try:
                product = Product.objects.get(slug=slug)
            except Product.DoesNotExist:
                self.stdout.write(f"  ⚠️  Mahsulot topilmadi: {slug}")
                not_found += 1
                continue

            changed = False
            fields_to_update = []

            # Asosiy rasm
            if img1:
                img1_path = f"products/{img1}"
                if not product.image or product.image.name != img1_path:
                    product.image = img1_path
                    fields_to_update.append('image')
                    changed = True

            # 2-rasm
            if img2:
                img2_path = f"products/{img2}"
                if not product.image2 or product.image2.name != img2_path:
                    product.image2 = img2_path
                    fields_to_update.append('image2')
                    changed = True

            if changed:
                product.save(update_fields=fields_to_update)
                self.stdout.write(f"  ✅ {product.name[:50]}")
                updated += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"\n{'='*50}\n"
            f"✅ Yangilandi: {updated} ta\n"
            f"⏭️  O'tkazildi (allaqachon bor): {skipped} ta\n"
            f"❌ Topilmadi: {not_found} ta\n"
            f"{'='*50}"
        ))

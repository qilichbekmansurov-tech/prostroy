from django.core.management.base import BaseCommand
from shop.models import Category, Product


class Command(BaseCommand):
    help = "Namuna ma'lumotlarni yuklash"

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Barcha mahsulot va kategoriyalarni o\'chirish va qayta yuklash',
        )

    def handle(self, *args, **kwargs):
        if kwargs.get('reset'):
            self.stdout.write('🗑️  Barcha mahsulotlar o\'chirilmoqda...')
            from shop.models import OrderItem
            OrderItem.objects.filter(product__isnull=False).update(product=None)
            Product.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.WARNING('   ✅ Tozalandi!\n'))
        self.stdout.write("Kategoriyalar yaratilmoqda...")

        categories_data = [
            {'name': 'Qurilish materiallari', 'slug': 'qurilish-materiallari', 'icon': '🏗️',
             'description': 'Sement, g\'isht, qum va boshqa qurilish materiallari'},
            {'name': 'Santexnika', 'slug': 'santexnika', 'icon': '🚿',
             'description': 'Trubalar, kranlar, vannalar va boshqa santexnika'},
            {'name': 'Elektr materiallari', 'slug': 'elektr-materiallari', 'icon': '⚡',
             'description': 'Kabellar, rozetkalar, kalitlar va boshqa elektr jihozlari'},
            {'name': 'Yog\'och mahsulotlar', 'slug': 'yogoch-mahsulotlar', 'icon': '🪵',
             'description': 'Taxta, plita, laminat va boshqa yog\'och mahsulotlar'},
            {'name': 'Bo\'yoq va qoplama', 'slug': 'boyoq-va-qoplama', 'icon': '🎨',
             'description': 'Bo\'yoqlar, laklar, shtukaturka va boshqa qoplamalar'},
            {'name': 'Asboblar', 'slug': 'asboblar', 'icon': '🔧',
             'description': 'Qurilish va ta\'mirlash asboblari'},
            {'name': 'Derazalar va eshiklar', 'slug': 'derazalar-va-eshiklar', 'icon': '🚪',
             'description': 'Plastik va metall derazalar, eshiklar'},
            {'name': 'Qoplamalar', 'slug': 'qoplamalar', 'icon': '🪟',
             'description': 'Kafel, granit, linoleum va boshqa qoplamalar'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = cat
            if created:
                self.stdout.write(f"  ✅ Kategoriya yaratildi: {cat.name}")
            else:
                self.stdout.write(f"  ℹ️  Mavjud: {cat.name}")

        self.stdout.write("\nMahsulotlar yaratilmoqda...")

        products_data = [

            # ══════════════════════════════════════════
            # 🏗️ QURILISH MATERIALLARI (12 ta mahsulot)
            # ══════════════════════════════════════════
            {
                'name': 'Sement M400 (50 kg)',
                'slug': 'sement-m400-50kg',
                'category': 'qurilish-materiallari',
                'price': 85000, 'old_price': 95000,
                'stock': 500, 'unit': 'qop',
                'is_featured': True, 'is_available': True,
                'brand': 'Quvvasement',
                'short_description': 'Yuqori mustahkamlikdagi M400 sement, universal qurilish ishlari uchun.',
                'description': (
                    'Quvvasement M400 — eng ko\'p ishlatiladigan qurilish sementi. '
                    'Beton va temir-beton konstruksiyalar, g\'isht terish, shtukaturka va suvoq ishlari uchun ideal. '
                    'Tarkibi: klinker 90%, gips 5%, mineral qo\'shimchalar 5%. '
                    'Mustahkamligi: 28 kunda 40 MPa. Qorishma qotish vaqti: 45 daqiqa. '
                    'Namlikdan himoyalangan qoplama — uzoq muddatli saqlash imkonini beradi. '
                    'GOST 31108-2003 standartiga mos.'
                ),
            },
            {
                'name': 'Sement M500 (50 kg)',
                'slug': 'sement-m500-50kg',
                'category': 'qurilish-materiallari',
                'price': 98000, 'old_price': 110000,
                'stock': 300, 'unit': 'qop',
                'is_featured': False, 'is_new': True, 'is_available': True,
                'brand': 'Quvvasement',
                'short_description': 'Eng mustahkam M500 sement, poydevor va yukli konstruksiyalar uchun.',
                'description': (
                    'Quvvasement M500 — yuqori mustahkamlikdagi premium sement. '
                    'Poydevor qurishda, ko\'prik va bino loyihalarida qo\'llaniladi. '
                    '28 kunda mustahkamligi 50 MPa ga yetadi. '
                    'Sovuqqa va namga chidamliligi yuqori. '
                    'Aralashuv nisbati: 1 qop sement + 3 qism qum + 0.5 qism suv. '
                    'ISO 9001 sertifikati mavjud.'
                ),
            },
            {
                'name': 'G\'isht qizil (1 dona)',
                'slug': 'gisht-qizil',
                'category': 'qurilish-materiallari',
                'price': 900, 'old_price': None,
                'stock': 10000, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'O\'zbek G\'isht',
                'short_description': 'Klassik pishiq qizil g\'isht, devor va ustun qurishda sinovdan o\'tgan.',
                'description': (
                    'Yuqori temperatura (1000°C) da pishirilgan qizil g\'isht. '
                    'O\'lchamlari: 250x120x65 mm. Og\'irligi: taxminan 3.6 kg. '
                    'Qabul qilingan yukni ko\'tarish qobiliyati: 150 kg/sm². '
                    'Suv shimish darajasi: 8-12%. Sovuqqa chidamliligi: F50. '
                    'Bir qator devor uchun 1 m²ga 51 dona kerak bo\'ladi. '
                    'GOST 530-2012 talablariga javob beradi.'
                ),
            },
            {
                'name': 'G\'isht oq silikatsit (1 dona)',
                'slug': 'gisht-oq-silikatsit',
                'category': 'qurilish-materiallari',
                'price': 1100, 'old_price': None,
                'stock': 8000, 'unit': 'dona',
                'is_available': True, 'is_new': True,
                'brand': 'SilicatBuild',
                'short_description': 'Silikatsit oq g\'isht — issiqlik va tovush izolyatsiyasi a\'lo.',
                'description': (
                    'Silikatsit (oq) g\'isht — qumsement va ohak aralashmasidan ishlab chiqarilgan. '
                    'O\'lchamlari: 250x120x88 mm (1.4 NF). '
                    'Issiqlik o\'tkazuvchanligi: 0.38 W/(m·K). '
                    'Ichki devorlar va bo\'linmalar uchun ideal — tovush o\'tkazmasligi yuqori. '
                    'Tashqi haroratga chidamlilik: -40°C dan +600°C gacha. '
                    'Radiatsiyadan himoya xususiyatiga ega.'
                ),
            },
            {
                'name': 'Qum qurilish (1 tonna)',
                'slug': 'qum-1-tonna',
                'category': 'qurilish-materiallari',
                'price': 250000, 'old_price': None,
                'stock': 100, 'unit': 'tonna',
                'is_available': True,
                'brand': '',
                'short_description': 'Toza daryo qumi, qurilish va bezak ishlari uchun.',
                'description': (
                    'Toza, yuvib tayyorlangan daryo qumi. '
                    'Fraksiya: 0.1-2.5 mm. Namlik: max 5%. '
                    'Loy aralashmasi: 1% dan kam. '
                    'Beton qorishmalari, shtukaturka va kafel yopish uchun mos. '
                    'Yirik hajmli buyurtmalarda 5% chegirma beriladi.'
                ),
            },
            {
                'name': 'Shag\'al (1 tonna)',
                'slug': 'shagal-1-tonna',
                'category': 'qurilish-materiallari',
                'price': 300000, 'old_price': None,
                'stock': 80, 'unit': 'tonna',
                'is_available': True,
                'brand': '',
                'short_description': 'Granit shag\'al, beton qorishmalari uchun optimal.',
                'description': (
                    'Granit jinsidan ezilgan shag\'al. Fraksiya: 5-20 mm. '
                    'Yuqori qattiqlik ko\'rsatkichi: 1200 kg/m³. '
                    'Poydevor, yo\'l qurilishi va beton elementlari uchun ishlatiladi. '
                    'GOST 8267-93 standartiga mos. '
                    'Namligi: 0.5% dan kam.'
                ),
            },
            {
                'name': 'Armatura d12 (1 m)',
                'slug': 'armatura-d12-1m',
                'category': 'qurilish-materiallari',
                'price': 32000, 'old_price': 38000,
                'stock': 1000, 'unit': 'm',
                'is_featured': True, 'is_available': True,
                'brand': 'MetalPro',
                'short_description': 'Nervürlü po\'lat armatura, temir-beton konstruksiyalar uchun.',
                'description': (
                    'A400 (AIII) klassidagi po\'lat armatura. Diametri: 12 mm. '
                    'Og\'irligi: 0.888 kg/m. Chidamlilik: 600 MPa. '
                    'Poydevor, ustun, to\'sin va plitalar uchun ishlatiladi. '
                    'Yuzasidagi nervürlar beton bilan mahkam bog\'lanishni ta\'minlaydi. '
                    'GOST 5781-82 talablariga mos. Korroziyaga qarshi yog\' bilan qoplangan.'
                ),
            },
            {
                'name': 'Armatura d8 (1 m)',
                'slug': 'armatura-d8-1m',
                'category': 'qurilish-materiallari',
                'price': 18000, 'old_price': None,
                'stock': 1200, 'unit': 'm',
                'is_available': True,
                'brand': 'MetalPro',
                'short_description': 'Ingichka armatura, yengil konstruksiyalar va to\'r ishlari uchun.',
                'description': (
                    'A240 (AI) klassidagi tekis yuzali armatura. Diametri: 8 mm. '
                    'Og\'irligi: 0.395 kg/m. '
                    'Kafel yopish to\'ri, plitka osti armaturasi va dekorativ ishlarda qo\'llaniladi. '
                    'Metall to\'r va tig\'iz konstruksiyalar uchun ideal. '
                    'GOST 5781-82 ga mos.'
                ),
            },
            {
                'name': 'Profil metall 60x40x2 (6 m)',
                'slug': 'profil-metall-60x40x2',
                'category': 'qurilish-materiallari',
                'price': 145000, 'old_price': 160000,
                'stock': 150, 'unit': 'dona',
                'is_available': True, 'is_new': True,
                'brand': 'SteelMax',
                'short_description': 'To\'rtburchak kesimli metall profil, metall konstruksiyalar uchun.',
                'description': (
                    'Sovuq deformatsiyalangan po\'lat truba-profil. '
                    'O\'lchamlari: 60x40 mm, devor qalinligi: 2 mm, uzunligi: 6 m. '
                    'Og\'irligi: 7.2 kg/dona. '
                    'Metal-plastik derazalar rami, eshik ramkasi va yengil metal konstruksiyalar uchun. '
                    'Rux bilan galvanizatsiya qilingan — atmosfera ta\'siriga chidamli. '
                    'GOST 8645-68 ga mos.'
                ),
            },
            {
                'name': 'Gidroizolyatsiya Penеtron (25 kg)',
                'slug': 'gidroizolyatsiya-penetron-25kg',
                'category': 'qurilish-materiallari',
                'price': 420000, 'old_price': 480000,
                'stock': 40, 'unit': 'qop',
                'is_featured': True, 'is_available': True,
                'brand': 'Penetron',
                'short_description': 'Kapillyar gidroizolyatsiya — suv o\'tkazmaydigan beton yaratadi.',
                'description': (
                    'Penetron — sementga asoslangan kapillyar gidroizolyatsiya materiali. '
                    'Beton tarkibiga singib kirib, suv o\'tkazmaydigan kristall hosil qiladi. '
                    'Qo\'llanish joylari: poydevor, er osti inshootlari, hovuz, suv ombori. '
                    'Bosimga chidamlilik: 12 atm. Harorat: -50°C dan +130°C gacha. '
                    'Yupqa aralashma tayyorlash: 350 g/l suv. '
                    'Amaliy muddati: 25 yildan ortiq. ICCMC sertifikati mavjud.'
                ),
            },
            {
                'name': 'Ko\'pirtirilgan polistirol (penoplast) 5sm (1 m²)',
                'slug': 'penoplast-5sm',
                'category': 'qurilish-materiallari',
                'price': 55000, 'old_price': None,
                'stock': 200, 'unit': 'm²',
                'is_available': True,
                'brand': 'IzoPro',
                'short_description': 'Devor va ship issiqlik izolyatsiyasi uchun penoplast.',
                'description': (
                    'PSB-S-25 markali ko\'pirtirilgan polistirol. Qalinligi: 50 mm. '
                    'Issiqlik o\'tkazuvchanligi: 0.038 W/(m·K). '
                    'Og\'irligi: 1.25 kg/m². Suv shimishi: <2%. '
                    'Devor va shift issiqlik izolyatsiyasi, podval qoplamasida qo\'llaniladi. '
                    'Kesiladigan: oddiy pichoq bilan. GOST 15588-2014 ga mos.'
                ),
            },
            {
                'name': 'Mineral paxta (Rockwool) 5sm (1 m²)',
                'slug': 'mineral-paxta-rockwool-5sm',
                'category': 'qurilish-materiallari',
                'price': 78000, 'old_price': 88000,
                'stock': 150, 'unit': 'm²',
                'is_new': True, 'is_available': True,
                'brand': 'Rockwool',
                'short_description': 'Bazalt tolali mineral paxta — issiqlik va tovush izolyatsiyasining eng yaxshisi.',
                'description': (
                    'Rockwool LIGHT BATTS — bazalt tolali issiqlik-tovush izolyatsiyasi. '
                    'Qalinligi: 50 mm. Zichligi: 30-35 kg/m³. '
                    'Issiqlik o\'tkazuvchanligi: 0.035 W/(m·K). '
                    'Yong\'inga chidamlilik: A1 sinf (yonmaydigan). '
                    'Devor, ship, tom va bo\'lim devorlarida ishlatiladigan eng samarali izolyatsiya. '
                    'Inson salomatligiga zararsiz — ekologik toza mahsulot.'
                ),
            },

            # ══════════════════════════════════
            # 🚿 SANTEXNIKA (10 ta mahsulot)
            # ══════════════════════════════════
            {
                'name': 'Truba PPR 20mm issiq/sovuq (1 m)',
                'slug': 'truba-ppr-20mm',
                'category': 'santexnika',
                'price': 15000, 'old_price': None,
                'stock': 500, 'unit': 'm',
                'is_featured': True, 'is_available': True,
                'brand': 'Wavin',
                'short_description': 'Issiq va sovuq suv uchun PPR polipropilen truba, 20 mm.',
                'description': (
                    'Wavin Ekoplastik PPR truba — issiq va sovuq suv ta\'minoti uchun. '
                    'Diametri: 20 mm. Devor qalinligi: 3.4 mm. '
                    'Ishchi bosim: 25°C da 20 bar, 75°C da 10 bar. '
                    'Harorat oralig\'i: -10°C dan +95°C gacha. '
                    'Qayta ishlanishi mumkin bo\'lgan ekologik toza material. '
                    'Ulash usuli: payvandlash mufta yordamida. '
                    'Xizmat muddati: 50 yildan ortiq. ISO 15874 sertifikati.'
                ),
            },
            {
                'name': 'Truba PPR 25mm (1 m)',
                'slug': 'truba-ppr-25mm',
                'category': 'santexnika',
                'price': 22000, 'old_price': None,
                'stock': 300, 'unit': 'm',
                'is_available': True,
                'brand': 'Wavin',
                'short_description': 'Katta diametrli PPR truba, asosiy suv o\'tkazish uchun.',
                'description': (
                    'Wavin Ekoplastik PPR truba 25 mm. '
                    'Devor qalinligi: 4.2 mm. '
                    'Uy ichidagi asosiy suv o\'tkazish quvuri va stoyaklar uchun mos. '
                    'Bosimga chidamliligi: 25°C da 20 bar. '
                    'Payvandlash usuli bilan oson montaj qilinadi. ISO 15874.'
                ),
            },
            {
                'name': 'Kran to\'r filtri 1/2" (burchak)',
                'slug': 'kran-tor-filtri-05',
                'category': 'santexnika',
                'price': 38000, 'old_price': 45000,
                'stock': 60, 'unit': 'dona',
                'is_available': True, 'is_new': True,
                'brand': 'Valtec',
                'short_description': 'Suv tizimlarini qo\'pol kir va zarrachalardan tozalovchi filtr-kran.',
                'description': (
                    'Valtec latundan yasalgan burchak shaklidagi to\'r filtr. '
                    'O\'tish: 1/2" (DN15). Bosim: max 16 bar. '
                    'Harorat: -10°C dan +110°C gacha. '
                    'To\'r teshigi: 500 mkm. '
                    'Tozalash uchun ochiladigan qopqoqli dizayn. '
                    'Suv hisoblagichlari va armaturani zarrachalardan himoya qiladi. '
                    'GOST R 51973 ga mos.'
                ),
            },
            {
                'name': 'Kran uch tomonlama mis 1/2"',
                'slug': 'kran-uch-tomonlama',
                'category': 'santexnika',
                'price': 45000, 'old_price': 60000,
                'stock': 80, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'BrassCo',
                'short_description': 'Uch tomonlama (sharovoy) mis kran — suv oqimini nazorat qilish uchun.',
                'description': (
                    'Mis-rux qotishmasidan yasalgan sharovoy kran. '
                    'Diametri: 1/2" (15 mm). Bosim: 25 bar gacha. '
                    'Harorat: -20°C dan +150°C gacha. '
                    'Rezina halqa (PTFE) muhrlash — suv sizmaydi. '
                    '90° burilishda to\'liq yopiladi va ochiladi. '
                    'Issiq va sovuq suv tizimlarida universal qo\'llaniladi. '
                    'Kafolat muddati: 3 yil.'
                ),
            },
            {
                'name': 'Aralashtirgich lavabo uchun (xrom)',
                'slug': 'aralashtirlich-lavabo-xrom',
                'category': 'santexnika',
                'price': 320000, 'old_price': 380000,
                'stock': 25, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Grohe',
                'short_description': 'Grohe xrom aralashtirgich — zamonaviy dizayn va uzoq xizmat.',
                'description': (
                    'Grohe Start Flow lavabo uchun bir dastaglik aralashtirgich. '
                    'Material: pirinj (mis qotishma), xrom qoplama. '
                    'Suv sarfini kamaytiruvchi havo kiritgich o\'rnatilgan (8.3 l/daqiqa). '
                    'Keramik patron: 35 mm. '
                    'Bosim diapazoni: 0.5-5 bar. '
                    'Ulash: G 3/8" shlangi bilan (kiritilgan). '
                    '5 yil kafolat. Ekologik sertifikat mavjud.'
                ),
            },
            {
                'name': 'Aralashtirgich vanna uchun (xrom)',
                'slug': 'aralashtirgich-vanna-xrom',
                'category': 'santexnika',
                'price': 580000, 'old_price': 650000,
                'stock': 15, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Hansgrohe',
                'short_description': 'Hansgrohe vanna va dush uchun universal aralashtirgich.',
                'description': (
                    'Hansgrohe Logis vanna uchun ikki xizmatli aralashtirgich. '
                    'Vannaga quyish va dush rejimi almashtiriladigan. '
                    'Diverter (o\'tkazgich) o\'rnatilgan. '
                    'Xrom qoplama — korroziyaga chidamli. '
                    'Keramik patron: 40 mm. '
                    'Dush shlangiga ulagich: G 1/2". '
                    '5 yil kafolat. Germaniya ishlab chiqarishi.'
                ),
            },
            {
                'name': 'Vanna akril 150x70 sm',
                'slug': 'vanna-akril-150',
                'category': 'santexnika',
                'price': 1200000, 'old_price': None,
                'stock': 10, 'unit': 'dona',
                'is_available': True,
                'brand': 'Roca',
                'short_description': 'Roca akril vanna, klassik shakl va qulay o\'lcham.',
                'description': (
                    'Roca CONTESA akril vanna. O\'lchamlari: 150x70 sm, balandligi: 40 sm. '
                    'Material: 4 mm qalinlikdagi PMMA akril, po\'lat tayanch ramkali. '
                    'Rangi: Oq (RAL 9003). '
                    'Hajmi: 180 litr. Og\'irligi: 28 kg. '
                    'Yig\'ish uchun oyoqlar va to\'kish armaturasi kiritilgan. '
                    'Yuzasi zarba va kimyoviy moddalarga chidamli. '
                    '2 yil ishlab chiqaruvchi kafolati.'
                ),
            },
            {
                'name': 'Unitaz o\'tirg\'ichli (oq)',
                'slug': 'unitaz-oq-komplekt',
                'category': 'santexnika',
                'price': 890000, 'old_price': 1050000,
                'stock': 20, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Cersanit',
                'short_description': 'Cersanit unitaz komplekti — bak, qopqoq va montaj to\'plami bilan.',
                'description': (
                    'Cersanit ETIUDA unitaz komplekti. '
                    'Material: santexnik farfor. Rangi: Oq. '
                    'Yuvish tizimi: 3/6 litr (tejamkor ikki bosimli). '
                    'Ulash turi: pastki (orqa) ulanish. '
                    'O\'tirg\'ich: yopiluvchi (Soft-Close) tirnqich bilan. '
                    'Bak: yuqoriga o\'rnatma, plastik. '
                    'Kafolat: 5 yil. Komplektda: boltlar, muftalar, shlangi.'
                ),
            },
            {
                'name': 'Dush kabinasi 80x80 sm',
                'slug': 'dush-kabinasi-80x80',
                'category': 'santexnika',
                'price': 2800000, 'old_price': 3200000,
                'stock': 8, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Ravak',
                'short_description': 'Ravak dush kabinasi — shisha eshikli, pallet bilan to\'liq komplekt.',
                'description': (
                    'Ravak BRILLIANT dush kabinasi. O\'lchamlari: 80x80 sm. '
                    'Shisha qalinligi: 6 mm (toughened glass). '
                    'Profil: kraxmal-xrom qoplamali alyuminiy. '
                    'Pallet: akril, balandligi 15 sm. '
                    'Eshik turi: sirkali burilma. '
                    'Mivzolatning o\'rnatilgan magnit muhri suv sizmaydi. '
                    'To\'liq montaj yo\'riqnomasi va qismlar kiritilgan. '
                    '2 yil kafolat.'
                ),
            },
            {
                'name': 'Issiqlik o\'lchagich (termometr) quvur uchun',
                'slug': 'termometr-quvur',
                'category': 'santexnika',
                'price': 65000, 'old_price': None,
                'stock': 40, 'unit': 'dona',
                'is_new': True, 'is_available': True,
                'brand': 'Watts',
                'short_description': 'Quvurlardagi suv haroratini aniq ko\'rsatuvchi bimetal termometr.',
                'description': (
                    'Watts T90 bimetal termometr. O\'lchash oralig\'i: 0-120°C. '
                    'Diametri: 63 mm. Ip: G1/2" (1/4 turn). '
                    'Suv isitish tizimlarida, qozonxona kirish/chiqish quvurlarida o\'rnatiladi. '
                    'Material: pirinj uy, shisha dial. '
                    'Aniqligi: ±2°C. Uzunligi: 50 mm (quvurga kiradigan qism).'
                ),
            },

            # ══════════════════════════════════════════
            # ⚡ ELEKTR MATERIALLARI (10 ta mahsulot)
            # ══════════════════════════════════════════
            {
                'name': 'Kabel NYM 3x2.5 (1 m)',
                'slug': 'kabel-nym-3x25',
                'category': 'elektr-materiallari',
                'price': 12500, 'old_price': None,
                'stock': 800, 'unit': 'm',
                'is_featured': True, 'is_available': True,
                'brand': 'Energokabel',
                'short_description': 'NYM 3x2.5 mm² kabel — rozetkalar va yoritish uchun standart.',
                'description': (
                    'NYM 3x2.5 mm² mis o\'tkizgichli kabel. '
                    'Konduksi: 3 ta mis o\'tkizgich (faza, nol, yer). '
                    'Izolyatsiya: PVC, tashqi qoplama: tsiklit. '
                    'Nominal kuchlanish: 300/500 V. '
                    'Ruxsat etilgan tok: 23 A (havoda), 20 A (yerga). '
                    'Harorat oralig\'i: -40°C dan +70°C gacha. '
                    'Qurilishlarda rozetkalar, konditsionerlar va elektr plitalar uchun. '
                    'GOST 31996-2012 ga mos.'
                ),
            },
            {
                'name': 'Kabel VVG 2x1.5 (1 m)',
                'slug': 'kabel-vvg-2x15',
                'category': 'elektr-materiallari',
                'price': 7500, 'old_price': None,
                'stock': 1000, 'unit': 'm',
                'is_available': True,
                'brand': 'Energokabel',
                'short_description': 'VVG 2x1.5 mm² yoritish chizig\'i uchun iqtisodiy kabel.',
                'description': (
                    'VVG 2x1.5 mm² mis o\'tkizgichli kuchlanish kabeli. '
                    'Yoritish va mayda kuchlanishli qurilmalar uchun. '
                    'Nominal kuchlanish: 0.66 kV. Tok: 14 A. '
                    'PVC izolyatsiya — mexanik ta\'sirga chidamli. '
                    'Yashirin va ochiq yotqizishga mos. GOST 31996-2012.'
                ),
            },
            {
                'name': 'Rozetka schuko yer bilan (oq)',
                'slug': 'rozetka-schuko-oq',
                'category': 'elektr-materiallari',
                'price': 22000, 'old_price': 28000,
                'stock': 150, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Legrand',
                'short_description': 'Legrand Valena rozetka — yerlash bilan, IP21, Schuko standart.',
                'description': (
                    'Legrand Valena 774402 rozetka. '
                    'Yer ulanishi (Schuko, PE) o\'rnatilgan. '
                    'Nominal kuchlanish: 250 V, tok: 16 A. '
                    'Himoya darajasi: IP21 (ichki qo\'llanish). '
                    'Material: PC plastik, oq. '
                    'O\'rnatish turi: yashirin (55 mm korobka uchun). '
                    'O\'tkizgich kesimi: 1.5-2.5 mm². '
                    'IEC 60884-1 standartiga mos. Frantsiya ishlab chiqarishi.'
                ),
            },
            {
                'name': 'Kalit bir kanallik (oq)',
                'slug': 'kalit-bir-kanallik-oq',
                'category': 'elektr-materiallari',
                'price': 18000, 'old_price': None,
                'stock': 200, 'unit': 'dona',
                'is_available': True,
                'brand': 'Legrand',
                'short_description': 'Legrand Valena bir kanallik yoritish kaliti.',
                'description': (
                    'Legrand Valena 774401 yoritish kaliti. '
                    'Nominal kuchlanish: 250 V, tok: 10 A. '
                    'O\'rnatish: yashirin (55 mm plastron). '
                    'Material: PC plastik, oq. '
                    'Mexanik ishlash resursi: 40 000 marta. '
                    'Dizayn Legrand Valena seriyasiga mos.'
                ),
            },
            {
                'name': 'Elektr paneli (schit) 12 modulli',
                'slug': 'elektr-paneli-12modulli',
                'category': 'elektr-materiallari',
                'price': 185000, 'old_price': 210000,
                'stock': 30, 'unit': 'dona',
                'is_featured': True, 'is_new': True, 'is_available': True,
                'brand': 'ABB',
                'short_description': 'ABB 12 modulli plastik elektr schiti — devor yashirin o\'rnatish.',
                'description': (
                    'ABB Basic M plastik avariya schiti. '
                    'Modullar soni: 12 (1P). '
                    'O\'rnatish: yashirin (devorga). IP40 himoya. '
                    'Din-reykasi: 1 ta (136 mm). Nol va yer shinasi o\'rnatilgan. '
                    'Material: tebranishga chidamli plastik. '
                    'Xona, kvartira yoki kichik ofis uchun ideal. '
                    'IEC 61439-3 sertifikati.'
                ),
            },
            {
                'name': 'Avtomat 16A (1P, C16)',
                'slug': 'avtomat-16a-1p-c16',
                'category': 'elektr-materiallari',
                'price': 45000, 'old_price': 52000,
                'stock': 100, 'unit': 'dona',
                'is_available': True,
                'brand': 'ABB',
                'short_description': 'ABB 16A avtomatik uzgich — rozetka va elektr liniyalarni himoya qiladi.',
                'description': (
                    'ABB S201 C16 avtomatik uzgich (circuit breaker). '
                    'Tok: 16 A. Qutblilik: 1P. Egri: C. '
                    'Nominal kuchlanish: 230/400 V. '
                    'Qisqa tutashuv quvvati: 6 kA. '
                    'Mexanik resurs: 20 000 kommutatsiya. '
                    'DIN-reykaga o\'rnatiladi. IEC 60898-1 ga mos.'
                ),
            },
            {
                'name': 'LED chiroq 10W E27 (kunduzgi)',
                'slug': 'led-chiroq-10w-e27',
                'category': 'elektr-materiallari',
                'price': 28000, 'old_price': None,
                'stock': 300, 'unit': 'dona',
                'is_new': True, 'is_available': True,
                'brand': 'Osram',
                'short_description': 'Osram 10W E27 LED chiroq — 806 lm, 4000K kunduzgi nur.',
                'description': (
                    'Osram VALUE 10W E27 LED chiroq. '
                    'Quvvat: 10 W (60W lampa o\'rnini bosadi). '
                    'Yorug\'lik oqimi: 806 lm. '
                    'Rang harorati: 4000K (kunduzgi oq). CRI: 80. '
                    'Yoqish vaqti: darhol (0.5 sek). '
                    'Ishchi kuchlanish: 220-240 V. Chastota: 50 Hz. '
                    'Xizmat muddati: 15 000 soat. '
                    'Simob yo\'q — ekologik toza. IEC 62560 ga mos.'
                ),
            },
            {
                'name': 'Kabel kanali 25x16 mm (2 m)',
                'slug': 'kabel-kanali-25x16',
                'category': 'elektr-materiallari',
                'price': 18000, 'old_price': None,
                'stock': 250, 'unit': 'dona',
                'is_available': True,
                'brand': 'DKC',
                'short_description': 'Kabel yashirish uchun oq plastik kanal, 25x16 mm.',
                'description': (
                    'DKC 25x16 mm plastik kabel kanali. Uzunligi: 2 m. '
                    'Material: PVC, oq (RAL 9001). '
                    'Ochiq kabel o\'tkazish uchun: devor va ship bo\'ylab. '
                    'Ochiladigan qopqoq — kabelni keyin ham qo\'shish imkonini beradi. '
                    'Himoya darajasi: IP40. Harorat: -5°C dan +60°C. '
                    'Bolt va vintlar bilan devorga mahkamlanadi.'
                ),
            },
            {
                'name': 'Elektr o\'lchagich (schetchik) 1-fazali',
                'slug': 'elektr-olchagich-1-fazali',
                'category': 'elektr-materiallari',
                'price': 320000, 'old_price': None,
                'stock': 20, 'unit': 'dona',
                'is_available': True, 'is_new': True,
                'brand': 'Energomera',
                'short_description': 'Energomera 1-fazali elektr hisoblagich — LCD ekranli, DIN-reykalarga mos.',
                'description': (
                    'Energomera CE101 R5 bir fazali elektr hisoblagichi. '
                    'Kuchlanish: 220 V, chastota: 50 Hz. '
                    'Tok oralig\'i: 5-60 A. Aniqlik sinfi: 1. '
                    'Xotira: 30 kun grafik ma\'lumot. '
                    'LCD ekran. DIN reykaga o\'rnatish. '
                    'Pломba uchun vintli qopqoq. '
                    'GOST 31819 ga mos. Metrologiya sertifikati bilan.'
                ),
            },
            {
                'name': 'Manba bloki (UPS) 650VA',
                'slug': 'ups-650va',
                'category': 'elektr-materiallari',
                'price': 480000, 'old_price': 550000,
                'stock': 15, 'unit': 'dona',
                'is_available': True,
                'brand': 'APC',
                'short_description': 'APC 650VA UPS — to\'satdan tok uzilishidan kompyuter va qurilmalarni himoya qiladi.',
                'description': (
                    'APC Back-UPS 650VA/360W. '
                    'Quvvat: 650 VA / 360 W. '
                    'Akkumlyator: 12V 7Ah (almashtiriladigan). '
                    'Qo\'llab-quvvatlash vaqti: 5-10 daqiqa (to\'la yukda). '
                    'Rozetkalar: 8 ta (4 ta himoya + 4 ta zaryadlash). '
                    'USB monitoringi porti. Avtozaryadlash. '
                    'Kompyuter, internet uskunalari va kichik ofis texnikasi uchun.'
                ),
            },

            # ══════════════════════════════════════
            # 🪵 YOG'OCH MAHSULOTLAR (8 ta mahsulot)
            # ══════════════════════════════════════
            {
                'name': 'Taxta quritilgan 25x150x6000 mm',
                'slug': 'taxta-25x150x6000',
                'category': 'yogoch-mahsulotlar',
                'price': 95000, 'old_price': None,
                'stock': 200, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'WoodPro',
                'short_description': 'Quritilgan archa taxtasi, yog\'och pol va konstruksiyalar uchun.',
                'description': (
                    'Archa (qarag\'ay) quritilgan taxta. '
                    'O\'lchamlari: 25x150x6000 mm. '
                    'Namlik: 8-12% (kamerada quritilgan). '
                    'Sifat sinfi: AB (yirik nuqsonlarsiz). '
                    'Pol yotqizish, shiftni yopish, qolip ishlari uchun. '
                    'Tekis va sayqallangan yuzali — qo\'shimcha ishlov talab qilmaydi. '
                    'GOST 8486-86 standartiga mos.'
                ),
            },
            {
                'name': 'Fanera namliqqa chidamli 9mm (1525x1525)',
                'slug': 'fanera-9mm',
                'category': 'yogoch-mahsulotlar',
                'price': 185000, 'old_price': None,
                'stock': 50, 'unit': 'dona',
                'is_available': True,
                'brand': 'EuroPly',
                'short_description': 'FSF sinfli fanera, tashqi va namliq muhitida ishlatish uchun.',
                'description': (
                    'FSF sinfli qarag\'ay fanera. '
                    'O\'lchamlari: 1525x1525 mm. Qalinligi: 9 mm. '
                    'Qatlamlar soni: 7. Fenol yelim — suv va namga chidamli. '
                    'Yuzasi: F/W (bir tomoni sayqallangan). '
                    'Qolip, tom, devor qoplama va mebel uchun. '
                    'GOST 3916.1-2018 ga mos. E1 emissiya sinfi.'
                ),
            },
            {
                'name': 'OSB plita 12mm (1250x2500)',
                'slug': 'osb-plita-12mm',
                'category': 'yogoch-mahsulotlar',
                'price': 245000, 'old_price': 275000,
                'stock': 40, 'unit': 'dona',
                'is_featured': True, 'is_new': True, 'is_available': True,
                'brand': 'Kronospan',
                'short_description': 'Kronospan OSB-3 plita — quruq va nam sharoitda mustahkam konstruksiya uchun.',
                'description': (
                    'Kronospan OSB-3 (Oriented Strand Board). '
                    'O\'lchamlari: 1250x2500 mm. Qalinligi: 12 mm. '
                    'Sinf OSB-3 — nam sharoitda ishlatiladigan yukli konstruksiyalar. '
                    'Og\'irligi: 19.5 kg/m² (taxminan). '
                    'Tom, devor va pollarning yashirin qoplamasi uchun. '
                    'Chetlari grebënka (пазо-гребень) shaklida kesilishi mumkin. '
                    'EN 300 standartiga mos. E1 sinfi.'
                ),
            },
            {
                'name': 'DSP (CBPB) plita 12mm (1200x3000)',
                'slug': 'dsp-plita-12mm',
                'category': 'yogoch-mahsulotlar',
                'price': 210000, 'old_price': None,
                'stock': 35, 'unit': 'dona',
                'is_available': True,
                'brand': 'Tamak',
                'short_description': 'Sement-yog\'och DSP plita — yong\'inga va namga eng chidamli.',
                'description': (
                    'Tsement-yog\'och qirindilar plita (DSP). '
                    'O\'lchamlari: 1200x3000 mm. Qalinligi: 12 mm. '
                    'Og\'irligi: 72 kg (bir plita). '
                    'Yong\'inga chidamliligi: A2 sinfi. '
                    'Namlikka mutlaqo chidamli — hammom, tashqi devor, er osti uchun. '
                    'To\'siqli devorlar, pol va ship qoplama sifatida. '
                    'GOST 26816-2016 ga mos.'
                ),
            },
            {
                'name': 'MDF bo\'yoqli 16mm 2800x2070',
                'slug': 'mdf-boyoqli-16mm',
                'category': 'yogoch-mahsulotlar',
                'price': 380000, 'old_price': 420000,
                'stock': 25, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Egger',
                'short_description': 'Egger MDF laminatli plita — mebel va ichki pardoz uchun.',
                'description': (
                    'Egger MDF laminatli bo\'yoqli plita. '
                    'O\'lchamlari: 2800x2070 mm. Qalinligi: 16 mm. '
                    'Yuzasi: melamin plyonka (oq mat, W980 ST2). '
                    'Og\'irligi: ~47 kg (bir plita). '
                    'Mebel, shkaf, ulashma eshiklar va ichki pardoz uchun. '
                    'Namlik va ishqalanishga chidamli yuzasi. '
                    'E1 emissiya sinfi — xonada foydalanish uchun xavfsiz. '
                    'GOST 10632-2014 ga mos.'
                ),
            },
            {
                'name': 'Yog\'och himoya vosku (1 L)',
                'slug': 'yogoch-himoya-vosku-1l',
                'category': 'yogoch-mahsulotlar',
                'price': 145000, 'old_price': None,
                'stock': 60, 'unit': 'banka',
                'is_available': True, 'is_new': True,
                'brand': 'Osmo',
                'short_description': 'Osmo yog\'och uchun mum-moy — chuqur singib kirib himoya qiladi.',
                'description': (
                    'Osmo Polyx Oil vosku. '
                    'Tarkibi: tabiiy o\'simlik moylari va karnuba mumi. '
                    'Qo\'llanish: ichki yog\'och pollar, mebellar, yo\'laklar. '
                    'Suv va kirga chidamli yuzani hosil qiladi. '
                    'Yog\'och naqshini saqlaydi. '
                    'Qoplash qobiliyati: 15-25 m²/L. '
                    'Qurishvaqti: 10-12 soat. '
                    'Ekologik toza — ovqat sirtlariga ham mos. EMICODE EC1 sertifikati.'
                ),
            },
            {
                'name': 'Profil alyuminiy 30x30 mm (2 m)',
                'slug': 'profil-alyuminiy-30x30',
                'category': 'yogoch-mahsulotlar',
                'price': 85000, 'old_price': None,
                'stock': 80, 'unit': 'dona',
                'is_available': True,
                'brand': 'Alumilite',
                'short_description': 'Alyuminiy konstruktiv profil, mebel va pol chetlari uchun.',
                'description': (
                    'Anodlangan alyuminiy kvadrat profil. '
                    'O\'lchamlari: 30x30 mm. Uzunligi: 2 m. '
                    'Devor qalinligi: 2 mm. '
                    'Yengil, mustahkam va korroziyaga chidamli. '
                    'Pol chetlari, eshik plintusi, mebel ramkalari uchun. '
                    'Rangi: tabiiy kumush. Kesilishi oson.'
                ),
            },
            {
                'name': 'Yog\'och parket taxta 14mm (1 m²)',
                'slug': 'yogoch-parket-14mm',
                'category': 'yogoch-mahsulotlar',
                'price': 520000, 'old_price': 580000,
                'stock': 30, 'unit': 'm²',
                'is_featured': True, 'is_available': True,
                'brand': 'Tarkett',
                'short_description': 'Tarkett tabiiy eman parket taxtasi — hashamatli va bardoshli pol.',
                'description': (
                    'Tarkett Prestige tabiy eman parket. '
                    'O\'lchamlari: 120x1200 mm. Qalinligi: 14 mm. '
                    'Material: 4 mm eman yuzasi + qarag\'ay asosi. '
                    'UV lak bilan qoplangan — tozalash va xizmat muddatini uzaytiradi. '
                    'Yotqizish usuli: yelim yoki suzuvchi (floating). '
                    'Harorat o\'zgarishiga moslashuvchan. '
                    'CE sertifikati. Kafolat: 25 yil.'
                ),
            },

            # ══════════════════════════════════════════
            # 🎨 BO'YOQ VA QOPLAMA (10 ta mahsulot)
            # ══════════════════════════════════════════
            {
                'name': 'Devor bo\'yog\'i Dulux oq 3 kg',
                'slug': 'boyoq-dulux-oq-3kg',
                'category': 'boyoq-va-qoplama',
                'price': 120000, 'old_price': 140000,
                'stock': 100, 'unit': 'banka',
                'is_featured': True, 'is_available': True,
                'brand': 'Dulux',
                'short_description': 'Dulux suv asosidagi ichki devor bo\'yog\'i, mat yuzali, 3 kg.',
                'description': (
                    'Dulux Trade Matt suv asosidagi interyer bo\'yog\'i. '
                    'Rang: Oq (NCS S 0500-N). Og\'irligi: 3 kg. '
                    'Qoplash: bir qatlamda 8-10 m². '
                    'Qurish vaqti: 2 soat. Qayta bo\'yash: 4 soat. '
                    'Yuvishga chidamlilik: sinf B (VDL). '
                    'Maxsus formulasi — dog\'larni yashiradi. '
                    'VOC darajasi past — ichki xonalar uchun xavfsiz. '
                    'Tarkibida formaldegid yo\'q. ISO 11998 ga mos.'
                ),
            },
            {
                'name': 'Fasad bo\'yog\'i Caparol 15 kg',
                'slug': 'boyoq-caparol-fasad-15kg',
                'category': 'boyoq-va-qoplama',
                'price': 580000, 'old_price': 650000,
                'stock': 40, 'unit': 'banka',
                'is_featured': True, 'is_available': True,
                'brand': 'Caparol',
                'short_description': 'Caparol tashqi devor boyog\'i — ob-havoga va UV nurga chidamli.',
                'description': (
                    'Caparol Amphibolin fasad bo\'yog\'i. '
                    'Og\'irligi: 15 kg. Qoplash: 100-120 m² (2 qatlam). '
                    'Xususiyatlari: suv o\'tmaydigan, bug\'ни o\'tkazadigan (devor nafas oladi). '
                    'UV nurga chidamlilik — rang solmaydigan. '
                    'Yopishqoqligi past — changni ushlamaydi. '
                    'Harorat oralig\'i: -20°C dan +70°C gacha. '
                    'Qurishvaqti: 4 soat. DIN EN 1062-1 ga mos. '
                    'Tanlash uchun 400+ rang kodi mavjud.'
                ),
            },
            {
                'name': 'Shtukaturka Knauf Rotband 30 kg',
                'slug': 'shtukaturka-knauf-rotband-30kg',
                'category': 'boyoq-va-qoplama',
                'price': 145000, 'old_price': 160000,
                'stock': 80, 'unit': 'qop',
                'is_featured': True, 'is_available': True,
                'brand': 'Knauf',
                'short_description': 'Knauf Rotband gips shtukaturka — tekis devor va shift uchun professional tanlov.',
                'description': (
                    'Knauf Rotband — yengil ishlov berish uchun aralash gips shtukaturka. '
                    'Og\'irligi: 30 kg. Qatlam qalinligi: 5-50 mm. '
                    'Qoplash: 1 qop = 5-7 m² (10 mm qalinlikda). '
                    'Yelimlanish kuchi: 0.4 MPa. '
                    'Quruq vaqti: 1 soat (qotish). To\'liq qurishvaqti: 7 kun. '
                    'G\'isht, beton va ko\'pirtirilgan beton devorlari uchun. '
                    'Hammomdan tashqari barcha ichki xonalar uchun mos. '
                    'DIN EN 13279-1 ga mos.'
                ),
            },
            {
                'name': 'Shtukaturka sement-ohak Weber 25 kg',
                'slug': 'shtukaturka-weber-25kg',
                'category': 'boyoq-va-qoplama',
                'price': 85000, 'old_price': None,
                'stock': 120, 'unit': 'qop',
                'is_available': True,
                'brand': 'Weber',
                'short_description': 'Weber tashqi va ichki devorlar uchun sement-ohak shtukaturka.',
                'description': (
                    'Weber.vetonit TT40 sement-ohak shtukaturka. '
                    'Og\'irligi: 25 kg. Qatlam: 5-30 mm. '
                    'Qoplash: 1 qop = 1.5 m² (10 mm qalinlikda). '
                    'Namliq va sovuqqa chidamli. '
                    'Tashqi va ichki devorlar, devor asosi tayyorlash uchun. '
                    'Qo\'lda va mashina bilan purkashga mos. '
                    'EN 998-1 ga mos.'
                ),
            },
            {
                'name': 'Shipakle Vetonit LR+ 20 kg',
                'slug': 'shipakle-vetonit-lr-20kg',
                'category': 'boyoq-va-qoplama',
                'price': 195000, 'old_price': 220000,
                'stock': 60, 'unit': 'qop',
                'is_featured': True, 'is_available': True,
                'brand': 'Vetonit',
                'short_description': 'Vetonit LR+ mayda shipakle — bo\'yashdan oldin ideal tekis yuzani tayyorlaydi.',
                'description': (
                    'Weber Vetonit LR+ mayda yakuniy shipakle. '
                    'Og\'irligi: 20 kg. Qatlam qalinligi: 0.1-2 mm. '
                    'Qoplash: 1 qop = 20-25 m² (1 mm qalinlikda). '
                    'O\'ta tekis yuzani ta\'minlaydi — bo\'yoq, devor qog\'ozi uchun ideal tayyorlov. '
                    'Yupqa qatlam — katta sarflanma yo\'q. '
                    'Ichki qurumaydi. Gips asosi. '
                    'EN 13279 ga mos.'
                ),
            },
            {
                'name': 'Grunt Caparol Tiefengrund 10 L',
                'slug': 'grunt-caparol-tiefengrund-10l',
                'category': 'boyoq-va-qoplama',
                'price': 380000, 'old_price': None,
                'stock': 30, 'unit': 'kanka',
                'is_new': True, 'is_available': True,
                'brand': 'Caparol',
                'short_description': 'Caparol chuqur singuvchi grunt — bo\'yoq va shipakle yopishuvini oshiradi.',
                'description': (
                    'Caparol Tiefengrund universal chuqur singuvchi grunt. '
                    'Hajmi: 10 L. Qoplash: 100-150 m². '
                    'So\'ruvchi yuzalarga (gazosilikat, qum-ohak g\'isht) kiradi. '
                    'Bo\'yoq, shipakle va kleyning yopishuvini sezilarli oshiradi. '
                    'Suv asosidagi — yoqimsiz hidsiz. '
                    'Kurilik vaqti: 2-4 soat. DIN EN 17533 ga mos.'
                ),
            },
            {
                'name': 'Epoksid bo\'yog\'i Rust-Oleum 2 kg',
                'slug': 'epoksid-boyoq-2kg',
                'category': 'boyoq-va-qoplama',
                'price': 520000, 'old_price': None,
                'stock': 20, 'unit': 'to\'plam',
                'is_available': True, 'is_new': True,
                'brand': 'Rust-Oleum',
                'short_description': 'Rust-Oleum epoksid pol bo\'yog\'i — garaj va sanoat pollari uchun.',
                'description': (
                    'Rust-Oleum EpoxyShield ikki komponetli epoksid bo\'yog\'i. '
                    'Hajmi: 2 kg (A+B komponent). Qoplash: 15-20 m². '
                    'Beton pol, garaj, ombor va industrial pollarda qo\'llaniladi. '
                    'Kimyoviy va mexanik ta\'sirga o\'ta chidamli. '
                    'Suv va yog\'ga nisbatan impervious. '
                    'Qurishvaqti: 8 soat. To\'liq pishish: 7 kun. '
                    'ISO 12944 C3 antikorroziya standarti.'
                ),
            },
            {
                'name': 'Silikon germetik oq 310 ml',
                'slug': 'silikon-germetik-oq-310ml',
                'category': 'boyoq-va-qoplama',
                'price': 42000, 'old_price': None,
                'stock': 150, 'unit': 'dona',
                'is_available': True,
                'brand': 'Soudal',
                'short_description': 'Soudal santexnik silikon germetik — hammom va oshxona uchun.',
                'description': (
                    'Soudal Silirub S sanitariy silikon. '
                    'Hajmi: 310 ml. Rangi: oq. '
                    'Mog\'orbostirgich formula (fungicid). '
                    'Vannaxona, oshxona, hammom yoriqlarini zichlash uchun. '
                    'Suv va kimyoviy moddalarga chidamli. '
                    'Harorat: -40°C dan +150°C gacha. '
                    'Kurilik vaqti (yuzasi): 30 daqiqa. To\'la pishish: 24 soat. '
                    'ISO 11600 F-25 LM sertifikati.'
                ),
            },
            {
                'name': 'Yog\'och lak yarim mat 1 L',
                'slug': 'yogoch-lak-yarim-mat-1l',
                'category': 'boyoq-va-qoplama',
                'price': 98000, 'old_price': None,
                'stock': 50, 'unit': 'banka',
                'is_available': True,
                'brand': 'Tikkurila',
                'short_description': 'Tikkurila yog\'och laki — ichki yuzalarda uzoq davomli himoya.',
                'description': (
                    'Tikkurila Paneeli Assa akril lak. '
                    'Hajmi: 1 L. Yuzasi: yarim mat (30° bleski). '
                    'Qoplash: 1 L = 10-14 m². '
                    'Tez quriydigan — 2 soatdan keyin qayta lak surtiladi. '
                    'Yuvishga, shilinishga va kimyoviy moddalarga chidamli. '
                    'Parket, taxta pol, eshiklar va mebellar uchun. '
                    'Suv asosidagi — hidsiz va ekologik toza. '
                    'Tarkibida formaldegid yo\'q.'
                ),
            },
            {
                'name': 'Dekorativ shtukaturka Baumit 25 kg',
                'slug': 'dekorativ-shtukaturka-baumit-25kg',
                'category': 'boyoq-va-qoplama',
                'price': 210000, 'old_price': 240000,
                'stock': 35, 'unit': 'qop',
                'is_featured': True, 'is_available': True,
                'brand': 'Baumit',
                'short_description': 'Baumit Nanopor «Qobiq» dekorativ shtukaturka — fasad va ichki ishlarda.',
                'description': (
                    'Baumit Nanopor Top "Bichilgan qobiq" (Kratzputz). '
                    'Og\'irligi: 25 kg. Donalilik: 2 mm. '
                    'Fasad bezashi va ichki dekorativ devorboplar uchun. '
                    'Nanopor texnologiyasi — o\'z-o\'zini tozalovchi yuzasi. '
                    'UV va ob-havoga chidamlilik. '
                    'Biogen o\'sish (zamburug\', yosun) ga qarshi himoya. '
                    'EN 15824 ga mos. Kafolat: 10 yil.'
                ),
            },

            # ══════════════════════════════════
            # 🔧 ASBOBLAR (10 ta mahsulot)
            # ══════════════════════════════════
            {
                'name': 'Bolg\'a 500g (Stanley FatMax)',
                'slug': 'bolga-stanley-fatmax-500g',
                'category': 'asboblar',
                'price': 95000, 'old_price': 110000,
                'stock': 30, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Stanley',
                'short_description': 'Stanley FatMax professional bolg\'a — ergonomik tutqich va po\'lat bosh.',
                'description': (
                    'Stanley FatMax FMHT51378 bolg\'a. '
                    'Og\'irligi: 500 g. Umumiy uzunligi: 330 mm. '
                    'Boshi: to\'la po\'lat (drop-forged). '
                    'Sopi: fiberglass + biklroylangan kauchuk tutqich. '
                    'Vibro-so\'ndirish texnologiyasi — qo\'lni terlaydi. '
                    'Antibakterial tutqich qoplama. '
                    'Professional qurilish va ta\'mirlash uchun. '
                    'Kafolat: umrbod (Limited Lifetime Warranty).'
                ),
            },
            {
                'name': 'Burg\'u dastaki Bosch GSB 16 RE (750W)',
                'slug': 'burgu-bosch-gsb-16re',
                'category': 'asboblar',
                'price': 890000, 'old_price': 1050000,
                'stock': 12, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Bosch',
                'short_description': 'Bosch GSB 16 RE zarb burg\'u mashinasi — 750W, tezlik sozlanadi.',
                'description': (
                    'Bosch Professional GSB 16 RE zarb burg\'u. '
                    'Quvvati: 750 W. Zarb chastotasi: 44 000 min-1. '
                    'Maksimal tezlik: 3 000 min-1. '
                    'Burg\'u diametri: beton 16 mm, yog\'och 35 mm, metall 13 mm. '
                    'Zarb va burg\'u rejimi almashtiriladigan. '
                    'Elektron tezlik rostlash (tezlik kuchlanish bilan bog\'liq). '
                    'Ikki yoqli, makul uchun mos. '
                    'Komplektda: yordamchi tutqich, chuqurlik o\'lchagich. '
                    '2 yil kafolat.'
                ),
            },
            {
                'name': 'Bolgalovchi burg\'u (perforator) Makita HR2470',
                'slug': 'perforator-makita-hr2470',
                'category': 'asboblar',
                'price': 1250000, 'old_price': 1450000,
                'stock': 8, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Makita',
                'short_description': 'Makita SDS-plus perforator — 780W, 3 rejim, beton va toshda.',
                'description': (
                    'Makita HR2470 SDS-plus perforator. '
                    'Quvvat: 780 W. Zarb kuchi: 2.4 J. '
                    'Zarb chastotasi: 4 500 min-1. '
                    'Rejimlar: burg\'u + zarb, zarb, zubilo. '
                    'Burg\'u diametri: beton 24 mm, yelgan tosh 65 mm. '
                    'Antivibrasiya tizimi — ish sifatini oshiradi. '
                    'O\'q blokirovkasi zubilo bilan ishlashda qulay. '
                    'Komplektda: yon tutqich, chuqurlik o\'lchagich, molibden yog\'i. '
                    '3 yil kafolat.'
                ),
            },
            {
                'name': 'Burchak bolg\'asi (UShM) Bosch GWS 7-125',
                'slug': 'ushm-bosch-gws7-125',
                'category': 'asboblar',
                'price': 680000, 'old_price': 780000,
                'stock': 15, 'unit': 'dona',
                'is_available': True, 'is_new': True,
                'brand': 'Bosch',
                'short_description': 'Bosch GWS 7-125 «bolg\'a» — 720W, 125mm disk, metall va toshni kesadi.',
                'description': (
                    'Bosch Professional GWS 7-125 burchak bolg\'asi (UShM). '
                    'Quvvat: 720 W. Disk diametri: 125 mm. '
                    'Aylanish tezligi: 11 000 min-1. '
                    'Himoya kask o\'rnatilgan. '
                    'Metall kesish, tosh va beton uchun. '
                    'Yupqa korpus — qiyin joylarda ishlash imkonini beradi. '
                    'Komplektda: 125 mm kesish diski, flanets kaliti. '
                    '2 yil kafolat.'
                ),
            },
            {
                'name': 'Parket bolg\'asi (shkif) 3 kg',
                'slug': 'parket-bolga-3kg',
                'category': 'asboblar',
                'price': 75000, 'old_price': None,
                'stock': 25, 'unit': 'dona',
                'is_available': True,
                'brand': 'Irwin',
                'short_description': 'Yog\'och va parket ishlari uchun maxsus qo\'li bolg\'a.',
                'description': (
                    'Irwin bolg\'asi kauchuk boshi bilan. '
                    'Og\'irligi: 3 kg. '
                    'Yo\'l boshini yoriqsiz urib kiritish uchun (parket, taxta yotqizish). '
                    'Boshi: qattiq polyuretan — yuzani buzmaydigan. '
                    'Sopi: yog\'och, ergonomik shakl. '
                    'Hammarga va kauchuk-toshli ishlar uchun ham mos.'
                ),
            },
            {
                'name': 'Kafel kesish mashinasi DeWalt (600W)',
                'slug': 'kafel-kesish-dewalt',
                'category': 'asboblar',
                'price': 1650000, 'old_price': 1900000,
                'stock': 6, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'DeWalt',
                'short_description': 'DeWalt elektr kafel kesish mashinasi — 600W, 180 mm disk.',
                'description': (
                    'DeWalt D24000 elektr kafel kesish stoli. '
                    'Quvvat: 600 W. Disk diametri: 180 mm (diamond). '
                    'Gorizontal kesiladigan uzunlik: 610 mm. '
                    'Diagonal kesish: 427x427 mm. '
                    'Burchak: 0-45° sozlanadi. '
                    'Suv sovutish tizimi — chang yo\'q, aniq kesish. '
                    '2 yil kafolat. Professional sifat.'
                ),
            },
            {
                'name': 'Roulette o\'lchov lentasi 5m (Stanley)',
                'slug': 'roulette-stanley-5m',
                'category': 'asboblar',
                'price': 35000, 'old_price': None,
                'stock': 80, 'unit': 'dona',
                'is_available': True,
                'brand': 'Stanley',
                'short_description': 'Stanley 5 metrlik qurilish o\'lchov lentasi — avtomatik qaytaruvchi.',
                'description': (
                    'Stanley STHT36121 5m o\'lchov lentasi. '
                    'Uzunligi: 5 m. Kenglik: 19 mm. '
                    'Lenta materiali: po\'lat, sariq-qora bo\'yoqlangan. '
                    'Avtomatik qaytaruvchi mexanizm — qulflash tugmachali. '
                    'Kauchuk qoplama korpus — qulab ketganda xasara ko\'rmaydi. '
                    'Uchi: ikki taraflama ilgak (magnit emas). '
                    'Metrik va imperial o\'lchov shkalasi.'
                ),
            },
            {
                'name': 'Gaz quvur kaliti 300 mm',
                'slug': 'gaz-quvur-kaliti-300mm',
                'category': 'asboblar',
                'price': 65000, 'old_price': None,
                'stock': 40, 'unit': 'dona',
                'is_available': True,
                'brand': 'Gedore',
                'short_description': 'Gedore quvur kaliti — trubalar va biriktirgichlarni mahkamlash uchun.',
                'description': (
                    'Gedore 240 quvur-kalit (trubni qisqichi). '
                    'Ochish: 0-35 mm. Uzunligi: 300 mm. '
                    'Material: beyin qotishma po\'lat (drop-forged). '
                    'Og\'irligi: 850 g. '
                    'Quvur, armatira va bosim ventillarini burash uchun. '
                    'Ishqibozlar va professional ustalar uchun. '
                    'DIN 5234 standartiga mos.'
                ),
            },
            {
                'name': 'Lazer nivelirovka (Bosch GLL 3-80)',
                'slug': 'lazer-nivelirovka-bosch-gll380',
                'category': 'asboblar',
                'price': 2150000, 'old_price': 2450000,
                'stock': 5, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Bosch',
                'short_description': 'Bosch GLL 3-80 uch chiziqli lazer niveliri — 80m, avtomatik to\'g\'rilash.',
                'description': (
                    'Bosch Professional GLL 3-80 lazer niveliri. '
                    'Chiziqlar soni: 3 (1 gorizont + 2 vertikal). '
                    'Ish masofasi: 80 m. '
                    'Aniqlik: ±0.2 mm/m. '
                    'Avtomatik pendalum to\'g\'rilash: ±4°. '
                    'IP 54 himoya. Qurilish muhitiga chidamli. '
                    'To\'siqlarni kesib o\'tuvchi pulsli rejim (lazer dedektoriga). '
                    'Komplektda: qutisi, batareyalar, qurilish stentsi adapteri. '
                    '2 yil kafolat.'
                ),
            },
            {
                'name': 'Gajus (to\'plamli) 100 dona No.3',
                'slug': 'gajus-toplam-no3',
                'category': 'asboblar',
                'price': 28000, 'old_price': None,
                'stock': 200, 'unit': 'to\'plam',
                'is_available': True,
                'brand': 'Irwin',
                'short_description': '100 donali Irwin gajus to\'plami — yog\'och va metall ishlari uchun.',
                'description': (
                    'Irwin gajus to\'plami. '
                    'Soni: 100 dona. '
                    'Tur: standart metal gajus (screw hook No.3). '
                    'Material: qatnashgan po\'lat + nikel qoplama. '
                    'Yog\'och raf, balklar va konstruksiyalarni birlashtirish uchun. '
                    'Plastik qutida — tartibli saqlash imkoniyati.'
                ),
            },

            # ══════════════════════════════════════════
            # 🚪 DERAZALAR VA ESHIKLAR (8 ta mahsulot)
            # ══════════════════════════════════════════
            {
                'name': 'Plastik deraza 1000x1200 mm (5 kamerali)',
                'slug': 'plastik-deraza-1000x1200',
                'category': 'derazalar-va-eshiklar',
                'price': 1850000, 'old_price': 2100000,
                'stock': 15, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Rehau',
                'short_description': 'Rehau 5 kamerali PVC deraza, ikki qanot, ochiluvchi-buriluvchi.',
                'description': (
                    'Rehau Brilliant Design 5 kamerali PVC deraza. '
                    'O\'lchamlari: 1000x1200 mm. '
                    'Profil kengligi: 70 mm. '
                    'Steklopaket: ikki qavat (4-16-4 mm, argon). '
                    'Isitish koeffitsiyenti (Uf): 1.2 W/(m²K). '
                    'Ochilish turi: ikkala qanotni ham, yuqoriga qiyalatib. '
                    'Armatura: Roto NT (Germaniya). '
                    'Rang: oq. Komplektda: deraza to\'silgichi, o\'rnatish bo\'lagi kiritilmagan. '
                    '5 yil kafolat.'
                ),
            },
            {
                'name': 'Ichki eshik MDF bo\'yalgan (oq) 200x80',
                'slug': 'ichki-eshik-mdf-oq-200x80',
                'category': 'derazalar-va-eshiklar',
                'price': 1250000, 'old_price': 1400000,
                'stock': 20, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Door Master',
                'short_description': 'Zamonaviy MDF ichki eshik — oq bo\'yalgan, qulf va petlya bilan.',
                'description': (
                    'Door Master Premium MDF ichki eshik. '
                    'O\'lchamlari: 2000x800 mm. Qalinligi: 40 mm. '
                    'Material: MDF o\'zak + bo\'yalgan yuzasi (oq mat). '
                    'Yuzasi: melamin plyonka, chizilishga chidamli. '
                    'Komplektda: 3 ta petlya (Hettich), qulf mexanizmi, ruchka kiritilmagan. '
                    'Chap yoki o\'ng ochilish uchun buyurtma bering. '
                    'Kafolat: 2 yil.'
                ),
            },
            {
                'name': 'Tashqi metall eshik (2000x900)',
                'slug': 'tashqi-metall-eshik-2000x900',
                'category': 'derazalar-va-eshiklar',
                'price': 2850000, 'old_price': 3200000,
                'stock': 10, 'unit': 'dona',
                'is_featured': True, 'is_available': True,
                'brand': 'Staldoor',
                'short_description': 'Staldoor 3mm po\'lat tashqi eshik — ikki yoqlama qulf, issiqlik izolyatsiyali.',
                'description': (
                    'Staldoor Premium tashqi metall eshik. '
                    'O\'lchamlari: 2000x900 mm. '
                    'Po\'lat qalinligi: 3 mm. '
                    'To\'ldirish: mineral paxta (50 mm) — issiqlik va tovush izolyatsiyasi. '
                    'Qulf: 3 nuqtali kiritma qulf (Abloy). '
                    'Sertlash: 4 hinge (petlya). '
                    'Tashqi yuzasi: bo\'yalgan (antikorroziya grunt + polyuretan bo\'yoq). '
                    'Ichki yuzasi: yog\'och finishli. '
                    'Komplektda: 3 kalit, qopqoq. '
                    '3 yil kafolat.'
                ),
            },
            {
                'name': 'Eshik tutqichi to\'plami (ruchka) ниrkel',
                'slug': 'eshik-tutqichi-nikel',
                'category': 'derazalar-va-eshiklar',
                'price': 85000, 'old_price': 95000,
                'stock': 50, 'unit': 'juft',
                'is_available': True,
                'brand': 'Abloy',
                'short_description': 'Abloy nikel qoplamali eshik ruchkasi to\'plami — qulf bilan.',
                'description': (
                    'Abloy eshik ruchkasi to\'plami. '
                    'Rangi: mat nikel. '
                    'Qulf diametri: 6 mm. '
                    'O\'rnatish masofasi: 70 mm. '
                    'Komplektda: 2 ruchka, qulf (Mortise), vidalash to\'plami. '
                    'Material: rux qotishma + nikel qoplama. '
                    'Mexanik chidamlilik: 200 000 tsikl. '
                    '2 yil kafolat.'
                ),
            },
            {
                'name': 'Deraza tirkagichi (ROTO NT) to\'plami',
                'slug': 'deraza-tirkagichi-roto-nt',
                'category': 'derazalar-va-eshiklar',
                'price': 125000, 'old_price': None,
                'stock': 30, 'unit': 'to\'plam',
                'is_new': True, 'is_available': True,
                'brand': 'Roto',
                'short_description': 'Roto NT PVC deraza armaturasi — ochiluvchi-buriluvchi mexanizm.',
                'description': (
                    'Roto NT PVC deraza to\'liq armatura to\'plami. '
                    'Mos: standart PVC profil 60-70 mm. '
                    'Uchun: bir qanotli deraza, ochiluvchi-buriluvchi. '
                    'Komplektda: tutqich, qulflovchi mexanizm, petlya, vintlar. '
                    'Material: po\'lat + rux qoplama. '
                    'Mexanik resurs: 100 000 tsikl. '
                    'Almashtirilish/ta\'mirlash uchun ideal to\'plam. '
                    'Germaniya ishlab chiqarishi.'
                ),
            },
            {
                'name': 'Balkon eshigi plastik PVC (2100x700)',
                'slug': 'balkon-eshigi-pvc-2100x700',
                'category': 'derazalar-va-eshiklar',
                'price': 1450000, 'old_price': None,
                'stock': 12, 'unit': 'dona',
                'is_available': True,
                'brand': 'KBE',
                'short_description': 'KBE 5 kamerali PVC balkon eshigi, shisha paket bilan.',
                'description': (
                    'KBE 58 seriyali PVC balkon eshigi. '
                    'O\'lchamlari: 2100x700 mm. '
                    'Profil kengligi: 58 mm. '
                    'Steklopaket: 4-16-4 (Argon). '
                    'Isitish koeffitsiyenti (U): 1.4 W/(m²K). '
                    'Ochilish: ichkariga, qiyalatuvchi-buriluvchi. '
                    'Rang: oq. Komplektda: deraza to\'silgichi, bosim. '
                    'Kafolat: 5 yil.'
                ),
            },
            {
                'name': 'Mezanin (tambur) eshigi yog\'och 200x60',
                'slug': 'mezanin-eshik-yogoch-200x60',
                'category': 'derazalar-va-eshiklar',
                'price': 680000, 'old_price': None,
                'stock': 18, 'unit': 'dona',
                'is_available': True,
                'brand': 'WoodDoor',
                'short_description': 'Ombor va tambur uchun yog\'och massiv eshik, ekologik toza.',
                'description': (
                    'WoodDoor ombor/tambur eshigi. '
                    'O\'lchamlari: 2000x600 mm. Qalinligi: 35 mm. '
                    'Material: qarag\'ay massivi. '
                    'Yuzasi: zımpara va grunt bilan tozalangan (bo\'yash tayyor). '
                    'Komplektda: 3 petlya, qulf mexanizmi. '
                    'Ekologik toza — kimyoviy moddalar ishlatilmagan. '
                    'Kafolat: 1 yil.'
                ),
            },
            {
                'name': 'Deraza va eshik germetigi (akril) 310 ml',
                'slug': 'deraza-germetigi-akril-310ml',
                'category': 'derazalar-va-eshiklar',
                'price': 32000, 'old_price': None,
                'stock': 120, 'unit': 'dona',
                'is_available': True,
                'brand': 'Tytan',
                'short_description': 'Tytan akril germetik — deraza va eshik oraliqlarini zich yopish uchun.',
                'description': (
                    'Tytan Professional akril germetik. '
                    'Hajmi: 310 ml. Rangi: oq. '
                    'Deraza va eshik oraliqlarini, tirqishlarni yopish uchun. '
                    'Bo\'yalishi va shipakle qilinishi mumkin. '
                    'Qurishvaqti: 30 daqiqa. '
                    'Harorat: -15°C dan +70°C gacha. '
                    'Suvda erimaydi. ISO 11600 F ga mos.'
                ),
            },

            # ══════════════════════════════════
            # 🪟 QOPLAMALAR (10 ta mahsulot)
            # ══════════════════════════════════
            {
                'name': 'Kafel 30x60 oq mat (1 m²)',
                'slug': 'kafel-30x60-oq-mat',
                'category': 'qoplamalar',
                'price': 115000, 'old_price': None,
                'stock': 200, 'unit': 'm²',
                'is_featured': True, 'is_available': True,
                'brand': 'Kerama Marazzi',
                'short_description': 'Kerama Marazzi oq mat kafel — hammom va oshxona uchun zamonaviy ko\'rinish.',
                'description': (
                    'Kerama Marazzi Artefact Wall oq mat kafel. '
                    'O\'lchamlari: 300x600 mm. Qalinligi: 9 mm. '
                    'Yuzasi: mat, slip-proof darajasi: R9. '
                    'Sinf: I (ichki devor). Suv shimishi: <3%. '
                    'Sovuqqa chidamliligi: F25. '
                    'Hammom, oshxona va balkon devorlari uchun. '
                    'Kafel terish nisbati: 1 m² = 5.5 dona. '
                    'ISO 10545 ga mos.'
                ),
            },
            {
                'name': 'Granit kafel 60x60 bej (1 m²)',
                'slug': 'granit-kafel-60x60-bej',
                'category': 'qoplamalar',
                'price': 185000, 'old_price': 210000,
                'stock': 120, 'unit': 'm²',
                'is_featured': True, 'is_new': True, 'is_available': True,
                'brand': 'Atlas Concorde',
                'short_description': 'Atlas Concorde granit (gres) kafel — pol va devor uchun bardoshli.',
                'description': (
                    'Atlas Concorde Studio granitogres (gres porcelain). '
                    'O\'lchamlari: 600x600 mm. Qalinligi: 10 mm. '
                    'Rangi: Bej (Beige Natural). '
                    'Yuzasi: natural (polirt emas) — sirg\'anmaydigan. '
                    'Suv shimishi: <0.5% (impervious). '
                    'Qattiqlik: 7 Mohs. Sovuqqa chidamliligi: F100. '
                    'Yuqori yukli pol va devorlar uchun. '
                    'ISO 13006 (Class BIa) ga mos.'
                ),
            },
            {
                'name': 'Laminat 8mm Kaindl (1 quti 2.394 m²)',
                'slug': 'laminat-8mm-kaindl-1quti',
                'category': 'qoplamalar',
                'price': 310000, 'old_price': 350000,
                'stock': 60, 'unit': 'quti',
                'is_featured': True, 'is_available': True,
                'brand': 'Kaindl',
                'short_description': 'Kaindl Classic Touch AC5 laminat — eman naqshlari, namga chidamli.',
                'description': (
                    'Kaindl Classic Touch laminat. '
                    'O\'lchamlari: 1285x195 mm. Qalinligi: 8 mm. '
                    'Qutida soni: 10 dona = 2.394 m². '
                    'Naqsh: Eman Sherman (3D bosma). '
                    'Klassifikatsiya: AC5 (kuchli tijorat). '
                    'V-groove (zarb-burchak). '
                    'Namga chidamliligi: Hydro-Protect texnologiyasi. '
                    'Issiqlik ostida: isitish tizimi bilan mos. '
                    'EN 13329 ga mos. Kafolat: 25 yil.'
                ),
            },
            {
                'name': 'Parketning osti (podlozhka) ISOPLAAT 5mm',
                'slug': 'podlozhka-isoplaat-5mm',
                'category': 'qoplamalar',
                'price': 85000, 'old_price': None,
                'stock': 100, 'unit': 'm²',
                'is_available': True,
                'brand': 'Isoplaat',
                'short_description': 'Isoplaat yog\'och tolali podlozhka — tovush va issiqlik izolyatsiyasi.',
                'description': (
                    'Isoplaat Decor 5mm yog\'och tolali podlozhka. '
                    'Qalinligi: 5 mm. '
                    'Issiqlik qarshiligi: R=0.125 m²K/W. '
                    'Tovush izol.: 21 dB. '
                    'Laminat, parket va PVC pol ostiga yotqiziladi. '
                    'Namga nisbatan tabiiy chidamliligi. '
                    'Kesish oson — oddiy pichoq bilan. '
                    'Ekologik toza — formaldegid yo\'q. FSC sertifikati.'
                ),
            },
            {
                'name': 'Linoleum 3mm kommersial (1 m²)',
                'slug': 'linoleum-3mm-kommersial',
                'category': 'qoplamalar',
                'price': 78000, 'old_price': None,
                'stock': 300, 'unit': 'm²',
                'is_available': True,
                'brand': 'Tarkett',
                'short_description': 'Tarkett tijorat linoleumi — kuchli tijorat yukiga chidamli, oson tozalash.',
                'description': (
                    'Tarkett Spark kommersial linoleum. '
                    'Qalinligi: 3 mm. Sinf: 43 (Kuchli tijorat). '
                    'Yuzasi: poliuretan qoplama — tozalash oson. '
                    'Bakteriyalarga qarshi himoya (BactiGuard). '
                    'Ofis, maktab, shifoxona va hammom uchun. '
                    '1 m² rollarda yoki rulon sifatida buyurtma. '
                    'EN 649 ga mos. Kafolat: 10 yil.'
                ),
            },
            {
                'name': 'SPC vinil pol 4mm (1 m²)',
                'slug': 'spc-vinil-pol-4mm',
                'category': 'qoplamalar',
                'price': 145000, 'old_price': 165000,
                'stock': 80, 'unit': 'm²',
                'is_new': True, 'is_featured': True, 'is_available': True,
                'brand': 'Falquon',
                'short_description': 'SPC vinyl plank — suv o\'tmaydigan, sovuq osti isitish tizimiga mos.',
                'description': (
                    'Falquon SPC Stone Plastic Composite vinil pol. '
                    'O\'lchamlari: 1220x183 mm. Qalinligi: 4 mm. '
                    'Yuzasi: eman naqshi (emboss). '
                    'Klassifikatsiya: AC4. '
                    '100% suv o\'tmaydigan — hammom va oshxona uchun ham mos. '
                    'Sovuq osti isitish tizimi (underfloor heating) bilan mos. '
                    'O\'rnatish: qisman yopishqoqsiz "klik" tizimi. '
                    'EN 16511 ga mos.'
                ),
            },
            {
                'name': 'Kafel elim Ceresit CM 11 (25 kg)',
                'slug': 'kafel-elim-ceresit-cm11-25kg',
                'category': 'qoplamalar',
                'price': 125000, 'old_price': 140000,
                'stock': 100, 'unit': 'qop',
                'is_featured': True, 'is_available': True,
                'brand': 'Ceresit',
                'short_description': 'Ceresit CM 11 kafel yopishtiruvchi elim — tez qotadi, universal qo\'llanish.',
                'description': (
                    'Ceresit CM 11 universal kafel eliyi. '
                    'Og\'irligi: 25 kg. Qoplash: 1 qop = 5-6 m² (3 mm qalinlikda). '
                    'Qotish vaqti: 20 daqiqa (ochiq vaqt). '
                    'Mexanik yukga chidamlilik: 12 soatdan keyin. '
                    'Kafel, granit, mozaika, devor toshi uchun. '
                    'Ichki va tashqi ishlar uchun mos. '
                    'EN 12004 C1TE sertifikati.'
                ),
            },
            {
                'name': 'Kafel fuga (grout) Keracolor 5 kg',
                'slug': 'kafel-fuga-keracolor-5kg',
                'category': 'qoplamalar',
                'price': 85000, 'old_price': None,
                'stock': 80, 'unit': 'qop',
                'is_available': True,
                'brand': 'Mapei',
                'short_description': 'Mapei Keracolor kafel oraliq to\'ldirish fugasi — 20 rang.',
                'description': (
                    'Mapei Keracolor FF Flex kafel fuгasi. '
                    'Og\'irligi: 5 kg. '
                    'Tirkash kengligi: 1-6 mm. '
                    'Tarkibida polymer — elastik va suv o\'tkazmaydigan. '
                    'Ichki va tashqi, yer va devor uchun. '
                    'Mog\'orbostirgich (fungicid) formula — hammom uchun ideal. '
                    '20 ta rang tanlovi. EN 13888 CG2WA ga mos.'
                ),
            },
            {
                'name': 'Devor qog\'ozi (oboi) vinil 10x0.53 m',
                'slug': 'oboi-vinil-10x053m',
                'category': 'qoplamalar',
                'price': 95000, 'old_price': None,
                'stock': 150, 'unit': 'rulon',
                'is_available': True,
                'brand': 'Grandeco',
                'short_description': 'Grandeco vinil devor qog\'ozi — yuvishga chidamli, ko\'p naqsh variantlari.',
                'description': (
                    'Grandeco devor qog\'ozi. '
                    'O\'lchamlari: 10 m uzunlik x 0.53 m kenglik = 5.3 m². '
                    'Material: vinil + qog\'oz asosi. '
                    'Naqsh raport: 16 cm. '
                    'Yuvishga chidamliligi: sinf III (yuvish uchun). '
                    '1 rulon = 5.3 m² (14 m³ xona uchun 3-4 rulon). '
                    'Yopishqoq: metilselluloza asosi (alohida sotiladi). '
                    'EN 233 ga mos.'
                ),
            },
            {
                'name': 'Dekor panel (3D gips effekt) 60x60 sm',
                'slug': 'dekor-panel-3d-gips-60x60',
                'category': 'qoplamalar',
                'price': 65000, 'old_price': None,
                'stock': 200, 'unit': 'dona',
                'is_new': True, 'is_featured': True, 'is_available': True,
                'brand': 'DesignWall',
                'short_description': '3D effektli yengil dekorativ panel — devor va shipga yopishtiriladi.',
                'description': (
                    'DesignWall 3D dekorativ devor paneli. '
                    'O\'lchamlari: 600x600 mm. Qalinligi: 10 mm. '
                    'Material: poliuretan köpük (yengil va mustahkam). '
                    'Naqsh: romb va to\'lqin geometrik tus. '
                    'Og\'irligi: 340 g/dona. '
                    'Yopishqoq yordamida devor va shipga o\'rnatiladi. '
                    'Kesiladi va bo\'yaladi. '
                    'Ekologik toza — formaldegid va asbestdan xoli. '
                    'Milliy tasdiqlama sertifikati mavjud.'
                ),
            },
        ]

        created_count = 0
        skipped_count = 0

        for prod_data in products_data:
            cat_slug = prod_data.pop('category')
            category = categories.get(cat_slug)
            if not category:
                self.stdout.write(f"  ⚠️  Kategoriya topilmadi: {cat_slug}")
                continue

            prod_data['category'] = category

            product, created = Product.objects.get_or_create(
                slug=prod_data['slug'],
                defaults=prod_data
            )
            if created:
                created_count += 1
                self.stdout.write(f"  ✅ {product.name}")
            else:
                skipped_count += 1
                self.stdout.write(f"  ➡️  Mavjud (o\'tkazildi): {product.name}")

        # Rasmlarni avtomatik biriktirish
        self.stdout.write("\n🖼️  Rasmlar biriktirilmoqda...")
        from django.core.management import call_command
        call_command('assign_product_images')

        self.stdout.write(self.style.SUCCESS(
            f"\n{'='*50}\n"
            f"✅ Muvaffaqiyatli yaratildi: {created_count} ta mahsulot\n"
            f"➡️  Allaqachon mavjud: {skipped_count} ta\n"
            f"📂 Kategoriyalar: {Category.objects.count()} ta\n"
            f"🛒 Jami mahsulotlar: {Product.objects.count()} ta\n"
            f"{'='*50}"
        ))

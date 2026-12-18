"""Ish e’lonlari: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'job-board',
 'title': 'Ish e’lonlari',
 'category': 'Toshkentdagi vakansiyalar',
 'color': '#2457ff',
 'hero': 'Ish qidirayapsizmi? Shu yerga yozing',
 'description': 'Savdo, IT, marketing va xizmat ko‘rsatish bo‘yicha tekshirilgan vakansiyalar. Ariza bepul, ish beruvchiga to‘g‘ridan-to‘g‘ri '
                'boradi.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Dushanba–juma, 09:00–18:00',
 'fonts': 'family=Onest:wght@400;500;700;800',
 'payments': False,
 'has_script': False,
 'labels': {'catalog': 'Vakansiyalar',
            'cta': 'Ariza topshirish',
            'item': 'Ariza',
            'contact': 'Ariza topshirish',
            'contact_text': 'Qaysi vakansiyaga topshirayotganingizni va tajribangizni yozing. Ariza ish beruvchiga yuboriladi, javob 3 ish kunida.',
            'catalog_text': 'E’lonlar ish beruvchilar bilan tekshirilgan. Maosh “qo‘lga” ko‘rsatilgan.',
            'details': 'Vakansiya va tajriba',
            'submit': 'Arizani yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Ish beruvchimisiz?',
            'visit_text': 'Vakansiyangizni joylashtirish uchun qo‘ng‘iroq qiling. E’lon 30 kun turadi.',
            'search': 'Lavozim, soha yoki tuman...',
            'note': ''},
 'items': [('Savdo menejeri', 'Mijozlar bazasi bilan ishlash, tajriba 1 yildan.', '6 000 000 so‘mdan', 'Savdo', 'To‘liq kun, Chilonzor'),
           ('Kassir', 'Supermarket, smenali jadval, o‘qitamiz.', '4 200 000 so‘m', 'Savdo', 'Smenali, Yunusobod'),
           ('Grafik dizayner', 'Figma va Illustrator, portfolio shart.', '8 000 000 so‘m', 'Marketing', 'Gibrid, Mirobod'),
           ('SMM mutaxassisi', 'Instagram va Telegram kanallarini yuritish.', '5 000 000 so‘m', 'Marketing', 'Masofaviy'),
           ('Call-markaz operatori', 'Kiruvchi qo‘ng‘iroqlar, o‘zbek va rus tili.', '4 500 000 so‘m', 'Mijozlarga xizmat', 'Smenali, Sergeli'),
           ('Frontend dasturchi', 'React, 2 yildan tajriba.', '12 000 000 so‘mdan', 'IT', 'Gibrid, Shayxontohur'),
           ('Omborchi', 'Qabul va jo‘natish, 1C bilan ishlash.', '5 500 000 so‘m', 'Logistika', 'To‘liq kun, Yangihayot')],
 'faq': [('Ariza topshirish pullikmi?', 'Yo‘q, nomzodlar uchun mutlaqo bepul.'),
         ('Javob qachon keladi?', 'Ish beruvchi odatda 3 ish kunida qo‘ng‘iroq qiladi. Javob bo‘lmasa, boshqa vakansiyalarga ham topshiring.'),
         ('Rezyumem yo‘q bo‘lsa-chi?', 'Formada tajribangizni qisqa yozing: qayerda, qancha va nima qilgansiz. Shu yetarli.')]}

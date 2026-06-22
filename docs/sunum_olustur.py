"""Stajyer .NET Rehberi — PowerPoint sunumu oluşturur."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUTPUT = "StajyerDotNetRehberi_Sunum.pptx"

# .NET / kurumsal ton
PRIMARY = RGBColor(0x51, 0x2B, 0xD4)      # mor
SECONDARY = RGBColor(0x1B, 0x1F, 0x3B)    # koyu lacivert
ACCENT = RGBColor(0x00, 0x9E, 0xD8)       # mavi
TEXT = RGBColor(0x2D, 0x37, 0x48)
LIGHT_BG = RGBColor(0xF7, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_title_bar(slide, title_text, subtitle_text=None):
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(1.15)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = PRIMARY
    bar.line.fill.background()
    tf = bar.text_frame
    tf.text = title_text
    p = tf.paragraphs[0]
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.LEFT
    tf.margin_left = Inches(0.5)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    if subtitle_text:
        sub = slide.shapes.add_textbox(Inches(0.5), Inches(1.25), Inches(9), Inches(0.4))
        sp = sub.text_frame.paragraphs[0]
        sp.text = subtitle_text
        sp.font.size = Pt(14)
        sp.font.color.rgb = ACCENT
        sp.font.italic = True


def add_bullets(slide, items, top=1.6, left=0.6, width=8.8, height=5.2, font_size=18):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if isinstance(item, tuple):
            p.text = item[0]
            p.level = item[1]
        else:
            p.text = item
            p.level = 0
        p.font.size = Pt(font_size - p.level * 2)
        p.font.color.rgb = TEXT
        p.space_after = Pt(8)


def add_code_block(slide, code, top=3.8, height=2.8):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(top), Inches(9), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = SECONDARY
    shape.line.color.rgb = ACCENT
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = code
    p.font.name = "Consolas"
    p.font.size = Pt(11)
    p.font.color.rgb = WHITE


def slide_title(prs, title, subtitle, footer=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, LIGHT_BG)
    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(0.12)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = ACCENT
    accent.line.fill.background()
    tbox = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(8.4), Inches(1.5))
    tp = tbox.text_frame.paragraphs[0]
    tp.text = title
    tp.font.size = Pt(40)
    tp.font.bold = True
    tp.font.color.rgb = PRIMARY
    tp.alignment = PP_ALIGN.CENTER
    sbox = slide.shapes.add_textbox(Inches(0.8), Inches(3.6), Inches(8.4), Inches(1.2))
    sp = sbox.text_frame.paragraphs[0]
    sp.text = subtitle
    sp.font.size = Pt(22)
    sp.font.color.rgb = TEXT
    sp.alignment = PP_ALIGN.CENTER
    if footer:
        fbox = slide.shapes.add_textbox(Inches(0.8), Inches(5.2), Inches(8.4), Inches(0.6))
        fp = fbox.text_frame.paragraphs[0]
        fp.text = footer
        fp.font.size = Pt(14)
        fp.font.color.rgb = ACCENT
        fp.alignment = PP_ALIGN.CENTER


def slide_content(prs, title, subtitle, bullets, code=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, LIGHT_BG)
    add_title_bar(slide, title, subtitle)
    add_bullets(slide, bullets)
    if code:
        add_code_block(slide, code)


def slide_two_column(prs, title, left_title, left_items, right_title, right_items):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, LIGHT_BG)
    add_title_bar(slide, title)
    lt = slide.shapes.add_textbox(Inches(0.5), Inches(1.35), Inches(4.3), Inches(0.4))
    lp = lt.text_frame.paragraphs[0]
    lp.text = left_title
    lp.font.bold = True
    lp.font.size = Pt(16)
    lp.font.color.rgb = PRIMARY
    add_bullets(slide, left_items, top=1.75, left=0.5, width=4.3, height=5)
    rt = slide.shapes.add_textbox(Inches(5.2), Inches(1.35), Inches(4.3), Inches(0.4))
    rp = rt.text_frame.paragraphs[0]
    rp.text = right_title
    rp.font.bold = True
    rp.font.size = Pt(16)
    rp.font.color.rgb = PRIMARY
    add_bullets(slide, right_items, top=1.75, left=5.2, width=4.3, height=5)


def slide_section(prs, part_label, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, PRIMARY)
    label = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(8.4), Inches(0.5))
    lp = label.text_frame.paragraphs[0]
    lp.text = part_label
    lp.font.size = Pt(16)
    lp.font.color.rgb = ACCENT
    lp.alignment = PP_ALIGN.CENTER
    tbox = slide.shapes.add_textbox(Inches(0.8), Inches(2.6), Inches(8.4), Inches(1.2))
    tp = tbox.text_frame.paragraphs[0]
    tp.text = title
    tp.font.size = Pt(36)
    tp.font.bold = True
    tp.font.color.rgb = WHITE
    tp.alignment = PP_ALIGN.CENTER
    sbox = slide.shapes.add_textbox(Inches(0.8), Inches(3.9), Inches(8.4), Inches(1.0))
    sp = sbox.text_frame.paragraphs[0]
    sp.text = subtitle
    sp.font.size = Pt(18)
    sp.font.color.rgb = WHITE
    sp.alignment = PP_ALIGN.CENTER


def build():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # 1 — Kapak
    slide_title(
        prs,
        "Stajyer .NET Rehberi",
        "C# ve .NET 8 ile Sıfırdan Web API'ye",
        "2 Günlük Staj Eğitimi | Zemin + Git + C# + OOP + Web API",
    )

    # ===== BÖLÜM 1: ZEMİN HAZIRLIĞI =====
    slide_section(
        prs,
        "BÖLÜM 1",
        "Yazılıma Giriş",
        "Kavramlar, mimari, protokoller ve teknoloji seçimi",
    )

    slide_content(
        prs,
        "Yazılım Nedir?",
        "Bilgisayara ne yapacağını söyleyen talimatlar bütünü",
        [
            "Yazılım = Programlar + veriler + bunları çalıştıran mantık",
            "Örnekler: web siteleri, mobil uygulamalar, bankacılık sistemleri, oyunlar",
            "Donanım (hardware): fiziksel parçalar | Yazılım: görünmez ama işi yapan kısım",
            "Yazılım bir problemi çözmek veya bir işi otomatikleştirmek için üretilir",
            "Bu eğitimde yazılım üretmeyi öğreneceğiz — önce kavramları netleştirelim",
        ],
    )

    slide_content(
        prs,
        "Programlama Nedir?",
        "İş kurallarını bilgisayarın anlayacağı dile yazmak",
        [
            "Programlama = Seçilen dilde (C#, Java, JS vb.) çalışan kod yazmak",
            "Kaynak kod → derleyici/yorumlayıcı → makine çalıştırır",
            "Programcı: iş ihtiyacını, katı kuralları olan dile dönüştürür",
            "Hata mesajları (compile error) = bilgisayar \"bunu anlamadım\" diyor",
            "Öğrenme süreci: kavram → kod → çalıştır → hata → düzelt → tekrar",
        ],
    )

    slide_two_column(
        prs,
        "İnsan Dili vs Bilgisayar Dili",
        "İnsan dili (Türkçe, İngilizce)",
        [
            "Belirsizlik ve bağlam vardır",
            "\"Kapıyı aç\" — hangi kapı? ne zaman?",
            "Aynı cümle farklı anlamlara gelebilir",
            "Duygu, ironi, ima kullanılır",
            "Konuşarak anlaşılır, yazım kuralları esnektir",
        ],
        "Bilgisayar dili (C#, Java, JS)",
        [
            "Her satırın tek ve net anlamı vardır",
            "Noktalı virgül, parantez, tip — hepsi zorunlu",
            "Derleyici tolerans göstermez; küçük hata bile durdurur",
            "Mantık ve sıraya dayanır, duygu yoktur",
            "Amaç: makinenin hatasız ve hızlı çalışması",
        ],
    )

    # --- Mimari ve iletişim ---
    slide_content(
        prs,
        "Temel Mimari — Kim Ne Yapar?",
        "Çoğu web uygulaması üç ana parçadan oluşur",
        [
            "Frontend (istemci): Tarayıcı veya mobil uygulama — kullanıcı arayüzü",
            "Backend (sunucu): İş kuralları, yetkilendirme, veri doğrulama, API",
            "Veritabanı (DB): Kalıcı veri — kullanıcılar, siparişler, ürünler",
            "Frontend doğrudan DB'ye bağlanmaz; arada backend vardır",
            "Bu eğitimin sonunda backend tarafını (04.MiniWebApi) yazacağız",
        ],
    )

    slide_content(
        prs,
        "Sistemler Nasıl Haberleşir?",
        "Farklı makineler ve servisler ortak kurallar (protokoller) ile konuşur",
        [
            "İletişim katmanları: uygulama → protokol → ağ → fiziksel hat",
            "TCP: İki nokta arasında güvenilir, sıralı bayt akışı (bağlantı açılır)",
            "HTTP: TCP üzerinde çalışan, web/API dünyasının dili (istek → yanıt)",
            "AMQP: Mesaj kuyruğu protokolü — servisler birbirini beklemeden konuşur",
            "Özet: TCP taşır, HTTP web API'leri konuşturur, AMQP arka plan işlerini bağlar",
        ],
    )

    slide_two_column(
        prs,
        "TCP ve HTTP — Temel Fark",
        "TCP (Transmission Control Protocol)",
        [
            "Taşıma katmanı — \"paketleri sırayla ve kayıpsız ilet\"",
            "Bağlantı odaklı: önce el sıkışma, sonra veri akışı",
            "IP adresi + port ile hedef makineye ulaşılır",
            "HTTP, gRPC, veritabanı bağlantıları TCP kullanır",
            "Biz detaya girmeyiz; \"altında güvenilir hat var\" bilin yeter",
        ],
        "HTTP (Hypertext Transfer Protocol)",
        [
            "Uygulama katmanı — istemci sunucuya istek gönderir, yanıt alır",
            "Metotlar: GET (oku), POST (ekle), PUT (güncelle), DELETE (sil)",
            "REST API'ler çoğunlukla JSON gövdesi + HTTP status code döner",
            "Örnek: GET /api/products → 200 OK + ürün listesi",
            "Swagger'da göreceğiniz her endpoint aslında bir HTTP isteğidir",
        ],
    )

    slide_content(
        prs,
        "AMQP — Kuyruk ile Asenkron İletişim",
        "Servisler arası \"hemen cevap beklemeden\" haberleşme",
        [
            "AMQP: Advanced Message Queuing Protocol (RabbitMQ vb. bunu kullanır)",
            "Üretici (producer) mesajı kuyruğa yazar → Tüketici (consumer) sırayla alır",
            "HTTP: senkron — istek atılır, yanıt beklenir | AMQP: gevşek bağlı, async",
            "Kullanım: e-posta gönder, fatura kes, rapor üret — ana akışı bekletme",
            "Mikroservisler büyüdükçe HTTP + AMQP birlikte kullanılır",
        ],
        code="[Sipariş API] --HTTP--> kullanıcıya 201 Created\n[Sipariş API] --AMQP--> [E-posta Servisi]\n                         (kuyruk, arka planda işle)",
    )

    slide_content(
        prs,
        "Örnek İstek Yolculuğu",
        "Kullanıcı ürün listesini istediğinde arka planda ne olur?",
        [
            "1) Frontend: GET https://api.sirket.com/api/products (HTTP over TCP)",
            "2) Backend: isteği karşılar, iş kuralını çalıştırır (C# / .NET)",
            "3) Backend → DB: SQL sorgusu (yine TCP üzerinden, farklı port)",
            "4) DB sonucu backend'e döner → JSON'a çevrilir",
            "5) HTTP 200 + JSON gövdesi frontend'e gider → ekranda liste görünür",
            "04.MiniWebApi'de DB yok (in-memory); gerçek projede 3. adım eklenir",
        ],
    )

    # --- Dillerin çalışma modelleri ---
    slide_content(
        prs,
        "Dillerin Çalışma Modelleri",
        "Aynı işi farklı runtime mimarileriyle yaparlar — seçim buna da bağlı",
        [
            "Senkron: Bir iş bitmeden sıradakine geçilmez (bloklar)",
            "Asenkron: Uzun iş beklerken başka işlere devam (non-blocking)",
            "Thread: İşletim sisteminin verdiği paralel çalışma birimi",
            "Event loop: Tek thread'de olay kuyruğu — I/O bitince callback çalışır",
            "Doğru model = projenin yük profiline (CPU mu, I/O mu?) göre seçilir",
        ],
    )

    slide_two_column(
        prs,
        "Java — Thread Tabanlı, Sıralı Çalışma",
        "Çalışma modeli",
        [
            "Kod JVM üzerinde bytecode olarak çalışır",
            "Her istek tipik olarak ayrı thread'de işlenir (thread pool)",
            "Satırlar thread içinde sırayla yürür — senkron mantık doğaldır",
            "Uzun DB/API beklemesi thread'i meşgul eder (blocking I/O)",
            "Çok thread = daha fazla eşzamanlı istek; bellek maliyeti artar",
        ],
        "Ne zaman tercih?",
        [
            "Kurumsal, uzun ömürlü backend sistemleri",
            "Karmaşık iş kuralları, transaction yönetimi",
            "Spring Boot ekosistemi ve geniş JVM kütüphane havuzu",
            "Takım Java biliyorsa veya mevcut sistem JVM'deyse",
        ],
    )

    slide_two_column(
        prs,
        "Node.js — Tek Thread, Event Loop",
        "Çalışma modeli",
        [
            "Ana thread tek; Event Loop olay kuyruğunu döner",
            "I/O (dosya, ağ, DB) başlatılır → callback/promise ile devam",
            "Non-blocking: bekleme sırasında başka istekler işlenir",
            "CPU ağır işler event loop'u tıkayabilir (tek thread riski)",
            "async/await ile asenkron kod okunabilir hale gelir",
        ],
        "Ne zaman tercih?",
        [
            "I/O yoğun API: chat, bildirim, streaming, çok bağlantı",
            "Front-end ile aynı dil (JavaScript/TypeScript)",
            "Hızlı MVP, real-time uygulamalar",
            "npm ekosistemi ile hızlı entegrasyon",
        ],
    )

    slide_two_column(
        prs,
        "C# / .NET ve PHP — Kısa Model",
        "C# / .NET",
        [
            "Derlenmiş kod + GC; thread pool ile çoklu istek",
            "async/await: senkron gibi yazılır, I/O'da thread serbest kalır",
            "ASP.NET Core: yüksek performanslı HTTP API",
            "Java'ya benzer kurumsal yapı + modern async desteği",
            "Bu eğitimde öğreneceğimiz model",
        ],
        "PHP",
        [
            "Geleneksel: her HTTP isteği = yeni süreç veya thread",
            "Kod istek boyunca sırayla çalışır, istek bitince süreç kapanır",
            "Web sayfası / CMS / Laravel için pratik",
            "Modern PHP (8+): tip güvenliği, daha iyi performans",
            "Paylaşımlı hosting ve hızlı web projelerinde yaygın",
        ],
    )

    slide_two_column(
        prs,
        "C ve C# — İsim Benzer, Dünya Farklı",
        "C",
        [
            "Düşük seviye; bellek ve pointer programcıda",
            "Doğrudan makineye yakın; OS, driver, embedded",
            "Manuel thread yönetimi; hata maliyeti yüksek",
            "Performans kritik çekirdek bileşenler",
        ],
        "C#",
        [
            "Yüksek seviye OOP + .NET runtime",
            "GC, thread pool, async/await — üretkenlik odaklı",
            "Web API, masaüstü, bulut servisleri",
            "Kurumsal projelerde okunabilirlik ve araç desteği güçlü",
        ],
    )

    slide_content(
        prs,
        "Projeye Başlarken — .NET Seçme Nedenleri",
        "Bu eğitimde .NET yolunu seçiyoruz",
        [
            "C# modern, okunabilir; async/await ile I/O yoğun API'lere uygun",
            "ASP.NET Core yüksek performanslı HTTP API ve mikroservis sunar",
            "Visual Studio / Rider ile güçlü debug ve IntelliSense desteği",
            "Microsoft ekosistemi: Azure, Active Directory, SQL Server entegrasyonu",
            "Thread pool + async: Java ve Node.js arasında dengeli kurumsal model",
            "Türkiye'de kurumsal sektörde yaygın — staj ve kariyer için değerli",
        ],
    )

    slide_content(
        prs,
        "Projeye Başlarken — Java Seçme Nedenleri",
        "Alternatif senaryo: ne zaman Java mantıklı?",
        [
            "Thread-per-request modeli kurumsal ekiplere tanıdık gelir",
            "JVM + Spring Boot: olgun transaction ve enterprise pattern desteği",
            "Bankacılık, telekom ve büyük ölçekli kurumsal yazılımlarda güçlü",
            "Senkron iş akışı ağırlıklı, karmaşık domain mantığı",
            "Takım zaten Java biliyorsa veya mevcut sistem JVM'deyse",
        ],
    )

    slide_content(
        prs,
        "Projeye Başlarken — Node.js Seçme Nedenleri",
        "Alternatif senaryo: ne zaman Node.js mantıklı?",
        [
            "Event loop + non-blocking I/O: çok bağlantılı, I/O yoğun senaryolar",
            "Front-end (React/Vue) ve back-end aynı dilde: JavaScript/TypeScript",
            "Gerçek zamanlı: chat, canlı bildirim, WebSocket",
            "Hızlı MVP — küçük ekipler için düşük bağlam maliyeti",
            "CPU ağır işlerde dikkat: worker thread veya başka servis gerekebilir",
        ],
    )

    slide_content(
        prs,
        "Neden Bu Eğitimde .NET?",
        "Zemin hazır — şimdi seçimimizi uygulamaya geçiriyoruz",
        [
            "HTTP ile konuşan backend yazmayı Swagger üzerinde göreceğiz",
            "Stajyerler için: güçlü tip sistemi + net hata mesajları",
            "Console → OOP → Web API adımları .NET'te tutarlı ilerler",
            "Gerçek iş dünyasına yakın: DI, katmanlı proje yapısı",
            "Bu repo: StajyerDotNetRehberi — 4 projelik uygulamalı yol haritası",
        ],
    )

    # ===== BÖLÜM 2: .NET EĞİTİMİ =====
    slide_section(
        prs,
        "BÖLÜM 2",
        ".NET ile Uygulamalı Öğrenme",
        "Git, C#, OOP ve Mini Web API",
    )

    # Hedef kitle
    slide_content(
        prs,
        "Bu eğitim kimin için?",
        "StajyerDotNetRehberi solution'ı ile uygulamalı öğrenme",
        [
            "Yazılıma yeni başlayan veya C#/.NET ile ilk kez tanışan stajyerler",
            "Hedef: Temel programlama mantığı → Nesne yönelimli tasarım → Basit REST API",
            "4 console/web projesi, sırayla ve artan zorlukta",
            "Veritabanı, EF Core, Docker ve Authentication bilinçli olarak kapsam dışı",
            "Odak: Okunabilir kod, doğru kavramlar, gerçek proje yapısı",
        ],
    )

    # 3 — Gereksinimler
    slide_content(
        prs,
        "Gereksinimler",
        "Eğitime başlamadan önce kurulum",
        [
            ".NET 8 SDK — dotnet.microsoft.com/download/dotnet/8.0",
            "Visual Studio 2022 (ASP.NET and web development workload)",
            "Git — versiyon kontrolü için",
            "GitHub / Azure DevOps hesabı (push/pull pratiği için)",
            "Repo klonlama:",
            ("git clone <repo-url>", 1),
            ("cd StajyerDotNetRehberi", 1),
            ("dotnet restore", 1),
        ],
    )

    # 4 — Git giriş
    slide_content(
        prs,
        "Git ile Versiyon Kontrolü",
        "Eğitimin ilk adımı: Kodunuzu güvenle yönetmek",
        [
            "Git = Değişiklik geçmişi tutan dağıtık versiyon kontrol sistemi",
            "Repository (repo): Projenin tamamı + tüm commit geçmişi",
            "Branch: Paralel geliştirme hattı (ör. feature/odev-1)",
            "Temel akış: değiştir → stage → commit → push → pull request",
        ],
        code="git status          # ne değişti?\ngit add .             # stage\ngit commit -m \"mesaj\"  # kaydet\ngit push              # uzak repoya gönder\ngit pull              # uzaktan güncelle",
    )

    # 5 — Git kavramlar
    slide_two_column(
        prs,
        "Git — Temel Komutlar ve Kavramlar",
        "Günlük kullanım",
        [
            "git clone — projeyi indir",
            "git status — çalışma alanı durumu",
            "git add — commit'e hazırla",
            "git commit — anlamlı snapshot",
            "git push / git pull — senkronizasyon",
        ],
        "İyi alışkanlıklar",
        [
            "Küçük, anlamlı commit mesajları",
            "Her ödev için ayrı branch",
            "Push etmeden önce dotnet build",
            "Conflict olursa panik yok — birlikte çözülür",
            "Ödev teslimi: branch + commit veya diff",
        ],
    )

    # 6 — Solution yapısı
    slide_content(
        prs,
        "Solution Yapısı",
        "StajyerDotNetRehberi.sln — 4 proje, tek yol haritası",
        [
            "01.TemelCSharp — Console | Tipler, if/switch, döngüler",
            "02.FonksiyonlarVeAkis — Console | Metodlar, validasyon, try/catch",
            "03.OopVeYapilar — Console | Class, interface, polymorphism",
            "04.MiniWebApi — Web API | Controller, DI, lifecycle, Swagger, AutoMapper",
            "docs/ — YolHaritasi.md, Odevler.md, NASIL-CALISTIRILIR.md",
            "Her projede DERS-XX etiketli dosyalar → sırayla takip edin",
        ],
    )

    # 7 — 2 günlük plan
    slide_two_column(
        prs,
        "2 Günlük Eğitim Planı",
        "Gün 1 — Zemin + C# Temelleri",
        [
            "Sabah: Yazılım, mimari, protokoller, dil modelleri (Bölüm 1)",
            "Git tanıtımı + repo klonlama",
            "01.TemelCSharp — Ders01, 02, 03",
            "02.FonksiyonlarVeAkis — Ders04",
            "Öğleden sonra: 03.OopVeYapilar",
        ],
        "Gün 2 — Web API",
        [
            "Sabah: 03 tekrar (kisa)",
            "04.MiniWebApi — Program.cs okuma",
            "DI lifecycle demo (Swagger)",
            "Product CRUD + AutoMapper",
            "Odev branch'i acma + commit pratigi",
        ],
    )

    # ===== C# TEMELLERİ — DETAY =====
    slide_section(
        prs,
        "BÖLÜM 2A",
        "C# Temelleri — Detaylı",
        "Veri tipleri, akış, metodlar ve OOP",
    )

    slide_content(
        prs,
        "Modül 01 — Genel Bakış",
        "01.TemelCSharp | Ders01 → Ders03",
        [
            "Ders01_Tipler.cs — tipler, var, nullable, const",
            "Ders02_Kosullar.cs — if / else if / else, switch expression",
            "Ders03_Donguler.cs — for, foreach",
            "Çalıştırma: F5 veya dotnet run --project 01.TemelCSharp",
            "Her ders dosyasında DERS-XX başlığı ve öğrenme hedefleri var",
        ],
    )

    slide_two_column(
        prs,
        "Değer Tipleri (Value Types)",
        "Neler değer tipidir?",
        [
            "int, bool, char, double, decimal, float",
            "struct türleri (ileride)",
            "enum (ileride)",
            "Küçük, basit, doğrudan değer taşıyan tipler",
            "Varsayılan: int→0, bool→false",
        ],
        "Davranış",
        [
            "Değişkende değerin kendisi tutulur",
            "Kopyalayınca bağımsız kopya oluşur",
            "null olamazlar (int, bool vb.)",
            "Karşılaştırma genelde değerle yapılır",
            "Örnek: int yas = 22;",
        ],
    )

    slide_two_column(
        prs,
        "Referans Tipleri (Reference Types)",
        "Neler referans tipidir?",
        [
            "string, class, interface, array, delegate",
            "object (tüm class'ların atası)",
            "Değişkende adres/referans tutulur",
            "Asıl veri heap'te (detaya şimdilik girmeyin)",
            "null olabilirler",
        ],
        "Davranış",
        [
            "İki değişken aynı nesneyi gösterebilir",
            "Biri değiştirirse diğeri de etkilenebilir",
            "Product, List<T> gibi yapılar referans tip",
            "string referanstır ama kullanımı kolaydır",
            "OOP modülünde class'larla netleşir",
        ],
    )

    slide_content(
        prs,
        "Değer vs Referans — Kopyalama Farkı",
        "Stajyerlerin en çok karıştırdığı nokta",
        [
            "Değer tipi: kopya = yeni bağımsız kutu",
            "Referans tipi: kopya = aynı nesneye ikinci işaretçi",
            "Debug'da Locals penceresi değerleri canlı gösterir",
            "Immediate'de değişkeni kullanmadan önce satırın çalıştığından emin olun",
            "Kontrol sorusu: int? değer tipi mi? → Evet, nullable value type",
        ],
        code="int x = 5; int y = x; y = 9;     // x=5\nProduct p1 = urun; Product p2 = p1;\n// p1 ve p2 aynı nesneyi gösterir",
    )

    slide_content(
        prs,
        "Nullable Tipler — int? ve string?",
        "Değer olmayabilir durumlar için",
        [
            "int → her zaman sayı, boş olamaz",
            "int? → sayı VEYA null (henüz girilmedi)",
            "HasValue, Value ile güvenli okuma",
            "string? → C# nullable reference types (uyarı verir)",
            "Form alanı, opsiyonel not, ikinci telefon → nullable mantıklı",
        ],
        code='int? not = null;\nnot = 85;\nif (not.HasValue)\n    Console.WriteLine(not.Value);',
    )

    slide_content(
        prs,
        "Sık Kullanılan Tipler — Pratik Tablo",
        "Ders01_Tipler.cs ile eşleştirin",
        [
            "int — tam sayı: yaş, adet, puan",
            "string — metin: ad, adres, mesaj",
            "bool — true/false: aktifMi, gectiMi",
            "decimal + m suffix — para: 18500.50m (float/double para için riskli)",
            "double — bilimsel/ondalık (para değilse)",
            "char — tek karakter: 'A'",
        ],
        code='int yas = 22;\nstring ad = "Ayse";\nbool aktif = true;\ndecimal maas = 18500.50m;',
    )

    slide_two_column(
        prs,
        "var ve const",
        "var — tip çıkarımı",
        [
            "var x = 10; → derleyici int anlar",
            "Tip yok demek değil, gizli değil",
            "Öğrenirken açık tip yazın: int yas",
            "Sağ taraf net değilse var kullanmayın",
            "foreach'te: foreach (var item in liste)",
        ],
        "const — sabit",
        [
            "Derleme zamanında bilinen, değişmez değer",
            "const string ProjeAdi = \"...\";",
            "Runtime'da hesaplanan değer const olamaz",
            "readonly farklı (ileri seviye)",
            "Magic string yerine const tercih edin",
        ],
    )

    slide_content(
        prs,
        "Debug ile Tipleri İzleme",
        "Visual Studio — Ders01 anlatımı için",
        [
            "Breakpoint koy → F5 → F10 ile satır satır ilerle",
            "Debug → Windows → Locals (Ctrl+Alt+V, L)",
            "Autos: ilgili değişkenleri filtreler",
            "Watch: belirli ifadeyi sabitlemek için",
            "Immediate: dikkatli — satır çalışmadan değişken 0/null görünebilir",
        ],
    )

    slide_content(
        prs,
        "Ders02 — Koşullar (if / else)",
        "Program akışını dallandırma",
        [
            "if (koşul) → koşul true ise blok çalışır",
            "else if → sırayla dener, ilk tutan çalışır",
            "else → hiçbiri tutmazsa",
            "puan = 72 → >=90 hayır, >=70 evet → Not B",
            "Tek satır if mümkün; birden fazla satırda { } kullanın",
        ],
        code="if (puan >= 90)       // A\nelse if (puan >= 70)  // B\nelse if (puan >= 50)  // C\nelse                  // F",
    )

    slide_two_column(
        prs,
        "Karşılaştırma Operatörleri",
        "Ders02'de kullanılanlar",
        [
            "== eşit mi | != farklı mı",
            ">= büyük eşit | <= küçük eşit",
            "> büyük | < küçük",
            "= atama | == karşılaştırma (karıştırmayın!)",
            "bool ile: if (aktifMi) doğrudan kullanılabilir",
        ],
        "switch expression",
        [
            "Sabit değerlere göre seçim: gün, durum kodu",
            "gun switch { \"Cuma\" => \"...\", _ => \"...\" }",
            "or ile çoklu eşleşme: Pazartesi or Salı",
            "_ = default (hiçbiri tutmazsa)",
            "Sonuç değişkene atanabilir: string mesaj = ...",
        ],
    )

    slide_two_column(
        prs,
        "Ders03 — Döngüler",
        "for döngüsü",
        [
            "Kaç kez tekrar belli: for (int i=1; i<=5; i++)",
            "Başlangıç; koşul; artış ifadesi",
            "İndeks lazımsa for",
            "Sonsuz döngüye dikkat: while(true) tehlikeli",
            "break → döngüden çık, continue → sonraki tur",
        ],
        "foreach döngüsü",
        [
            "Koleksiyon/dizi üzerinde gezinme",
            "foreach (var tech in teknolojiler)",
            "İndeks gerekmezse daha okunaklı",
            "OOP'te List<T> ile sık kullanılır",
            "for + index vs foreach: ihtiyaca göre seç",
        ],
    )

    slide_content(
        prs,
        "Modül 02 — Metodlar (Fonksiyonlar)",
        "02.FonksiyonlarVeAkis | Ders04_Metodlar.cs",
        [
            "Metod = isimlendirilmiş, tekrar kullanılabilir kod bloğu",
            "Parametre: girdi | Dönüş değeri: çıktı (void = çıktı yok)",
            "Varsayılan parametre: bool onemli = false",
            "Overload: aynı isim, farklı parametre — Topla(a,b) ve Topla(a,b,c)",
            "static: nesne oluşturmadan çağrı (yardımcı metodlar)",
        ],
        code="static string Formatla(string mesaj, bool onemli = false)\nstatic int Topla(int a, int b)\nstatic int Topla(int a, int b, int c)",
    )

    slide_content(
        prs,
        "try / catch — Hata Yakalama",
        "Program çökmesin, kontrollü hata mesajı ver",
        [
            "try { riskli kod } catch (ExceptionTipi ex) { logla / mesaj }",
            "DivideByZeroException — sıfıra bölme",
            "catch olmadan hata → uygulama durur (console'da kırmızı)",
            "Gerçek projede: loglama + anlamlı mesaj + uygun HTTP kodu",
            "MesajServisi.cs — iş kuralı + validasyon örneği",
        ],
        code="try {\n    int s = Bol(10, 0);\n} catch (DivideByZeroException ex) {\n    Console.WriteLine(ex.Message);\n}",
    )

    slide_section(
        prs,
        "BÖLÜM 2B",
        "Nesne Yönelimli Programlama",
        "Class, interface, polymorphism",
    )

    slide_content(
        prs,
        "OOP — Temel Kavramlar",
        "03.OopVeYapilar modülü",
        [
            "Class (sınıf): veri + davranış şablonu — Product, EmailNotifier",
            "Object (nesne): class'tan üretilen somut örnek — new Product(...)",
            "Encapsulation: private field + public property (dışarıdan kontrollü erişim)",
            "Interface: sözleşme — ne yapılacağı, nasıl değil",
            "Polymorphism: INotifier referansı, farklı davranış (Email vs SMS)",
        ],
    )

    slide_two_column(
        prs,
        "Class ve Encapsulation",
        "Product.cs örneği",
        [
            "private alanlar dışarıdan doğrudan erişilmez",
            "public property ile kontrollü okuma/yazma",
            "FiyatGuncelle() — iş kuralı tek yerde",
            "new Product(1, \"Kitap\", 149.90m)",
            "ToString() override — konsola yazdırma",
        ],
        "Interface — INotifier",
        [
            "Gonder(string mesaj) sözleşmesi",
            "KanalAdi property",
            "EmailNotifier ve SmsNotifier implement eder",
            "INotifier notifier = new EmailNotifier();",
            "Aynı metot çağrısı, farklı kanal davranışı",
        ],
    )

    slide_content(
        prs,
        "Polymorphism ve Koleksiyonlar",
        "Ders05 + Ders06",
        [
            "Polymorphism: üst tip (INotifier) referansı, alt tip (Email/SMS) nesnesi",
            "List<INotifier> — tek listede farklı notifier'lar",
            "Neden List<EmailNotifier> değil? → Yeni kanal eklemek kolay",
            "foreach ile tüm notifier'lara mesaj gönder",
            "03'te DI yok — new ile elle bağlama (bilinçli tercih)",
        ],
        code="List<INotifier> kanallar = new();\nkanallar.Add(new EmailNotifier());\nforeach (var k in kanallar)\n    k.Gonder(\"Merhaba\");",
    )

    slide_two_column(
        prs,
        "03 vs 04 — Elle Bağlama vs DI",
        "03.OopVeYapilar (Console)",
        [
            "new EmailNotifier() — kendin oluştur",
            "Bağımlılığı kod içinde sabitlersin",
            "Polymorphism öğrenmek için ideal",
            "Test etmek zor: her yerde new var",
            "Sıkı bağlılık (tight coupling)",
        ],
        "04.MiniWebApi (Web API)",
        [
            "builder.Services.AddScoped<INotifier, EmailNotifier>()",
            "Controller constructor'a INotifier gelir",
            "Framework instance oluşturur ve yönetir",
            "Testte sahte (mock) notifier verilebilir",
            "Gevşek bağlılık (loose coupling)",
        ],
    )

    slide_section(
        prs,
        "BÖLÜM 2C",
        "Web API ve Controller'lar",
        "Program.cs, DI, Swagger",
    )

    slide_content(
        prs,
        "Modül 04 — Program.cs",
        "04.MiniWebApi — uygulamanın kalbi",
        [
            "1) WebApplication.CreateBuilder — host ve config",
            "2) builder.Services.Add... — DI kayıtları",
            "3) builder.Services.AddControllers() — Controller desteği",
            "4) builder.Build() + middleware (Swagger, HTTPS)",
            "5) app.MapControllers() — route'ları bağla",
            "6) app.Run() — sunucuyu başlat",
        ],
    )

    slide_content(
        prs,
        "Controller Yapısı",
        "Minimal API yerine sınıf tabanlı route'lar",
        [
            "[ApiController] — API davranışı (otomatik validasyon vb.)",
            "[Route(\"api/products\")] — URL öneki",
            "[HttpGet], [HttpPost] — HTTP metodu + action",
            "Constructor injection: IProductService servis olarak gelir",
            "Her public metot = Swagger'daki bir endpoint",
        ],
        code="[ApiController]\n[Route(\"api/ders/di\")]\npublic class DiController : ControllerBase\n{\n    [HttpGet(\"singleton\")]\n    public IActionResult Singleton() => Ok(...);\n}",
    )

    slide_content(
        prs,
        "DiController — Lifetime Demo",
        "Controllers/DiController.cs — anlaşılır yapı",
        [
            "Constructor'da Singleton, Scoped, Transient enjekte edilir",
            "Singleton() → her çağrıda aynı InstanceId",
            "Transient() → her çağrıda yeni InstanceId",
            "ScopedAyniIstek() → aynı HTTP isteğinde iki Scoped = aynı ID",
            "Karsilastir() → üç lifetime yan yana",
        ],
    )

    slide_content(
        prs,
        "Dependency Injection — Yaşam Döngüleri",
        "Swagger'da /api/ders/di/* ile canlı demo",
        [
            "Singleton — uygulama boyunca tek instance (cache, repo, config)",
            "Scoped — her HTTP isteği için bir instance (ProductService)",
            "Transient — her çözümde yeni instance (hafif yardımcılar)",
            "IProductRepository → Singleton | IProductService → Scoped",
            "Yanlış lifetime → bug (ör. Scoped servisi Singleton'a inject etmek)",
        ],
    )

    slide_content(
        prs,
        "HTTP Status Kodları",
        "API yanıtlarını anlama",
        [
            "200 OK — başarılı GET",
            "201 Created — başarılı POST (yeni kayıt)",
            "400 Bad Request — geçersiz istek (validasyon hatası)",
            "404 Not Found — kayıt yok",
            "500 Internal Server Error — sunucu hatası",
            "ProductsController: NotFound(), BadRequest(), CreatedAtAction()",
        ],
    )

    slide_content(
        prs,
        "Swagger ile API Testi",
        "https://localhost:7080/swagger",
        [
            "GET /api/health — API ayakta mı?",
            "GET /api/ders/oop/bildirim — DI ile INotifier",
            "GET /api/ders/di/singleton — Singleton lifecycle",
            "GET /api/ders/di/scoped-ayni-istek — ayniInstance: true",
            "GET /api/products — AutoMapper + in-memory liste",
            "POST /api/products — yeni ürün (body: JSON)",
        ],
    )

    slide_content(
        prs,
        "04.MiniWebApi — Proje Katmanları",
        "Gerçek projelere benzer klasör yapısı",
        [
            "Controllers/ — HTTP route ve action metotları",
            "Services/ — iş mantığı (ProductService, Notifier'lar)",
            "Interfaces/ — soyutlamalar (IProductService, INotifier)",
            "Models/ — domain entity (Product)",
            "Dtos/ — API sözleşmesi (ProductDto, CreateProductRequest)",
            "Mapping/ — AutoMapper (Product → ProductDto)",
        ],
    )

    slide_content(
        prs,
        "AutoMapper — Neden DTO?",
        "Entity'yi dışarıya doğrudan açmayın",
        [
            "Product (model) = veritabanı/iş mantığı alanları",
            "ProductDto = API'nin döndürdüğü sade görünüm",
            "CreateProductRequest = istemciden gelen ekleme verisi",
            "ProductProfile.cs — map kuralları tek yerde",
            "Aynı entity'den farklı DTO'lar üretilebilir (liste vs detay)",
        ],
    )

    slide_two_column(
        prs,
        "Git — Branch ve İş Akışı",
        "Takım çalışması",
        [
            "main/master — ana hat, stabil kod",
            "feature/odev-adi — ödev veya geliştirme dalı",
            "git checkout -b feature/yeni-ozellik",
            "Pull Request — kod inceleme + merge",
            "Conflict — aynı satır iki kişide değişmiş",
        ],
        "Commit mesajı örnekleri",
        [
            "feat: MesajServisi uzunluk kontrolu eklendi",
            "fix: null kontrolu duzeltildi",
            "docs: README guncellendi",
            "Kısa, ne yaptığını anlatan, Türkçe/İngilizce tutarlı",
            "Push öncesi: dotnet build",
        ],
    )

    slide_two_column(
        prs,
        "Ödevler",
        "Kolay → Orta",
        [
            "01: double örneği ekle",
            "02: MesajServisi max uzunluk",
            "03: PushNotifier (INotifier)",
            "04: DI kaydını SmsNotifier yap",
            "POST /api/products ile ürün ekle",
        ],
        "Zor (isteğe bağlı)",
        [
            "ProductProfile ters map",
            "ILogger ile ProductService log",
            "Yeni endpoint: tum kanallardan bildirim",
            "Teslim: kendi branch'inde commit",
            "docs/Odevler.md tam liste",
        ],
    )

    slide_content(
        prs,
        "Eğitim Sonrası — Sonraki Adımlar",
        "Bu repo bilinçli olarak sınırlı; temel sağlam olunca:",
        [
            "Entity Framework Core — veritabanı erişimi",
            "JWT Authentication — güvenli API",
            "xUnit — birim ve entegrasyon testleri",
            "RabbitMQ — AMQP ile mesaj kuyruğu (sunumda anlattık)",
            "Clean Architecture / CQRS (ileri seviye)",
        ],
    )

    slide_content(
        prs,
        "Özet",
        "İki günün sonunda neleri bilmeliyiz?",
        [
            "Mimari: frontend / backend / DB + TCP, HTTP, AMQP",
            "Dil modelleri: Java thread, Node event loop, .NET async",
            "C#: değer vs referans tip, nullable, if/switch, for/foreach",
            "OOP: class, interface, polymorphism, List<INotifier>",
            "Web API: Controller, DI lifetime, Swagger, DTO, AutoMapper",
            "Git: branch, commit, push, pull",
        ],
    )

    slide_title(
        prs,
        "Sorular?",
        "İyi çalışmalar — kod yazarak öğrenin!",
        "StajyerDotNetRehberi | .NET 8",
    )

    prs.save(OUTPUT)
    print("Sunum olusturuldu:", OUTPUT)


if __name__ == "__main__":
    build()

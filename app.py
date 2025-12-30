import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

# ==================== 1. VERİ MODELLERİ ====================
class Product:
    """Ürün bilgilerini tutar"""
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    """Masa siparişlerini yönetir"""
    def __init__(self, table_no):
        self.table_no = table_no
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def total(self):
        return sum(p.price for p in self.products)

# ==================== 2. MENÜ VERİSİ ====================
menu_kategoriler = {
    "Soğuk Kahveler": [
        Product("Cold Brew", 65),
        Product("Ice Americano", 65),
        Product("Ice Latte", 90),
        Product("Ice Mocha", 50),
        Product("Ice White Mocha", 95),
        Product("Ice Berry Latte", 95),
        Product("Ice Caramel Latte", 95),
        Product("Ice Salted Caramel Latte", 95),
        Product("Ice Zebra Latte", 95),
    ],
    "Sıcak Kahveler": [
        # Kendi görseli olan ürünler
        Product("Filtre Kahve", 60),
        Product("Americano", 60),
        Product("Cortado", 55),
        Product("Affogato", 75),
        Product("Single Espresso", 45),
        Product("Double Espresso", 50),
        Product("Türk Kahvesi", 40),
        Product("Spanish Latte", 90),
        Product("Lotus Latte", 95),
        Product("Tahin Latte", 95),
        Product("Salep Matcha", 85),
        Product("White Matcha", 80),
        # Latte görseli kullanan ürünler
        Product("Latte", 85),
        Product("Mocha", 30),
        Product("White Mocha", 45),
        Product("Berry Latte", 45),
        Product("Caramel Latte", 45),
        Product("Salted Caramel Latte", 45),
        Product("Zebra Latte", 45),
    ],
    "Tatlılar": [
        Product("San Sebastian", 120),
        Product("Brownie", 85),
        Product("Tiramisu", 130),
        Product("Frambuaz Cheesecake", 95),
        Product("Çilekli Bowl", 95),
        Product("Strawberry Cake", 100),
        Product("Strawberry Donut", 65),
        Product("Mozaik Pasta", 80),
        Product("Cookie", 50),
        Product("Çörek", 45),
    ],
    "Atıştırmalıklar": [
        Product("Mini Kurabiye", 45),
        Product("Kruvasan", 55),
        Product("Poğaça", 40),
        Product("Avocado Sandwich", 85),
        Product("Protein Shake", 75),
    ],
    "Sıcak İçecekler": [
        Product("Sıcak Beyaz", 80),
        Product("Sıcak Çikolata", 75),
        Product("Salep", 60),
        Product("Çay", 35),
        Product("Fincan Çay", 40),
    ],
    "Soğuk İçecekler": [
        Product("Blue Sky", 65),
        Product("Çilek Milkshake", 75),
        Product("Muz Milkshake", 75),
        Product("Çilek Frozen", 70),
        Product("Orman Meyve Frozen", 70),
        Product("Portakal Suyu", 50),
        Product("Soda", 30),
        Product("Su", 15),
        Product("meyveli soda",25),
    ]
}

# ==================== 3. GLOBAL DEĞİŞKENLER ====================
orders = []
aktif_siparis = None
masa_butonlari = {}

# ==================== 4. RENK PALETİ ====================
KOYU_KAHVE = "#0F0F0F"
ORTA_KAHVE = "#2B1F1F"
MASA_RENGI = "#1E1E1E"
BAR_RENGI = "#B8965A"
YAZI_RENGI = "#F5F5F5"
VURGU_ALTIN = "#B8965A"
SAG_KAHVE = "#2B1F1F"
DOLU_MASA = "#B8965A"
MASA_BORDER = "#2A2A2A"
MASA_HOVER = "#252525"
GRUP_BASLIK = "#B8965A"

# ==================== 5. ANA PENCERE ====================
root = tk.Tk()
root.title("Last Summer - Sipariş Otomasyonu")
root.attributes('-fullscreen', True)  # Tam ekran
root.config(bg=KOYU_KAHVE)

# ESC tuşu ile tam ekrandan çıkış
root.bind('<Escape>', lambda e: root.attributes('-fullscreen', False))
root.bind('<F11>', lambda e: root.attributes('-fullscreen', True))

# ==================== 6. ANA PANELLER ====================
sol_frame = tk.Frame(root, width=300, bg=KOYU_KAHVE)
sol_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)

orta_frame = tk.Frame(root, bg=ORTA_KAHVE, relief=tk.FLAT, borderwidth=0)
orta_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10, expand=True)

sag_frame = tk.Frame(root, width=300, bg=SAG_KAHVE, relief=tk.FLAT, borderwidth=0)
sag_frame.pack_propagate(False)

# ==================== 7. SOL PANEL: MASA DÜZENİ ====================
masa_frame = tk.Frame(sol_frame, bg=KOYU_KAHVE)

masa_label = tk.Label(sol_frame, text="M A S A   D Ü Z E N İ", font=("Helvetica Neue", 14, "normal"), 
                      bg=KOYU_KAHVE, fg=GRUP_BASLIK, relief=tk.FLAT, bd=0, pady=18)

masa_buton_frame = tk.Frame(masa_frame, bg=KOYU_KAHVE)
masa_buton_frame.pack(pady=15, padx=15, fill=tk.BOTH, expand=True)

# ==================== 8. SAĞ PANEL: AKTİF SİPARİŞ ====================
sag_baslik = tk.Label(sag_frame, text="AKTİF SİPARİŞ", font=("Arial", 16, "bold"), 
                      bg=SAG_KAHVE, fg=YAZI_RENGI, relief=tk.FLAT, bd=0)

siparis_bilgi = tk.Frame(sag_frame, bg=SAG_KAHVE)

# ==================== 9. ORTA PANEL: ÜRÜNLER / LOGO ====================
orta_icerik = tk.Frame(orta_frame, bg=ORTA_KAHVE)
orta_icerik.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# ==================== 10. YARDIMCI FONKSİYONLAR ====================
# Fotoğraf ve görsel işlemleri
def fotograf_yukle(dosya_yolu, genislik, yukseklik):
    """
    Fotoğraf yükler ve boyutlandırır
    
    Parametreler:
    - dosya_yolu: Fotoğrafın tam yolu (örn: "images/logo.png")
    - genislik: İstenilen genişlik (piksel)
    - yukseklik: İstenilen yükseklik (piksel)
    
    Örnek kullanım:
    logo_img = fotograf_yukle("images/logo.png", 200, 200)
    tk.Label(frame, image=logo_img).pack()
    """
    try:
        if os.path.exists(dosya_yolu):
            img = Image.open(dosya_yolu)
            img = img.resize((genislik, yukseklik), Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img)
        else:
            print(f"Fotoğraf bulunamadı: {dosya_yolu}")
            return None
    except Exception as e:
        print(f"Fotoğraf yükleme hatası: {e}")
        return None

def urun_fotografini_bul(urun_adi):
    """
    Ürün adına göre doğru fotoğrafı bulur
    Özel eşleştirmeler içerir
    """
    # Ürün adını dosya adı formatına çevir (küçük harf, boşluksuz)
    dosya_adi = urun_adi.lower().replace(" ", "")
    
    # Özel eşleştirmeler
    ozel_eslesmeler = {
        "sansebastian": "sansebastian",
        "minikurabiye": "minikurabiye",
        "fincançay": "fincançay",
        "çileklibowl": "çileklibowl",
        "filtrekahve": "filtrekahve",
        "türkkahvesi": "türkkahvesi",
        "sıcakbeyaz": "sıcakbeyaz",
        "sıcakçikolata": "sıcakçikolata",
        "hotwhitechocolate": "hotwhitechocolate",
        "hotchocolate": "sıcakçikolata",
        "coldbrew": "coldbrew",
        "singleespresso": "singleespresso",
        "doubleespresso": "doubleespresso",
        "spanishlatte": "spanishlatte",
        "lotuslatte": "lotuslatte",
        "tahinlatte": "tahinlatte",
        "salepmatcha": "salepmatcha",
        "whitematcha": "whitematcha",
        "frambuazcheesecake": "frambuazcheesecake",
        "strawberrycake": "strawberrycake",
        "strawberrydonut": "strawberrydonut",
        "mozaikpasta": "mozaikpasta",
        "avocadosandwich": "avocadosandwich",
        "proteinshake": "proteinshake",
        "bluesky": "bluesky",
        "çilekmilkshake": "çilek milkshake",
        "muzmilkshake": "muz milkshake",
        "çilekfrozen": "çilekfroozen",
        "ormanmeyvefrozen": "ormanmeyvefroozen",
        "portakalsuyu": "portakalsuyu",
    }
    
    # Özel eşleşme kontrolü
    if dosya_adi in ozel_eslesmeler:
        dosya_adi = ozel_eslesmeler[dosya_adi]
    # Americano kontrolü
    elif "americano" in dosya_adi:
        if "ice" in dosya_adi:
            dosya_adi = "ıceamericano"
        else:
            dosya_adi = "americano"
    # Mocha ve White Mocha için Latte fotoğrafı
    elif "mocha" in dosya_adi or ("white" in dosya_adi and "latte" not in dosya_adi):
        if "ice" in dosya_adi:
            dosya_adi = "ıcelatte"
        else:
            dosya_adi = "latte"
    # Latte türleri için özel kontrol
    elif "latte" in dosya_adi:
        if "ice" in dosya_adi:
            dosya_adi = "ıcelatte"
        else:
            dosya_adi = "latte"
    
    # Farklı uzantıları dene
    uzantilar = ['png', 'jpg', 'jpeg', 'PNG', 'JPG', 'JPEG']
    for uzanti in uzantilar:
        dosya_yolu = f"images/{dosya_adi}.{uzanti}"
        if os.path.exists(dosya_yolu):
            return dosya_yolu
    
    # Hiçbiri yoksa None dön (emoji gösterilecek)
    print(f"Fotoğraf bulunamadı: {urun_adi} -> {dosya_adi}")
    return None

# ==================== 11. SİPARİŞ YÖNETİMİ ====================
def urun_cikar(urun_index):
    """Siparişten ürün çıkartır"""
    if aktif_siparis and 0 <= urun_index < len(aktif_siparis.products):
        aktif_siparis.products.pop(urun_index)
        
        # Masa rengini güncelle
        if aktif_siparis.table_no in masa_butonlari:
            if len(aktif_siparis.products) == 0:
                masa_butonlari[aktif_siparis.table_no].config(bg=MASA_RENGI)
            else:
                masa_butonlari[aktif_siparis.table_no].config(bg=DOLU_MASA)
        
        siparis_guncelle()

def siparis_guncelle():
    """Sağ paneldeki sipariş bilgilerini günceller"""
    # Önceki içeriği hızlıca temizle
    children = siparis_bilgi.winfo_children()
    for widget in children:
        widget.pack_forget()
    for widget in children:
        widget.destroy()
    
    if not aktif_siparis:
        bos_frame = tk.Frame(siparis_bilgi, bg="#1A1106")
        bos_frame.pack(pady=40, padx=20, fill=tk.BOTH, expand=True)
        tk.Label(bos_frame, text="☕", font=("Arial", 50), bg="#1A1106", fg="#8B7355").pack(pady=10)
        tk.Label(bos_frame, text="Henüz sipariş açılmadı",
                bg="#1A1106", fg="#B8A99A", font=("Arial", 12, "italic")).pack()
        return
    
    # Başlık - Adisyon
    baslik_frame = tk.Frame(siparis_bilgi, bg=SAG_KAHVE)
    baslik_frame.pack(fill=tk.X, padx=10, pady=(15, 10))
    
    tk.Label(baslik_frame, text="ADİSYON",
            bg=SAG_KAHVE, fg="#E0E0E0", font=("Arial", 14, "bold")).pack()
    
    tk.Label(baslik_frame, text=f"Masa {aktif_siparis.table_no}",
            bg=SAG_KAHVE, fg="#A88860", font=("Arial", 10)).pack(pady=(3, 0))
    
    # Ayraç çizgisi
    tk.Frame(siparis_bilgi, bg="#6D5D4B", height=1).pack(fill=tk.X, padx=15, pady=(10, 5))
    
    # Ürünler için frame
    urun_liste_frame = tk.Frame(siparis_bilgi, bg=SAG_KAHVE)
    urun_liste_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=5)
    
    if aktif_siparis.products:
        for idx, p in enumerate(aktif_siparis.products):
            # Her ürün için hesap satırı
            urun_row = tk.Frame(urun_liste_frame, bg=SAG_KAHVE)
            urun_row.pack(fill=tk.X, padx=10, pady=2)
            
            # Ürün adı (sol taraf)
            urun_adi_frame = tk.Frame(urun_row, bg=SAG_KAHVE)
            urun_adi_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            tk.Label(urun_adi_frame, text=f"• {p.name}",
                    bg=SAG_KAHVE, fg="#E0E0E0", font=("Arial", 11),
                    anchor="w").pack(side=tk.LEFT, padx=(5, 0))
            
            # Sağ taraf (fiyat ve çıkart butonu)
            right_frame = tk.Frame(urun_row, bg=SAG_KAHVE)
            right_frame.pack(side=tk.RIGHT)
            
            # Fiyat
            tk.Label(right_frame, text=f"{p.price}₺",
                    bg=SAG_KAHVE, fg="#E0E0E0", font=("Arial", 11),
                    width=7, anchor="e").pack(side=tk.LEFT, padx=(10, 5))
            
            # Çıkart butonu - kırmızı tire
            cikar_btn = tk.Button(right_frame, text="–", command=lambda i=idx: urun_cikar(i),
                     bg=SAG_KAHVE, fg="#FF4444", font=("Arial", 14, "bold"),
                     width=2, relief=tk.FLAT, bd=0,
                     activebackground=SAG_KAHVE, activeforeground="#FF0000",
                     cursor="arrow")
            cikar_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
        # Alt çizgi (ürünlerin bittiğini gösterir)
        tk.Frame(urun_liste_frame, bg="#6D5D4B", height=1).pack(fill=tk.X, padx=10, pady=10)
    else:
        # Boş sipariş - hiçbir şey gösterme
        pass
    
    # Toplam - hesap stili
    toplam_row = tk.Frame(siparis_bilgi, bg=SAG_KAHVE)
    toplam_row.pack(fill=tk.X, padx=10, pady=(15, 10))
    
    # Toplam yazısı (sol)
    tk.Label(toplam_row, text="TOPLAM",
            bg=SAG_KAHVE, fg="#FFD700", font=("Arial", 14, "bold"),
            anchor="w").pack(side=tk.LEFT, padx=(5, 0))
    
    # Toplam tutar (sağ)
    tk.Label(toplam_row, text=f"{aktif_siparis.total()}₺",
            bg=SAG_KAHVE, fg="#FFD700", font=("Arial", 14, "bold"),
            width=10, anchor="e").pack(side=tk.RIGHT, padx=(0, 5))
    
# ==================== 12. EKRAN NAVİGASYONU ====================
def masa_sec(masa_no):
    """Masa seçildiğinde sipariş ekranına geçer"""
    global aktif_siparis
    
    # Mevcut siparişi kontrol et
    for siparis in orders:
        if siparis.table_no == masa_no:
            aktif_siparis = siparis
            break
    else:
        # Yeni sipariş oluştur
        aktif_siparis = Order(masa_no)
        orders.append(aktif_siparis)
    
    # Ekranı güncelle
    siparis_guncelle()
    
    # Ekran geçişi
    masa_label.pack_forget()
    masa_frame.pack_forget()
    kategori_frame.pack(fill=tk.BOTH, expand=True)
    geri_btn_container.pack(pady=10, padx=10, fill=tk.X)
    sag_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=10, pady=10)
    sag_baslik.pack(pady=10)
    siparis_bilgi.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

def logo_goster():
    """Ana ekranda logo/reklam gösterir"""
    for widget in orta_icerik.winfo_children():
        widget.destroy()
    
    logo_frame = tk.Frame(orta_icerik, bg=ORTA_KAHVE)
    logo_frame.pack(expand=True, fill=tk.BOTH, pady=50)
    
    tk.Label(logo_frame, text="☕", font=("Arial", 80), 
             bg=ORTA_KAHVE, fg="#C6A667").pack(pady=20)
    tk.Label(logo_frame, text="LAST SUMMER", font=("Arial", 32, "bold"), 
             bg=ORTA_KAHVE, fg=YAZI_RENGI).pack(pady=10)
    tk.Label(logo_frame, text="Sıcak Anlar, Taze Lezzetler", font=("Arial", 11), 
             bg=ORTA_KAHVE, fg="#888888").pack(pady=5)

def ana_menuye_don():
    """Masa seçim ekranına geri döner"""
    # Ekran geçişi
    kategori_frame.pack_forget()
    geri_btn_container.pack_forget()
    sag_frame.pack_forget()
    
    logo_goster()
    
    if not masa_frame.winfo_ismapped():
        masa_label.pack(side=tk.TOP, fill=tk.X)
        masa_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
    
    # Dolu masaları işaretle
    for siparis in orders:
        if siparis.products and siparis.table_no in masa_butonlari:
            masa_butonlari[siparis.table_no].config(bg=DOLU_MASA, fg="black")

def urun_ekle(prod):
    """Aktif siparişe ürün ekler"""
    if not aktif_siparis:
        messagebox.showerror("Hata", "Önce masa seç!")
        return
    
    aktif_siparis.add_product(prod)
    siparis_guncelle()
    
    # Masayı dolu olarak işaretle
    masa_no = aktif_siparis.table_no
    if masa_no in masa_butonlari:
        masa_butonlari[masa_no].config(bg=DOLU_MASA)

# ==================== 13. ÜRÜN GÖRÜNTÜLEME ====================
def kategori_goster(kategori):
    """Seçilen kategorinin ürünlerini gösterir"""
    for widget in orta_icerik.winfo_children():
        widget.destroy()
    
    tk.Label(orta_icerik, text=kategori, font=("Arial", 13, "bold"), 
             fg=YAZI_RENGI, bg=ORTA_KAHVE, relief=tk.FLAT, bd=0).pack(pady=10)
    
    # Scrollbar ile canvas container
    container = tk.Frame(orta_icerik, bg=ORTA_KAHVE)
    container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    # Canvas oluştur
    canvas = tk.Canvas(container, bg=ORTA_KAHVE, highlightthickness=0)
    scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview, 
                             bg=KOYU_KAHVE, troughcolor=KOYU_KAHVE, 
                             activebackground=VURGU_ALTIN, bd=0, 
                             highlightthickness=0, width=24)
    canvas.configure(yscrollcommand=scrollbar.set)
    
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    # Ürünler için frame
    urun_grid = tk.Frame(canvas, bg=ORTA_KAHVE)
    canvas_window = canvas.create_window((0, 0), window=urun_grid, anchor="nw")
    
    # Canvas genişliğine göre frame'i ayarla
    def on_frame_configure(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))
    
    def on_canvas_configure(event):
        canvas.itemconfig(canvas_window, width=event.width)
    
    urun_grid.bind("<Configure>", on_frame_configure)
    canvas.bind("<Configure>", on_canvas_configure)
    
    # Grid sütunlarını eşit genişlikte yap
    urun_grid.grid_columnconfigure(0, weight=1, uniform="cols", minsize=150)
    urun_grid.grid_columnconfigure(1, weight=1, uniform="cols", minsize=150)
    urun_grid.grid_columnconfigure(2, weight=1, uniform="cols", minsize=150)
    
    # Ürünleri 3'lü grid olarak yerleştir
    urunler = menu_kategoriler[kategori]
    for idx, urun in enumerate(urunler):
        row = idx // 3
        col = idx % 3
        
        # Ürün container (çerçevesiz)
        urun_container = tk.Frame(urun_grid, bg=ORTA_KAHVE)
        urun_container.grid(row=row, column=col, padx=15, pady=8)
        
        # Fotoğrafı yükle
        foto_yolu = urun_fotografini_bul(urun.name)
        urun_foto = fotograf_yukle(foto_yolu, 180, 180)
        
        if urun_foto:
            # Fotoğraf varsa göster
            foto_btn = tk.Button(urun_container, image=urun_foto,
                      bg=ORTA_KAHVE, relief=tk.FLAT, bd=0, 
                      activebackground=ORTA_KAHVE, cursor="arrow",
                      command=lambda p=urun: urun_ekle(p))
            foto_btn.image = urun_foto  # Referansı sakla
            foto_btn.pack()
        else:
            # Fotoğraf yoksa emoji göster
            tk.Button(urun_container, text="🖼️", font=("Arial", 25),
                      bg=ORTA_KAHVE, fg="#8B7355", width=5, height=2,
                      relief=tk.FLAT, bd=0, cursor="arrow",
                      command=lambda p=urun: urun_ekle(p)).pack()
        
        # Ürün adı (fotoğrafın altında)
        tk.Label(urun_container, text=urun.name, font=("Arial", 10, "bold"),
                 bg=ORTA_KAHVE, fg=YAZI_RENGI).pack(pady=(8,5))
    
    # Scroll bölgesini ayarla
    urun_grid.update_idletasks()
    on_frame_configure()
    
    # Mouse wheel - sadece canvas için
    def on_mousewheel(event):
        canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")
    
    # Sadece canvas ve içindeki widget'lara bind
    canvas.bind("<MouseWheel>", on_mousewheel)
    urun_grid.bind("<MouseWheel>", on_mousewheel)
    


# ==================== 14. SOL PANEL: KATEGORİLER ====================
kategori_frame = tk.Frame(sol_frame, bg=ORTA_KAHVE)

tk.Label(kategori_frame, text="Menü Kategorileri", font=("Arial", 14, "bold"), 
         bg=ORTA_KAHVE, fg=YAZI_RENGI, relief=tk.FLAT, bd=0).pack(pady=15)

for kategori in menu_kategoriler.keys():
    btn_frame = tk.Frame(kategori_frame, bg=KOYU_KAHVE, relief=tk.FLAT, bd=0)
    btn_frame.pack(pady=6, padx=10, fill=tk.X)
    
    btn = tk.Button(btn_frame, text=kategori, command=lambda k=kategori: kategori_goster(k),
              font=("Arial", 11, "bold"), bg="#FFFFFF", fg="#000000",
              relief=tk.FLAT, bd=0, padx=15, pady=12, width=20,
              activebackground="#E0E0E0", activeforeground="#000000",
              cursor="arrow")
    
    # Hover efekti
    def on_enter(e, b=btn):
        b.config(bg="#EFEFEF")
    def on_leave(e, b=btn):
        b.config(bg="#FFFFFF")
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    btn.pack(padx=3, pady=3)

# ==================== 15. KONTROL BUTONLARI ====================
geri_btn_container = tk.Frame(sol_frame, bg="#3A3A3A", relief=tk.FLAT, bd=0)
geri_btn = tk.Button(geri_btn_container, text="← Geri", command=ana_menuye_don,
                     font=("Arial", 11, "bold"), bg="#3A3A3A", fg=VURGU_ALTIN,
                     relief=tk.FLAT, bd=0, padx=20, pady=12, width=18,
                     activebackground="#4A4A4A", cursor="arrow")
geri_btn.pack(padx=3, pady=3)

# ==================== 16. MASA DÜZENİ (BUTONLAR) ====================

# Basit masa butonu oluşturucu
def glassmorphism_buton(parent, text, command, row, col, rowspan=1, colspan=1, sticky=""):
    btn = tk.Button(parent, text=text, command=command,
                    font=("Helvetica Neue", 18, "normal"), 
                    bg=MASA_RENGI, fg="black",
                    width=6, height=2, relief=tk.FLAT, bd=0,
                    highlightthickness=2, highlightbackground=MASA_BORDER)
    btn.grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, 
             padx=10, pady=10, sticky=sticky, ipadx=8, ipady=8)
    return btn

# İç Alan Başlığı
ic_alan_label = tk.Label(masa_buton_frame, text="İ Ç   A L A N", 
                         font=("Helvetica Neue", 10, "normal"), 
                         bg=KOYU_KAHVE, fg=GRUP_BASLIK)
ic_alan_label.grid(row=0, column=0, columnspan=4, sticky="w", padx=20, pady=(10, 12))

# Giriş
giris_btn = tk.Label(masa_buton_frame, text="🚪\nG İ R İ Ş", bg=MASA_RENGI, fg="white", 
         font=("Helvetica Neue", 9, "bold"), width=6, height=2, 
         relief=tk.FLAT, bd=0, highlightthickness=2, highlightbackground=MASA_BORDER)
giris_btn.grid(row=1, column=0, padx=10, pady=10, ipadx=8, ipady=8)

# Üst sıra masalar (1, 2, 3)
btn1 = glassmorphism_buton(masa_buton_frame, "1", lambda: masa_sec(1), 1, 1)
masa_butonlari[1] = btn1

btn2 = glassmorphism_buton(masa_buton_frame, "2", lambda: masa_sec(2), 1, 2)
masa_butonlari[2] = btn2

btn3 = glassmorphism_buton(masa_buton_frame, "3", lambda: masa_sec(3), 1, 3)
masa_butonlari[3] = btn3

# Sol sütun masalar (4, 7)
btn4 = glassmorphism_buton(masa_buton_frame, "4", lambda: masa_sec(4), 2, 0)
masa_butonlari[4] = btn4

btn7 = glassmorphism_buton(masa_buton_frame, "7", lambda: masa_sec(7), 3, 0)
masa_butonlari[7] = btn7

# Masa 10 (büyük)
btn10 = tk.Button(masa_buton_frame, text="10", command=lambda: masa_sec(10),
                 font=("Helvetica Neue", 22, "normal"), 
                 bg=MASA_RENGI, fg="black",
                 width=6, height=5, relief=tk.FLAT, bd=0,
                 highlightthickness=2, highlightbackground=MASA_BORDER)
btn10.grid(row=4, column=0, rowspan=2, padx=10, pady=10, sticky="ns", ipadx=8, ipady=12)
masa_butonlari[10] = btn10

# Orta sütun masalar (5, 8, 11)
btn5 = glassmorphism_buton(masa_buton_frame, "5", lambda: masa_sec(5), 2, 1)
masa_butonlari[5] = btn5

btn8 = glassmorphism_buton(masa_buton_frame, "8", lambda: masa_sec(8), 3, 1)
masa_butonlari[8] = btn8

btn11 = glassmorphism_buton(masa_buton_frame, "11", lambda: masa_sec(11), 4, 1)
masa_butonlari[11] = btn11

# Sağ orta sütun masalar (6, 9, 12)
btn6 = glassmorphism_buton(masa_buton_frame, "6", lambda: masa_sec(6), 2, 2)
masa_butonlari[6] = btn6

btn9 = glassmorphism_buton(masa_buton_frame, "9", lambda: masa_sec(9), 3, 2)
masa_butonlari[9] = btn9

btn12 = glassmorphism_buton(masa_buton_frame, "12", lambda: masa_sec(12), 4, 2)
masa_butonlari[12] = btn12

# Bar
bar_label = tk.Label(masa_buton_frame, text="☕\n\nB A R", bg=BAR_RENGI, fg="white", 
         font=("Helvetica Neue", 11, "bold"), 
         relief=tk.FLAT, bd=0, highlightthickness=0)
bar_label.grid(row=2, column=3, rowspan=3, padx=10, pady=10, sticky="nsew")

# Masa 13 (büyük) - Özel hover
btn13 = tk.Button(masa_buton_frame, text="13", command=lambda: masa_sec(13),
                  font=("Helvetica Neue", 18, "normal"), 
                  bg=MASA_RENGI, fg="black",
                  width=14, height=2, relief=tk.FLAT, bd=0,
                  highlightthickness=2, highlightbackground=MASA_BORDER,
                  activebackground=MASA_HOVER, cursor="arrow")
btn13.grid(row=5, column=1, columnspan=2, padx=10, pady=10, sticky="ew", ipadx=8, ipady=8)

def btn13_hover(e):
    if btn13.cget('bg') != DOLU_MASA:
        btn13.config(bg=MASA_HOVER)
def btn13_leave(e):
    if btn13.cget('bg') != DOLU_MASA:
        btn13.config(bg=MASA_RENGI)

btn13.bind("<Enter>", btn13_hover)
btn13.bind("<Leave>", btn13_leave)
masa_butonlari[13] = btn13

# WC
wc_label = tk.Label(masa_buton_frame, text="🚻\nW C", bg=MASA_RENGI, fg="white", 
         font=("Helvetica Neue", 10, "bold"), width=6, height=2, 
         relief=tk.FLAT, bd=0, highlightthickness=2, highlightbackground=MASA_BORDER)
wc_label.grid(row=5, column=3, padx=10, pady=10, ipadx=8, ipady=8)

# Minimal ayırıcı
tk.Frame(masa_buton_frame, bg="#2A2A2A", height=1).grid(
    row=6, column=0, columnspan=4, sticky="ew", padx=20, pady=15)

# Bahçe Başlığı
bahce_label = tk.Label(masa_buton_frame, text="B A H Ç E", 
                       font=("Helvetica Neue", 10, "normal"), 
                       bg=KOYU_KAHVE, fg=GRUP_BASLIK)
bahce_label.grid(row=7, column=0, columnspan=4, sticky="w", padx=20, pady=(15, 12))

# Bahçe alanı - Soft glass frame
bahce_frame = tk.Frame(masa_buton_frame, bg="#0F1F0F", relief=tk.FLAT, bd=0,
                       highlightthickness=2, highlightbackground="#2A4A2A")
bahce_frame.grid(row=8, column=0, columnspan=4, sticky="ew", padx=15, pady=(0, 15))

# Arka bahçe masaları (14, 15, 16)
btn14 = tk.Button(bahce_frame, text="14", command=lambda: masa_sec(14),
                font=("Helvetica Neue", 18, "normal"), 
                bg="#1A2A1A", fg="black",
                width=6, height=2, relief=tk.FLAT, bd=0,
                highlightthickness=2, highlightbackground="#2A4A2A")
btn14.grid(row=0, column=0, padx=20, pady=15, ipadx=8, ipady=8)
masa_butonlari[14] = btn14

btn15 = tk.Button(bahce_frame, text="15", command=lambda: masa_sec(15),
                font=("Helvetica Neue", 18, "normal"), 
                bg="#1A2A1A", fg="black",
                width=6, height=2, relief=tk.FLAT, bd=0,
                highlightthickness=2, highlightbackground="#2A4A2A")
btn15.grid(row=0, column=1, padx=20, pady=15, ipadx=8, ipady=8)
masa_butonlari[15] = btn15

btn16 = tk.Button(bahce_frame, text="16", command=lambda: masa_sec(16),
                font=("Helvetica Neue", 18, "normal"), 
                bg="#1A2A1A", fg="black",
                width=6, height=2, relief=tk.FLAT, bd=0,
                highlightthickness=2, highlightbackground="#2A4A2A")
btn16.grid(row=0, column=2, padx=20, pady=15, ipadx=8, ipady=8)
masa_butonlari[16] = btn16

# ==================== 17. İLK AÇILIŞ ====================
masa_label.pack(side=tk.TOP, fill=tk.X)
masa_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
logo_goster()

# ==================== 18. PROGRAMI ÇALIŞTIR ====================
try:
    root.mainloop()
except KeyboardInterrupt:
    print("\nProgram kapatıldı.")
except Exception as e:
    print(f"Hata oluştu: {e}")
    import traceback
    traceback.print_exc()

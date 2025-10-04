import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
import os
from datetime import datetime, timedelta
from PIL import ImageGrab, Image, ImageTk
import schedule

class ScreenshotApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Screenshot Per")
        self.root.geometry("320x180")
        self.root.attributes('-topmost', True)  # Pencereyi her zaman üstte tut
        self.root.resizable(False, False)  # Boyut değiştirmeyi engelle
        
        # Modern renkler - profesyonel masaüstü uygulaması
        self.colors = {
            'bg': '#1e1e1e',
            'fg': '#ffffff',
            'accent': '#007acc',
            'danger': '#d32f2f',
            'warning': '#f57c00',
            'card': '#2d2d30',
            'gradient1': '#667eea',
            'gradient2': '#764ba2'
        }
        
        # Masaüstü uygulaması için özellikler
        self.root.attributes('-alpha', 0.95)  # Hafif şeffaflık
        self.root.configure(bg=self.colors['bg'])
        
        # Pencereyi ekranın sağ üst köşesine yerleştir
        screen_width = self.root.winfo_screenwidth()
        self.root.geometry(f"320x180+{screen_width-330}+10")
        
        # Değişkenler
        self.is_running = False
        self.screenshot_thread = None
        self.screenshots_taken = 0
        self.start_time = None
        
        # Ekran görüntüsü sıklığı ayarları
        self.frequency_options = {
            "Hızlı (15dk, 30dk, 1sa)": [15, 30, 60],
            "Normal (30dk, 1sa, 2sa)": [30, 60, 120],
            "Yavaş (1sa, 2sa, 4sa)": [60, 120, 240],
            "Özel (5dk, 15dk, 30dk)": [5, 15, 30]
        }
        self.current_frequency = "Normal (30dk, 1sa, 2sa)"
        
        # Logo yükle
        self.load_logo()
        
        # Stil ayarları
        self.setup_styles()
        self.setup_ui()
        
    def load_logo(self):
        """Logo dosyasını yükle"""
        try:
            logo_path = os.path.join(os.path.dirname(__file__), "logo.jpg")
            if os.path.exists(logo_path):
                # Logo resmini yükle ve boyutlandır
                logo_image = Image.open(logo_path)
                logo_image = logo_image.resize((32, 32), Image.Resampling.LANCZOS)
                self.logo_photo = ImageTk.PhotoImage(logo_image)
                
                # Pencere ikonu olarak ayarla
                self.root.iconphoto(True, self.logo_photo)
            else:
                self.logo_photo = None
        except Exception as e:
            print(f"Logo yüklenirken hata: {e}")
            self.logo_photo = None
        
    def setup_styles(self):
        """Modern stil ayarları"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Ana pencere arka planı
        self.root.configure(bg=self.colors['bg'])
        
        # Frame stilleri
        style.configure('Card.TFrame', 
                       background=self.colors['card'],
                       relief='flat',
                       borderwidth=1)
        
        # Buton stilleri - daha kompakt
        style.configure('Accent.TButton',
                       background=self.colors['accent'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       padding=(6, 2))
        
        style.map('Accent.TButton',
                 background=[('active', '#00b894'),
                           ('pressed', '#00a085')])
        
        style.configure('Danger.TButton',
                       background=self.colors['danger'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       padding=(8, 3))
        
        style.map('Danger.TButton',
                 background=[('active', '#ff3742'),
                           ('pressed', '#ff2f3a')])
        
        style.configure('Small.TButton',
                       background=self.colors['card'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       padding=(4, 2))
        
        style.map('Small.TButton',
                 background=[('active', '#636e72'),
                           ('pressed', '#2d3436')])
        
        # Label stilleri - daha kompakt
        style.configure('Title.TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['fg'],
                       font=('Segoe UI', 10, 'bold'))
        
        style.configure('Status.TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['fg'],
                       font=('Segoe UI', 8))
        
        style.configure('Info.TLabel',
                       background=self.colors['bg'],
                       foreground='#b2bec3',
                       font=('Segoe UI', 7))
        
        style.configure('Mini.TLabel',
                       background=self.colors['bg'],
                       foreground='#74b9ff',
                       font=('Segoe UI', 7, 'bold'))
        
    def setup_ui(self):
        # Ana frame - dikey tasarım
        main_frame = ttk.Frame(self.root, style='Card.TFrame', padding="12")
        main_frame.pack(fill='both', expand=True)
        
        # Başlık ve logo
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(pady=(0, 8))
        
        # Logo
        if hasattr(self, 'logo_photo') and self.logo_photo:
            logo_label = ttk.Label(title_frame, image=self.logo_photo, 
                                  background=self.colors['bg'])
            logo_label.pack(side='left', padx=(0, 8))
        
        # Başlık
        title_label = ttk.Label(title_frame, text="Screenshot Per", 
                               style='Title.TLabel')
        title_label.pack(side='left')
        
        # Durum satırı
        status_frame = ttk.Frame(main_frame)
        status_frame.pack(fill='x', pady=(0, 10))
        
        # Durum etiketi
        self.status_label = ttk.Label(status_frame, text="🟢 Hazır", 
                                     style='Status.TLabel')
        self.status_label.pack(side='left')
        
        # Sayı etiketi
        self.count_label = ttk.Label(status_frame, text="0 adet", 
                                    style='Mini.TLabel')
        self.count_label.pack(side='right')
        
        # Ana butonlar - dikey düzen
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill='x', pady=(0, 10))
        
        # Başlat/Durdur butonu
        self.start_button = ttk.Button(button_frame, text="▶️ Başlat", 
                                      style='Accent.TButton',
                                      command=self.toggle_screenshot)
        self.start_button.pack(side='left', padx=(0, 5))
        
        # Manuel ekran görüntüsü butonu
        manual_button = ttk.Button(button_frame, text="📷 Şimdi", 
                                  style='Accent.TButton',
                                  command=self.take_manual_screenshot)
        manual_button.pack(side='left', padx=5)
        
        # Klasör aç butonu
        folder_button = ttk.Button(button_frame, text="📁", 
                                  style='Small.TButton',
                                  command=self.open_screenshot_folder)
        folder_button.pack(side='right', padx=(5, 0))
        
        # Ayarlar butonu
        settings_button = ttk.Button(button_frame, text="⚙️", 
                                    style='Small.TButton',
                                    command=self.open_settings)
        settings_button.pack(side='right')
        
        # İlerleme çubuğu
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(main_frame, 
                                          variable=self.progress_var,
                                          maximum=100,
                                          length=220)
        self.progress_bar.pack(fill='x', pady=(0, 8))
        
        # Bilgi etiketi
        self.info_label = ttk.Label(main_frame, text="", 
                              style='Info.TLabel')
        self.info_label.pack()
        self.update_info_display()
        
    def take_manual_screenshot(self):
        """Manuel ekran görüntüsü al"""
        if self.take_screenshot("Manuel"):
            self.screenshots_taken += 1
            self.update_count_display()
            messagebox.showinfo("Başarılı", "Ekran görüntüsü alındı!")
        
    def open_screenshot_folder(self):
        """Ekran görüntüleri klasörünü aç"""
        folder_path = self.get_folder_path()
        if os.path.exists(folder_path):
            os.startfile(folder_path)
        else:
            messagebox.showwarning("Uyarı", "Klasör bulunamadı!")
            
    def open_settings(self):
        """Ayarlar penceresini aç"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Screenshot Per - Ayarlar")
        settings_window.geometry("300x200")
        settings_window.attributes('-topmost', True)
        settings_window.configure(bg=self.colors['bg'])
        settings_window.resizable(False, False)
        
        # Ana frame
        main_frame = ttk.Frame(settings_window, style='Card.TFrame', padding="15")
        main_frame.pack(fill='both', expand=True)
        
        # Başlık ve logo
        settings_title_frame = ttk.Frame(main_frame)
        settings_title_frame.pack(pady=(0, 15))
        
        # Logo
        if hasattr(self, 'logo_photo') and self.logo_photo:
            settings_logo_label = ttk.Label(settings_title_frame, image=self.logo_photo, 
                                           background=self.colors['bg'])
            settings_logo_label.pack(side='left', padx=(0, 8))
        
        # Başlık
        ttk.Label(settings_title_frame, text="⚙️ Ayarlar", 
                 style='Title.TLabel').pack(side='left')
        
        # Sıklık seçimi
        frequency_frame = ttk.Frame(main_frame)
        frequency_frame.pack(fill='x', pady=(0, 15))
        
        ttk.Label(frequency_frame, text="Ekran Görüntüsü Sıklığı:", 
                 style='Status.TLabel').pack(anchor='w')
        
        self.frequency_var = tk.StringVar(value=self.current_frequency)
        frequency_combo = ttk.Combobox(frequency_frame, 
                                     textvariable=self.frequency_var,
                                     values=list(self.frequency_options.keys()),
                                     state="readonly",
                                     width=25)
        frequency_combo.pack(anchor='w', pady=(5, 0))
        frequency_combo.bind('<<ComboboxSelected>>', self.on_frequency_change)
        
        # Klasör seçimi
        folder_frame = ttk.Frame(main_frame)
        folder_frame.pack(fill='x', pady=(0, 15))
        
        ttk.Label(folder_frame, text="Kayıt Klasörü:", 
                 style='Status.TLabel').pack(anchor='w')
        
        folder_button = ttk.Button(folder_frame, text="📁 Klasör Seç", 
                                  style='Accent.TButton',
                                  command=self.select_custom_folder)
        folder_button.pack(anchor='w', pady=(5, 0))
        
        # Kapat butonu
        close_button = ttk.Button(main_frame, text="✅ Kapat", 
                                 style='Small.TButton',
                                 command=settings_window.destroy)
        close_button.pack(pady=(10, 0))
        
    def on_frequency_change(self, event=None):
        """Sıklık değişikliği"""
        self.current_frequency = self.frequency_var.get()
        self.update_info_display()
        messagebox.showinfo("Bilgi", f"Sıklık değiştirildi: {self.current_frequency}")
        
    def select_custom_folder(self):
        """Özel klasör seç"""
        folder = filedialog.askdirectory(title="Ekran Görüntüleri Klasörünü Seç")
        if folder:
            messagebox.showinfo("Bilgi", f"Klasör seçildi: {folder}")
            
    def update_count_display(self):
        """Ekran görüntüsü sayısını güncelle"""
        self.count_label.config(text=f"{self.screenshots_taken} adet")
        
    def update_progress(self, progress):
        """İlerleme çubuğunu güncelle"""
        self.progress_var.set(progress)
        
    def update_info_display(self):
        """Bilgi etiketini güncelle"""
        times = self.frequency_options[self.current_frequency]
        if times[0] < 60:
            time1 = f"{times[0]}dk"
        else:
            time1 = f"{times[0]//60}sa"
            
        if times[1] < 60:
            time2 = f"{times[1]}dk"
        else:
            time2 = f"{times[1]//60}sa"
            
        if times[2] < 60:
            time3 = f"{times[2]}dk"
        else:
            time3 = f"{times[2]//60}sa"
            
        info_text = f"⏰ Anlık, {time1}, {time2}, {time3} otomatik"
        self.info_label.config(text=info_text)
        
    def get_folder_path(self):
        """Bugünün tarihi ile klasör yolu oluştur"""
        today = datetime.now()
        
        # Türkçe gün adları
        turkish_days = {
            'Monday': 'Pazartesi',
            'Tuesday': 'Salı', 
            'Wednesday': 'Çarşamba',
            'Thursday': 'Perşembe',
            'Friday': 'Cuma',
            'Saturday': 'Cumartesi',
            'Sunday': 'Pazar'
        }
        
        day_name = turkish_days.get(today.strftime('%A'), today.strftime('%A'))
        folder_name = today.strftime("%d.%m.%Y") + " " + day_name  # DD.MM.YYYY GünAdı formatında
        
        # Masaüstü yolu al
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        main_folder = os.path.join(desktop_path, "Periyodik Ekran Görüntüleri")
        
        if not os.path.exists(main_folder):
            os.makedirs(main_folder)
            
        full_path = os.path.join(main_folder, folder_name)
        if not os.path.exists(full_path):
            os.makedirs(full_path)
            
        return full_path
        
    def take_screenshot(self, description=""):
        """Ekran görüntüsü al ve kaydet"""
        try:
            # Ekran görüntüsünü al
            screenshot = ImageGrab.grab()
            
            # Dosya adı oluştur (ss_HH.MM.SS formatında)
            now = datetime.now()
            if description:
                filename = f"ss_{now.strftime('%H.%M.%S')}_{description}.png"
            else:
                filename = f"ss_{now.strftime('%H.%M.%S')}.png"
            
            # Klasör yolu
            folder_path = self.get_folder_path()
            file_path = os.path.join(folder_path, filename)
            
            # Kaydet
            screenshot.save(file_path)
            
            print(f"Ekran görüntüsü kaydedildi: {file_path}")
            return True
            
        except Exception as e:
            print(f"Ekran görüntüsü alınırken hata: {e}")
            messagebox.showerror("Hata", f"Ekran görüntüsü alınamadı: {e}")
            return False
            
    def start_screenshot_sequence(self):
        """Ekran görüntüsü alma sırasını başlat"""
        if self.is_running:
            return
            
        self.is_running = True
        self.start_time = datetime.now()
        self.screenshots_taken = 0
        
        # UI güncellemeleri
        self.start_button.config(text="⏸️ Durdur")
        self.status_label.config(text="🟡 Çalışıyor")
        self.update_progress(0)
        
        # Anlık ekran görüntüsü
        if self.take_screenshot("Anlık"):
            self.screenshots_taken += 1
            self.update_count_display()
        
        # Dinamik zamanlama
        times = self.frequency_options[self.current_frequency]
        
        # İkinci çekim
        def take_second_screenshot():
            time.sleep(times[0] * 60)  # İlk zaman
            if self.is_running:
                if self.take_screenshot(f"{times[0]}dk"):
                    self.screenshots_taken += 1
                    self.update_count_display()
                
        # Üçüncü çekim
        def take_third_screenshot():
            time.sleep(times[1] * 60)  # İkinci zaman
            if self.is_running:
                if self.take_screenshot(f"{times[1]}dk"):
                    self.screenshots_taken += 1
                    self.update_count_display()
                
        # Dördüncü çekim
        def take_fourth_screenshot():
            time.sleep(times[2] * 60)  # Üçüncü zaman
            if self.is_running:
                if self.take_screenshot(f"{times[2]}dk"):
                    self.screenshots_taken += 1
                    self.update_count_display()
                
        # Thread'leri başlat
        threading.Thread(target=take_second_screenshot, daemon=True).start()
        threading.Thread(target=take_third_screenshot, daemon=True).start()
        threading.Thread(target=take_fourth_screenshot, daemon=True).start()
        
        # Durum güncelleme thread'i
        def update_status():
            while self.is_running:
                elapsed = datetime.now() - self.start_time
                elapsed_minutes = int(elapsed.total_seconds() / 60)
                
                # İlerleme hesapla (son zaman = %100)
                max_time = max(times)
                progress = min((elapsed_minutes / max_time) * 100, 100)
                self.update_progress(progress)
                
                # Dinamik durum güncelleme
                if elapsed_minutes < times[0]:
                    remaining = times[0] - elapsed_minutes
                    if times[0] < 60:
                        self.status_label.config(text=f"🟡 {times[0]}dk:{remaining}")
                    else:
                        self.status_label.config(text=f"🟡 {times[0]//60}sa:{remaining}")
                elif elapsed_minutes < times[1]:
                    remaining = times[1] - elapsed_minutes
                    if times[1] < 60:
                        self.status_label.config(text=f"🟡 {times[1]}dk:{remaining}")
                    else:
                        self.status_label.config(text=f"🟡 {times[1]//60}sa:{remaining}")
                elif elapsed_minutes < times[2]:
                    remaining = times[2] - elapsed_minutes
                    if times[2] < 60:
                        self.status_label.config(text=f"🟡 {times[2]}dk:{remaining}")
                    else:
                        self.status_label.config(text=f"🟡 {times[2]//60}sa:{remaining}")
                else:
                    self.status_label.config(text=f"🟢 Tamam")
                    
                time.sleep(60)  # Her dakika güncelle
                
        threading.Thread(target=update_status, daemon=True).start()
        
    def stop_screenshot_sequence(self):
        """Ekran görüntüsü alma sırasını durdur"""
        self.is_running = False
        self.start_button.config(text="▶️ Başlat")
        self.status_label.config(text="🔴 Durdur")
        self.update_progress(0)
        
    def toggle_screenshot(self):
        """Başlat/Durdur butonunun işlevi"""
        if not self.is_running:
            self.start_screenshot_sequence()
        else:
            self.stop_screenshot_sequence()
            
    def run(self):
        """Uygulamayı çalıştır"""
        self.root.mainloop()

if __name__ == "__main__":
    app = ScreenshotApp()
    app.run()

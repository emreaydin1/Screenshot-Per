@echo off
echo ========================================
echo    Screenshot Per - Kaldırma Scripti
echo ========================================
echo.

echo [1/3] Çalışan uygulamalar kapatılıyor...
taskkill /f /im ScreenshotPer.exe 2>nul
echo Uygulama kapatıldı.

echo.
echo [2/3] Masaüstü kısayolu siliniyor...
del "%USERPROFILE%\Desktop\Screenshot Per.lnk" 2>nul
echo Masaüstü kısayolu silindi.

echo.
echo [3/3] Program dosyaları siliniyor...
rmdir /s /q "C:\Program Files\ScreenshotPer" 2>nul
echo Program dosyaları silindi.

echo.
echo ========================================
echo    Kaldırma Tamamlandı!
echo ========================================
echo.
echo Screenshot Per başarıyla kaldırıldı.
echo.
echo Not: Ekran görüntüleri Masaüstü/Periyodik Ekran Görüntüleri 
echo      klasöründe korunmuştur.
echo.
pause

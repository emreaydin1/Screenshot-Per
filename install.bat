@echo off
echo ========================================
echo    Screenshot Per - Kurulum Scripti
echo ========================================
echo.

echo [1/3] Kurulum dizini kontrol ediliyor...
if not exist "C:\Program Files\ScreenshotPer" (
    mkdir "C:\Program Files\ScreenshotPer"
    echo Kurulum dizini oluşturuldu.
) else (
    echo Kurulum dizini zaten mevcut.
)

echo.
echo [2/3] Dosyalar kopyalanıyor...
copy "dist\ScreenshotPer.exe" "C:\Program Files\ScreenshotPer\"
copy "logo.jpg" "C:\Program Files\ScreenshotPer\"

echo.
echo [3/3] Masaüstü kısayolu oluşturuluyor...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\Screenshot Per.lnk'); $Shortcut.TargetPath = 'C:\Program Files\ScreenshotPer\ScreenshotPer.exe'; $Shortcut.WorkingDirectory = 'C:\Program Files\ScreenshotPer'; $Shortcut.IconLocation = 'C:\Program Files\ScreenshotPer\logo.jpg'; $Shortcut.Description = 'Screenshot Per - Periyodik Ekran Görüntüsü Alma Uygulaması'; $Shortcut.Save()"

echo.
echo ========================================
echo    Kurulum Tamamlandı!
echo ========================================
echo.
echo Screenshot Per başarıyla kuruldu.
echo Masaüstünde "Screenshot Per" kısayolu oluşturuldu.
echo.
echo Uygulamayı çalıştırmak için masaüstündeki kısayola çift tıklayın.
echo.
pause

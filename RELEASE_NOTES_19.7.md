# BuildingManager v19.7 | نسخه 19.7

## فارسی
- خروجی PDF اکنون از همان خانواده فونتی استفاده می‌کند که رابط اصلی برنامه با `self.font_family` انتخاب کرده است.
- فایل واقعی فونت نصب‌شده در سیستم شناسایی و داخل PDF جاسازی می‌شود.
- وابستگی اجباری به فایل جداگانه `Vazirmatn.ttf` حذف شد.
- در صورت نبود فایل قابل استفاده برای همان خانواده فونت، پیام خطا نام فونت انتخاب‌شده را مشخص می‌کند.

## English
- PDF exports now use the same font family selected by the main UI through `self.font_family`.
- The matching installed font file is resolved and embedded into generated PDFs.
- The separate mandatory `Vazirmatn.ttf` file requirement has been removed.
- If the selected family has no usable font file, the error message identifies that family.

## دریافت و نصب | Download and install
پس از موفقیت ساخت خودکار، فایل `BuildingManager_Setup.exe` در بخش Assets همین انتشار قرار می‌گیرد.

After the automated build succeeds, `BuildingManager_Setup.exe` will be available in this release's Assets.

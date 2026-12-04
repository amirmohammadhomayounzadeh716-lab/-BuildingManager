# BuildingManager v19

## فارسی

### قابلیت‌ها و اصلاحات
- اضافه‌شدن پنجره مستقل «هوش مصنوعی» با رابط گفت‌وگوی جداگانه.
- نمایش دکمه هوش مصنوعی فقط در صورت فعال‌بودن قابلیت در تنظیمات.
- ذخیره تاریخچه گفت‌وگوها و پیام‌ها در پایگاه داده محلی SQLite.
- پشتیبانی از سرویس‌های API و مدل‌های محلی سازگار با API استاندارد OpenAI.
- هماهنگی رابط دستیار با حالت روشن و تاریک و ترجمه‌های چندزبانه.
- حفظ اصلاحات نسخه 18.9 در ترجمه‌ها و مدیریت خطا.

### اعتبارسنجی
- کامپایل تمام ماژول‌های Python.
- آزمون‌های اصلی تاریخ، مبلغ، مهاجرت و ترجمه.
- آزمون‌های واحد سرویس هوش مصنوعی.
- ساخت برنامه با PyInstaller و نصب‌کننده ویندوز با Inno Setup.

### دریافت و نصب
فایل `BuildingManager_Setup.exe` را از بخش Assets همین انتشار دریافت کنید. اطلاعات قبلی کاربر در مسیر محلی خود حفظ می‌شود.

---

## English

### Features and fixes
- Added a separate AI assistant window with a dedicated chat interface.
- The AI button is shown only when the feature is enabled in settings.
- Chat conversations and messages are stored locally in SQLite.
- Supports API services and OpenAI-compatible local models.
- Improved light/dark appearance and multilingual translations.
- Includes the translation and error-handling fixes from version 18.9.

### Validation
- Compile all Python modules.
- Core date, money, migration, and translation smoke tests.
- AI provider unit tests.
- PyInstaller application build and Inno Setup Windows installer build.

### Download and install
Download `BuildingManager_Setup.exe` from the Assets section of this release. Existing local user data is preserved.

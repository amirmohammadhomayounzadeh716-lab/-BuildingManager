# BuildingManager v18.9

## فارسی

### اصلاحات
- رفع خطای نحوی در جدول ترجمه‌ها که مانع اجرای برنامه و ساخت نسخه ویندوز می‌شد.
- نگه‌داشتن تمام متن‌های راهنما و پیام‌های خطا در جدول ترجمه چندزبانه.
- حفظ اصلاحات ترجمه و مدیریت خطا که در نسخه قبلی اضافه شده بودند.

### اعتبارسنجی
- کامپایل تمام ماژول‌های Python موفق بود.
- آزمون‌های اصلی و بررسی جدول ترجمه موفق بودند.
- ساخت پوشه برنامه با PyInstaller موفق بود.
- ساخت نصب‌کننده ویندوز با Inno Setup موفق بود.

### دریافت و نصب
فایل `BuildingManager_Setup.exe` را از بخش Assets همین انتشار دریافت کنید. اطلاعات کاربر در مسیر محلی قبلی حفظ می‌شود.

---

## English

### Fixes
- Fixed a Python syntax error in the translation table that blocked application startup and Windows packaging.
- Kept all newly added help text and error messages inside the multilingual translation table.
- Preserved the translation and error-handling improvements introduced in the previous release.

### Validation
- Python module compilation passed.
- Core smoke tests and translation-table validation passed.
- PyInstaller application build passed.
- Inno Setup Windows installer build passed.

### Download and install
Download `BuildingManager_Setup.exe` from this release's Assets section. Existing user data remains in its previous local data directory.

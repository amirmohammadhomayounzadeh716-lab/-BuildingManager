# BuildingManager v19.3

## فارسی

### میانبرهای صفحه‌کلید
- افزودن سیستم مرکزی و قابل تنظیم میانبرهای صفحه‌کلید با یک میانبر برای هر عملیات.
- امکان تغییر یا غیرفعال‌کردن میانبرها از تنظیمات و ذخیره در SQLite.
- جلوگیری از اجرای میانبرهای نامرتبط با صفحه، پنجره یا کنترل دارای فوکوس.
- تشخیص و جلوگیری از تخصیص یک ترکیب کلید به چند عملیات.
- حفظ عملکرد کپی، برش، پیست و انتخاب متن و افزودن کپی ردیف انتخاب‌شده در جدول.
- افزودن میانبرهای ناوبری، جست‌وجو، تازه‌سازی، خروجی‌ها و عملیات اصلی واحدها، پرداخت‌ها، هزینه‌ها و درآمدها.

### اعتبارسنجی
- افزودن آزمون‌های واحد برای تبدیل، ذخیره، بارگذاری و تشخیص تداخل میانبرها.

---

## English

### Keyboard shortcuts
- Added a centralized, configurable keyboard shortcut system with one shortcut per action.
- Shortcuts can be changed or disabled in Settings and are persisted in SQLite.
- Shortcuts run only when relevant to the active page, window, and focused control.
- Duplicate shortcut assignments are detected and rejected.
- Preserved copy, cut, paste, and text selection; added copying the selected table row.
- Added navigation, search, refresh, export, and common unit/payment/expense/income actions.

### Validation
- Added unit tests for shortcut normalization, conversion, persistence, and conflict detection.

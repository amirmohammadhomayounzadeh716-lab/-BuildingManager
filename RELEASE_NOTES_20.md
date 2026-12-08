# BuildingManager v20

## فارسی

### میانبرهای صفحه‌کلید
- اضافه‌شدن مدیریت مرکزی و هوشمند میانبرهای صفحه‌کلید.
- تعریف یک میانبر پیش‌فرض و رایج برای هر عملیات.
- امکان تغییر یا غیرفعال‌کردن میانبر هر عملیات از بخش «کلیدهای میانبر» در تنظیمات.
- تشخیص تداخل میانبرها و جلوگیری از اختصاص یک کلید به چند عملیات.
- امکان بازگردانی همه میانبرها به مقادیر پیش‌فرض.
- اضافه‌شدن میانبرهای ناوبری، جست‌وجو، تازه‌سازی، افزودن، ویرایش، حذف، بازکردن، گزارش PDF و خروجی Excel.
- پشتیبانی از کپی، برش، چسباندن و انتخاب همه؛ اجرای این عملیات فقط در کنترل‌هایی که واقعاً از آن پشتیبانی می‌کنند.
- امکان کپی ردیف انتخاب‌شده از جدول‌ها.
- جلوگیری از بلعیده‌شدن کلیدها در کنترل‌هایی که میانبر مربوطه در آن‌ها کاربرد ندارد.

### اعتبارسنجی
- افزودن آزمون‌های تعریف میانبرها، یکتایی کلیدهای پیش‌فرض و نرمال‌سازی ترکیب کلیدها.
- بدون افزودن وابستگی خارجی.

---

## English

### Keyboard shortcuts
- Added a centralized, context-aware keyboard shortcut manager.
- Each action has one common default shortcut.
- Shortcuts can be reassigned or disabled from Settings.
- Duplicate shortcut assignments are detected and rejected.
- All shortcuts can be restored to their defaults.
- Added navigation, search, refresh, add, edit, delete, open, PDF, Excel, and month-navigation shortcuts.
- Clipboard actions (copy, cut, paste, select all) are configurable and only run on compatible controls.
- Added copying the selected data-table row.
- Unsupported shortcuts are not swallowed by unrelated controls.

### Validation
- Added tests for shortcut definitions, uniqueness, and normalization.
- No external dependencies added.

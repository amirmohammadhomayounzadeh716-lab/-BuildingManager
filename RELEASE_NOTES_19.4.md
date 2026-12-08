# BuildingManager 19.4

## فارسی

### دستیار هوش مصنوعی
- افزودن اتصال اختصاصی برای Anthropic و Gemini و پشتیبانی از OpenAI و APIهای سازگار با OpenAI، از جمله OpenRouter، DeepSeek و Groq.
- امکان مکالمه با میکروفون و تبدیل گفتار به متن.
- پخش صوتی پاسخ‌های دستیار با سرویس صوتی مستقل و کلید API جداگانه.
- افزودن حافظه بلندمدت اختیاری و قابل ویرایش؛ فقط در صورت فعال‌سازی برای مدل ارسال می‌شود.
- افزودن میانبرهای قابل تنظیم برای ارسال پیام، گفت‌وگوی جدید، تمرکز کادر پیام، توقف، ضبط میکروفون و پخش پاسخ.
- حفظ عامل اجرایی و تأیید کاربر پیش از اجرای عملیات تغییردهنده.
- پاسخ‌گویی طبیعی متنی در کنار قالب عملیاتی عامل.

### نکات راه‌اندازی
- برای چت، ارائه‌دهنده، نشانی سرویس، مدل و کلید API را در تنظیمات وارد کنید.
- برای صدا، سرویس صوتی سازگار با OpenAI را جداگانه تنظیم کنید و کلید صوتی مستقل وارد کنید.
- برای استفاده از حافظه بلندمدت، آن را در تنظیمات فعال و یادداشت‌های موردنظر را وارد کنید.
- صدای ورودی و خروجی به میکروفون/بلندگو و مجوز دسترسی سیستم نیاز دارد.

## English

### AI assistant
- Added dedicated Anthropic and Gemini adapters, plus OpenAI-compatible support for OpenAI, OpenRouter, DeepSeek and Groq.
- Added microphone recording and speech-to-text input.
- Added spoken assistant responses through a separately configured speech service and separate API credential.
- Added optional, editable long-term memory that is sent to the model only when enabled.
- Added configurable shortcuts for sending, new chat, input focus, stopping, microphone recording and reading the latest answer.
- Preserved the allow-listed agent and user approval before write operations.
- Enabled natural text conversation alongside structured agent actions.

### Setup
- Configure the chat provider, endpoint, model and API key in Settings.
- Configure a separate OpenAI-compatible speech endpoint and speech API key for voice features.
- Enable and edit long-term memory in Settings if desired.
- Voice input/output requires an available microphone/speaker and OS permissions.

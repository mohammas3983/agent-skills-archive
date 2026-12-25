# راهنمای نصب اسکیل‌ها در ابزارهای مختلف

این فایل را برای همکار/دریافت‌کننده بنویسید. پوشه `skills\<نام اسکیل>` را کامل (نه فقط `SKILL.md`) کپی کنید؛ چون بعضی اسکیل‌ها `scripts/`، `references/` یا `assets/` دارند.

> **نکته مهم درباره نام پوشه:** بعضی ابزارها (مثل VS Code/Copilot و Antigravity) انتظار دارند نام پوشه دقیقاً همان `name` داخل frontmatter فایل `SKILL.md` باشد (حروف کوچک انگلیسی، عدد و خط تیره). اگر اسکیل انتخابی شما پسوند `--hash` دارد، بعد از کپی نام پوشه را به `name` اصلی داخل `SKILL.md` تغییر دهید و نسخه قبلی هم‌نام را غیرفعال/حذف کنید.

## جدول مسیرهای رایج

| ابزار | سطح شخصی (همه پروژه‌ها) | سطح پروژه | توضیح |
|---|---|---|---|
| **Claude Code / Claude CLI** | `%USERPROFILE%\.claude\skills\<skill>` | `<repo>\.claude\skills\<skill>` | پوشه‌های اسکیل در این سیستم هم اینجا بودند |
| **OpenAI Codex (CLI/IDE/App)** | `%USERPROFILE%\.codex\skills\<skill>` و استاندارد باز `%USERPROFILE%\.agents\skills\<skill>` | `<repo>\.agents\skills\<skill>` | Codex در VS Code همچنین `.github\skills` را می‌خواند |
| **Antigravity (App/CLI/IDE) / Gemini** | `%USERPROFILE%\.gemini\config\skills\<skill>` یا `%USERPROFILE%\.agents\skills\<skill>` | `<repo>\.agents\skills\<skill>` (قدیمی: `.agent\skills`) | طبق مستندات Antigravity؛ پلاگین‌ها در `.gemini\config\plugins` بودند |
| **VS Code + GitHub Copilot** | `%USERPROFILE%\.copilot\skills\<skill>` | `<repo>\.github\skills\<skill>` | Copilot همچنین `.claude\skills` و `.agents\skills` را می‌خواند |
| **CC Switch** | `%USERPROFILE%\.cc-switch\skills\<skill>` | — | در این سیستم ۱۳ اسکیل اینجا بود |
| **Chat On Steroids** | `%APPDATA%\chat-on-steroids\skills\<skill>` | — | ۲۶ نمونه در این سیستم دیده شد |
| **LM Studio** | `%USERPROFILE%\.lmstudio\skills\<skill>` | — | در این سیستم پوشه خالی بود؛ اسکیل‌های داخلی bionic در آرشیو هست |
| **Claude Desktop** | مسیر اختصاصی SKILL.md در این سیستم پیدا نشد | — | اگر نسخه شما بخش Skills/Plugins دارد، از همان بخش نصب/وارد کنید یا از Claude Code استفاده کنید |
| **ChatGPT دسکتاپ/موبایل** | اسکیل محلی SKILL.md در این سیستم پیدا نشد | — | فقط فایل‌های runtime در `AppData\Local\OpenAI\Codex\runtimes` دیده شد؛ ChatGPT اسکیل محلی را از این نوع پوشه نمی‌خواند |
| **سایر ابزارها (Cursor/Windsurf/OpenCode و...)** | `<repo>\.agents\skills`، `<repo>\.claude\skills` یا مسیر رسمی همان ابزار | طبق مستندات ابزار | استاندارد Agent Skills در حال فراگیرشدن است؛ مسیر رسمی نسخه خود را چک کنید |

## نمونه دستور نصب (PowerShell)

مثال برای Claude Code:

```powershell
$archive = "C:\Users\irans\OneDrive\Desktop\skills\skills"
$name    = "frontend-design"   # نام پوشه داخل آرشیو
$src     = Join-Path $archive $name
$dstRoot = Join-Path $env:USERPROFILE ".claude\skills"
New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
Copy-Item -Recurse -Force $src (Join-Path $dstRoot (Split-Path $src -Leaf))
```

برای Codex:

```powershell
$dstRoot = Join-Path $env:USERPROFILE ".codex\skills"
New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
Copy-Item -Recurse -Force $src (Join-Path $dstRoot (Split-Path $src -Leaf))
```

برای نصب در یک پروژه (مثلاً Copilot):

```powershell
$dstRoot = Join-Path "D:\MyProject" ".github\skills"
New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
Copy-Item -Recurse -Force $src (Join-Path $dstRoot (Split-Path $src -Leaf))
```

## چک‌لیست بعد از نصب

1. یک چت/سشن **جدید** باز کنید (اسکیل‌ها معمولاً هنگام شروع سشن یا بارگذاری مجدد خوانده می‌شوند).
2. در کادر پیام `/` را تایپ کنید و ببینید نام اسکیل در لیست می‌آید یا نه.
3. اگر ابزار پشتیبانی می‌کند، در صفحه Skills/Customizations وضعیت Active بودن را ببینید.
4. یک درخواست کوچک مرتبط با توضیح اسکیل بدهید و بررسی کنید که دستورالعمل‌های آن اعمال شود.
5. اگر اسکیل دارای `scripts/` است و خطای پایتون/نود گرفت، وابستگی‌های آن را طبق خود اسکیل نصب کنید. برخی اسکیل‌ها عمداً فقط راهنما هستند و اسکریپت اجرا نمی‌کنند.

## فعال‌کردن نسخه‌های جایگزین (`--hash`)

اگر برای یک نام چند نسخه دارید:
- نسخه بدون پسوند = اولویت‌دارترین نسخه کپی‌شده.
- نسخه‌های `name--abcd123456` = نسخه‌های متفاوت (قدیمی/پلاگین/بکاپ/کش‌شده).
- برای استفاده از یک نسخه جایگزین: پوشه فعلی `name` را حذف/تغییرنام دهید و پوشه جایگزین را کپی کنید و نامش را به `name` تغییر دهید.

## امنیت

- فایل‌های حساس (`.env`, `*.pem`, `*.key`, `credentials.json`, ...) کپی نشده‌اند؛ اما ممکن است اسکیل‌ها شامل اسکریپت یا دستورات شل باشند.
- قبل از نصب/اجرای اسکیل از یک منبع ناشناس، `SKILL.md` و پوشه `scripts/` را بخوانید.
- فایل‌های این آرشیو فقط برای مطالعه و استفاده روی سیستم خودتان/تیم است؛ لایسنس هر اسکیل متعلق به سازنده اصلی است.

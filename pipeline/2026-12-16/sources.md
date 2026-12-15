# مصادر دفعة 2026-12-16 (موظف التحقق)

تاريخ الوصول لكل الروابط: 2026-12-15. كل رابط هنا انفتح فعلاً وانقرأ محتواه.

## clip1: خلل بلوتوث بعد تحديث ديسمبر (مرفوض)

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| تحديث ويندوز الأمني 8 ديسمبر (KB5135566) سبب خلل في Bluetooth Hands-Free | مؤكد | Microsoft Release Health 26H2: https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-26h2 | 2026-12-15 | Originating update: OS Build 26300.10248 KB5135566 2026-12-08 |
| تحديث 11 ديسمبر (KB5143899) يصلحه | مؤكد | نفس الصفحة (Resolved KB5143899، 2026-12-11) + Microsoft Support KB5143899: https://support.microsoft.com/help/5143899 | 2026-12-15 | Out-of-band، "downloads and installs automatically from Windows Update" |
| "سماعتك البلوتوث وقفت مكالماتها" (الخلل في سماعات الرأس) | خطأ، يناقض المصدر الرسمي | Microsoft Support KB5135566: https://support.microsoft.com/help/5135566 + KB5143899 | 2026-12-15 | مايكروسوفت: الخلل في دور HFP-HF (الكمبيوتر يتصل بـ **جوال** للمكالمات مثل Phone Link)، و"Bluetooth audio devices like speakers and headphones are not impacted" |
| "مايك السماعة يختفي من الإعدادات" | ما ثبت | الصفحة الرسمية الحالية تقول بس "hands-free audio endpoints might be missing or unavailable" | 2026-12-15 | جملة "speaker and microphone endpoints" موجودة بس في اقتباس BleepingComputer، ومو موجودة في نص مايكروسوفت الحالي: https://www.bleepingcomputer.com/news/microsoft/microsoft-releases-emergency-fix-for-windows-bluetooth-issues/ |
| "الأغاني والألعاب عادي، الصوت العادي ما يتأثر" | جزئي | Release Health 26H2 | 2026-12-15 | النص الرسمي يقول السبيكرات والهيدفونات ما تتأثر أصلاً، وهذا يناقض فكرة المقطع |
| Settings > Windows Update > Check for updates | مؤكد | Release Health 26H2 (نفس الصفحة) | 2026-12-15 | |
| تغطية ثانوية | مرجع | HelpDeskGeek: https://helpdeskgeek.com/kb5143899-windows-11-bluetooth-calling-fix/ ، Trendblog: https://trendblog.net/windows-11-bluetooth-headset-calls-not-working-after-kb5135566-how-to-fix-it/ | 2026-12-15 | HelpDeskGeek يأكد إن الخلل في مكالمات الجوال عبر Phone Link وإن الهيدفونات ما تتأثر. Trendblog يصيغه كمشكلة سماعات، وهذا يخالف نص مايكروسوفت |

## clip2: ويندوز 11 الجاي وLegacy BIOS (معتمد)

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| النسخة الجاية من ويندوز 11 تدعم UEFI بس، وأجهزة Legacy BIOS ما تقدر تنزّلها | مؤكد | Microsoft Support KB5142933 "Legacy BIOS boot support removal from future Windows releases": https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/12/kb5143468-legacy-bios-boot-support-removal-from-future-windows-releases | 2026-12-15 | Original publish date: December 12, 2026. رقم KB في الصفحة 5142933 (الرابط فيه 5143468) |
| البداية بنسخ Insider من يناير 2027 | مؤكد | نفس الصفحة (Timeline) + Windows Insider Blog: https://blogs.windows.com/windows-insider/2026/12/14/announcing-new-builds-for-11-december-2026/ | 2026-12-15 | المدونة: "Starting in early January 2027, Windows Insider Preview builds will support only UEFI firmware" |
| ويندوزك الحالي يكمل، وما ينمسح شي | مؤكد | صفحة KB5142933 | 2026-12-15 | "Existing Windows releases are not affected" و"No data is removed from any device" |
| Win + R ← msinfo32 ← System Summary ← BIOS Mode، Legacy متأثر وUEFI لا | مؤكد | صفحة KB5142933 (Check whether you are affected) + مدونة Insider | 2026-12-15 | |
| لا تغيّر البايوس على طول، انتظر الأداة الرسمية | مؤكد | صفحة KB5142933 | 2026-12-15 | "Microsoft plans to publish additional tooling and guidance"، و"Until then, check with your device manufacturer" |
| MBR2GPT (مرجع للتحذير، مو في النص) | مرجع | Microsoft Learn MBR2GPT: https://learn.microsoft.com/en-us/windows/deployment/mbr-to-gpt | 2026-12-15 | بعد التحويل "the disk can only be booted in GPT mode" ولازم يتغير الفيرموير لـ UEFI. ما أضفنا جملة "ما يقلع" لأن الصفحة ما تقولها حرفياً للحالة العكسية، والتحذير الحالي (لا تغيّر البايوس) كافي |
| تجاوز المتطلبات | غير موجود في السكربت | | | صفحة مايكروسوفت نفسها تقول ما فيه طريقة مدعومة. ما ينذكر |

## clip3: RTX 5070 ولا RX 9070 في الراي تريسنق (معتمد)

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| وقت الإطلاق RTX 5070 أسرع 9.9% على 1080p و8.7% على 1440p بالراي تريسنق (PCGH)، في الصوت "بين 8 و10 بالمية" | مؤكد | VideoCardz (ينقل PCGH و3DCenter): https://videocardz.com/newz/radeon-rx-9070-catches-up-with-rtx-5070-in-ray-tracing-after-21-months + Club386: https://www.club386.com/new-data-suggests-amd-rx-9070-matches-nvidia-rtx-5070-ray-tracing-performance/ | 2026-12-15 | 3DCenter رجّع 403 (WebFetch وfetch_page). صفحة PCGH للإطلاق: https://www.pcgameshardware.de/Radeon-RX-9070-XT-Grafikkarte-281023/Tests/Preis-Test-kaufen-Release-Specs-Benchmark-1467270/4/ تأكد إن GeForce المقابلة كانت أسرع وإن المؤشر 15 لعبة، والأرقام نفسها في الرسوم |
| الإطلاق مارس 2025 | مؤكد | Tom's Hardware: https://www.tomshardware.com/pc-components/gpus/amd-rdna4-rx-9000-series-gpus-specifications-pricing-release-date | 2026-12-15 | RX 9070 بـ $549 ونزل 6 مارس 2025. Club386 كتب "March 2026" غلط، وNoobFeed وVideoCardz يقولون مارس 2025. التاريخ مو منطوق في المقطع |
| اختبارات نوفمبر 2026 على 15 لعبة | مؤكد | VideoCardz + NoobFeed: https://www.noobfeed.com/hardware/amd-radeon-rx-9070-closes-rtx-5070-ray-tracing-gap | 2026-12-15 | |
| 1080p: NVIDIA متقدمة 1.1% | مؤكد | VideoCardz + NoobFeed | 2026-12-15 | |
| 1440p: RX 9070 أسرع 1.4% | مؤكد | VideoCardz + NoobFeed | 2026-12-15 | AMD فازت في 8 من 15 (مو منطوق) |
| السبب مو التعريفات بس | مصحّح | VideoCardz + NoobFeed | 2026-12-15 | المصادر: الفرق من اختيار ألعاب جديد + تحديثات الألعاب + التعريفات. كان "الألعاب نفسها تحدّثت" وصار "الألعاب تحدّثت وقائمة الاختبار تغيّرت" |
| تفوق NVIDIA في path tracing الثقيل | مصحّح (الصياغة) | Tom's Hardware Face Off (29 مايو 2025): https://www.tomshardware.com/pc-components/gpus/nvidia-rtx-5070-vs-amd-rx-9070-face-off + TechSpot: https://www.techspot.com/review/3130-geforce-rtx-5070-ti-vs-radeon-rx-9070-xt/ + PCGH Pathtracing: https://www.pcgameshardware.de/Radeon-RX-9070-XT-Grafikkarte-281023/Tests/Preis-Test-kaufen-Release-Specs-Benchmark-1467270/5/ | 2026-12-15 | ما لقيت اختبار path tracing لـ RX 9070 ضد RTX 5070 من نوفمبر 2026، فـ "لسا أقوى" صارت "المراجعات تعطي NVIDIA فرق كبير" |
| NVIDIA عندها DLSS | مؤكد | NVIDIA RTX 5070 Family: https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5070-family/ | 2026-12-15 | DLSS 4 |
| RTX 5070 = 12GB | مؤكد | NVIDIA (نفس الصفحة) | 2026-12-15 | 12 GB GDDR7 |
| RX 9070 = 16GB | مؤكد | AMD: https://www.amd.com/en/products/graphics/desktops/radeon/9000-series/amd-radeon-rx-9070.html | 2026-12-15 | 16 GB GDDR6 |
| الحكم (1440p والسعر متقارب ← RX 9070، path tracing/DLSS ← RTX 5070) | رأي مبني على الأرقام | المصادر فوق | 2026-12-15 | مشروط بالسعر، وما فيه أسعار منطوقة |

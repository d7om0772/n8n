# المصادر: دفعة 2026-12-25

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-24. كل رابط هنا انفتح وانقرأ محتواه في هذا التشغيل بـ `scripts/fetch_page.py`.
ما انفتح (403) وما انكتب كمصدر: صفحة إصدارات PowerToys على GitHub، ومقارن أسعار ComputerBase، وGeizhals.

## clip1 | مين ماسك الفولدر؟ (17:00، explore): معتمد بعد تعديل

المصادر:
- **[MS-FL]** Microsoft Learn: File Locksmith utility (آخر تحديث 2026-10-21)
  https://learn.microsoft.com/en-us/windows/powertoys/file-locksmith
- **[MS-PT]** Microsoft Learn: Install PowerToys
  https://learn.microsoft.com/en-us/windows/powertoys/install
- **[PT-DEV]** PowerToys Dev Docs: File Locksmith
  https://microsoft.github.io/PowerToys/modules/filelocksmith/
- **[PT-CODE]** كود PowerToys الرسمي (الفرع main): قائمة ويندوز 11، والإعداد الافتراضي
  https://raw.githubusercontent.com/microsoft/PowerToys/main/src/modules/FileLocksmith/FileLocksmithContextMenu/dllmain.cpp
  https://raw.githubusercontent.com/microsoft/PowerToys/main/src/modules/FileLocksmith/FileLocksmithLib/Settings.h
- **[MS-10147]** Microsoft Learn: Insider Experimental Preview Build 26340.10147 (2026-12-04)
  https://learn.microsoft.com/en-us/windows-insider/release-notes/experimental/preview-build-26340-10147
- **[WL-F]** Windows Latest (2026-12-07)
  https://www.windowslatest.com/2026/12/07/every-time-file-explorer-refused-to-delete-a-folder-because-it-was-open-in-another-program-you-had-to-guess-which-one-or-reboot-and-windows-11-will-soon-name-the-app/
- **[TS-F]** TechSpot (ديسمبر 2026)
  https://www.techspot.com/news/114858-windows-11-finally-tell-you-which-app-blocking.html

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ويندوز يقول مفتوح في برنامج ثاني ويسكت | مصحّح | [WL-F] + [TS-F] | 2026-12-24 | أضفنا "أحياناً": "it doesn't always identify the app responsible". أحياناً ويندوز يذكر الاسم |
| File Locksmith أداة من مايكروسوفت داخل PowerToys وتكشف البرنامج | مؤكد | [MS-FL] | 2026-12-24 | "helps you identify which processes are using specific files or directories"، وتفحص اللي داخل الفولدر |
| لازم تتأكد إنه شغال | مؤكد | [MS-FL] + [TS-F] | 2026-12-24 | "open PowerToys and turn on the Enable File Locksmith toggle" |
| المسار بالكليك اليمين | مصحّح | [MS-FL] + [PT-DEV] + [PT-CODE] | 2026-12-24 | Learn تقول Show more options. والكود الحالي يحطه في القائمة الأولى على ويندوز 11، وخيار القائمة الموسعة فقط مطفي افتراضياً. النص صار يغطي الحالتين |
| الاسم Unlock with File Locksmith | مؤكد | [MS-FL] + [PT-DEV] | 2026-12-24 | حرفياً |
| زر End task يقفل البرنامج | مؤكد | [MS-FL] | 2026-12-24 | "Select End task to terminate the process". عشان كذا "احفظ شغلك" قبله |
| مايكروسوفت تجرّب إن ويندوز يكتب الاسم إذا قدر | مؤكد | [MS-10147] | 2026-12-24 | "now shows the app's name whenever possible". قناة Experimental، وممكن ما تنزل للكل. بدون موعد |
| للكابشن: ويندوز 11 أو 10 نسخة 2004 وأحدث | مؤكد | [MS-PT] | 2026-12-24 | |
| للكابشن: برامج مستخدم ثاني تحتاج Restart as administrator | مؤكد | [MS-FL] | 2026-12-24 | |

## clip2 | ويندوز والـ SSD وبينهم مترجم (20:00، explore): معتمد بعد تعديل

المصادر:
- **[MS-NV]** Microsoft Tech Community: Announcing Native NVMe in Windows Server 2025 (2025-12-15، محدّث 2026-01-05)
  https://techcommunity.microsoft.com/blog/windowsservernewsandbestpractices/announcing-native-nvme-in-windows-server-2025-ushering-in-a-new-era-of-storage-p/4477353
- **[MS-SCSI]** Microsoft Learn: StorNVMe SCSI Translation Support
  https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/stornvme-scsi-translation-support
- **[VC-N]** VideoCardz (2026-12-24)
  https://videocardz.com/newz/microsoft-confirms-native-nvme-driver-for-windows-11
- **[WL-N]** Windows Latest (2026-12-24)
  https://www.windowslatest.com/2026/12/24/windows-11-to-get-a-free-ssd-speed-boost-with-a-native-nvme-driver-that-made-reads-34-faster-in-microsofts-windows-server-tests/
- **[MS-29728]** Microsoft Learn: Insider Build 29728.1002 (2026-12-14)
  https://learn.microsoft.com/en-us/windows-insider/release-notes/experimental-future-platforms/preview-build-29728-1002
- **[WIB-TM]** Windows Insider Blog: Build 26100.2448 (2024-11-14)
  https://blogs.windows.com/windows-insider/2024/11/14/releasing-windows-11-build-26100-2448-to-the-release-preview-channel/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ويندوز يكلم الـ SSD بلغة قديمة (SCSI) | مؤكد (تشبيه) | [MS-NV] | 2026-12-24 | SCSI: "a method traditionally used for older, slower drives" |
| بينهم مترجم من SCSI إلى NVMe | مؤكد | [MS-SCSI] + [WL-N] | 2026-12-24 | جدول رسمي "Translated NVMe Command" |
| كل قراءة وكتابة لازم تمر عليه | مصحّح | [MS-SCSI] + [WL-N] | 2026-12-24 | صار "أوامر القراءة والكتابة تمر": الجدول فيه Read وWrite. "كل" و"لازم" ما لها نص صريح لكل الأجهزة |
| مايكروسوفت شالت المترجم في السيرفر | مصحّح | [MS-NV] | 2026-12-24 | "opt-in model (disabled by default)"، فأضفنا "كخيار" |
| +34% عمليات قراءة عشوائية في اختبارها | مؤكد | [WL-N] + [VC-N] | 2026-12-24 | من 10 إلى 13.4 مليون، Windows Server 2025 مع وبدون، 4 أقراص Solidigm D7-PS1010، 16 thread. المصدر شريحة مايكروسوفت في FMS 2026 منقولة في الموقعين، وما فتحنا الشريحة نفسها |
| هذا سيرفر مو ألعابك | مؤكد | [WL-N] + [VC-N] | 2026-12-24 | "results will be different on true consumer hardware" |
| تخطط تشيله من ويندوز 11 بدون موعد رسمي | مؤكد | [WL-N] + [VC-N] | 2026-12-24 | "We are also planning on bringing it to client". الشريحة استهدفت نسخ Canary في 2026، وما فيه موعد للكل. آخر نسخة [MS-29728] ما فيها ذكر NVMe |
| Task Manager ثم Performance يكتب NVMe | مؤكد | [WIB-TM] + [WL-N] | 2026-12-24 | "The Performance section now shows the type for each disk"، والنص SSD (NVMe) من Windows Latest. ويندوز 11 نسخة 24H2 وأحدث |
| قصة المترجم تخصك | مصحّح | [MS-NV] | 2026-12-24 | أضفنا "غالباً": مايكروسوفت تقول إن أقراص تعريف الشركة المصنعة ما يفرق معها |

## clip3 | RTX 5070 Ti ضد RX 9070 XT (23:00، amd-recipe): معتمد بعد تعديل

المصادر:
- **[CB-1]** ComputerBase (2026-11-27): الصفحة 1، طريقة الاختبار
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/
- **[CB-2]** الصفحة 2، المتوسطات
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/seite-2
- **[CB-3]** و **[CB-4]** و **[CB-7]** أرقام ألعاب لحالها
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/seite-3
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/seite-4
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/seite-7
- **[CB-8]** الصفحة 8، الخلاصة والأسعار
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/seite-8
- **[TH-P]** Tom's Hardware: GPU price tracking (محدّث 2026-12-21)
  https://www.tomshardware.com/pc-components/gpus/lowest-gpu-prices-tracking

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| "أقوى بمراحل؟ مو دقيق" | مؤكد | [CB-8] | 2026-12-24 | "enges Kopf-an-Kopf-Duell"، والفرق بالمتوسط "zwar mess-, aber nicht spürbar" (ينقاس وما ينحس) |
| الاختبار جديد | مؤكد | [CB-1] | 2026-12-24 | 2026-11-27 (عمره 28 يوم وقت النشر)، 20 لعبة، كلها انختبرت من جديد |
| أبطأ اللحظات 103 للاثنين تقريباً | مؤكد | [CB-2] | 2026-12-24 | 1440p بدون راي تريسنق، 1% lows: ‏103.1 للـ Ti ضد 102.7. متوسط 16 لعبة. تعادل، مو "AMD أسرع" |
| المتوسط فرقه 4% على 1440p | مؤكد | [CB-2] | 2026-12-24 | 125.2 ضد 120.3، والنص "in WQHD 4 Prozent schneller". نفس الـ 16 لعبة، ومع DLSS 4 وFSR 4.1 |
| الـ Ti أغلى بأكثر من 40% بألمانيا | مصحّح | [CB-8] | 2026-12-24 | 1,349 ضد 945 يورو بتاريخ 2026-11-26 (+42.8%). صار "كانت" مع التاريخ على الشاشة. وفي أمريكا [TH-P] 1,399$ ضد 999$ (+40%) |
| الراي تريسنق "لين 9%" | مصحّح | [CB-2] + [CB-3] + [CB-4] | 2026-12-24 | الـ 9% متوسط 14 لعبة على 4K، مو الحد الأعلى: ARC Raiders ‏83.3 ضد 65.5 (+27%) وCyberpunk ‏70.6 ضد 58.1 (+22%). صار "تسعة بالمية بالمتوسط على فور كي" |
| ميزات DLSS أكثر | مؤكد | [CB-8] | 2026-12-24 | "Die RTX 5070 Ti hat das bessere Feature-Set": ‏Ray Reconstruction وMulti Frame Generation |
| الحكم: أداء قريب وتدفع أقل ← RX 9070 XT | مؤكد | [CB-2] + [CB-8] + [TH-P] | 2026-12-24 | ComputerBase يقول إن AMD الخيار الأنسب بالسعر والأداء |

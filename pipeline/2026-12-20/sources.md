# المصادر: دفعة 2026-12-20

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-19. كل رابط هنا انفتح وانقرأ محتواه. WebFetch رجّع 403 لـ TechSpot و Notebookcheck، فانفتحوا بـ `scripts/fetch_page.py`، وتاريخ نشر TechSpot و ComputerBase من بيانات الصفحة (`datePublished`).

## clip1 | windows-update-99-percent-fix (17:00، explore): معتمد، تعديل واحد

المصادر:
- **[MS-RH]** Microsoft Learn: Windows 11, version 26H2 known issues and notifications (Release Health)
  https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-26h2
- **[MS-RI]** Microsoft Support: Fix issues by reinstalling the current version of Windows
  https://support.microsoft.com/windows/deployment/install-upgrade/fix-issues-by-reinstalling-the-current-version-of-windows
- **[MS-RS]** Microsoft Support: Reset your PC
  https://support.microsoft.com/windows/reset-your-pc-0ef73740-b927-549b-b7c9-e6f2b48d275e
- **[WL]** Windows Latest (2026-12-18): Microsoft warns users to reinstall Windows 11 after an update bug...
  https://www.windowslatest.com/2026/12/18/microsoft-warns-users-to-reinstall-windows-11-after-an-update-bug-accidentally-blocks-security-updates-since-december/
- **[NBC]** Notebookcheck: Windows 11 KB5135566 error 0x800f081f gets automatic repair
  https://www.notebookcheck.net/Windows-11-KB5135566-error-0x800f081f-gets-automatic-repair.1481615.0.html

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| تحديث ديسمبر يوصل 99% ويفشل، ومشكلة رسمية (مايكروسوفت معترفة فيها) | مؤكد | [MS-RH] | 2026-12-19 | "December 2026 security update might fail with error 0x800f081f ... In some cases, installation might progress to 99% before failing." KB5135566، الحالة Mitigated، آخر تحديث 2026-12-18 15:24 PT. النسخ 26H2 و25H2 و24H2. الأجهزة المتأثرة نزّلت KB5127936 (معاينة أكتوبر) |
| رمز الخطأ 0x800f081f (على الشاشة) | مؤكد | [MS-RH] | 2026-12-19 | نفس الصفحة |
| ويندوز يحاول يصلح نفسه عن طريق Windows Update | مؤكد | [MS-RH] + [NBC] | 2026-12-19 | "Devices that encounter this issue now initiate an automatic repair through Windows Update". الصياغة "يحاول" مناسبة |
| المسار Settings ← Windows Update ← Check for updates | مؤكد | [MS-RH] | 2026-12-19 | نفس صفحة Release Health: "go to Settings > Windows Update, select Check for updates". الإصلاح التلقائي يجي من Windows Update، فـ Check for updates هو الطريق الطبيعي له |
| المسار Settings ← System ← Recovery ← Fix problems using Windows Update ← Reinstall now | مؤكد | [MS-RH] + [MS-RI] | 2026-12-19 | "select Start > Settings > System > Recovery. Under Fix problems using Windows Update, select Reinstall now." |
| حسب مايكروسوفت البرامج والملفات والإعدادات تبقى | مؤكد | [MS-RH] + [MS-RI] | 2026-12-19 | RH: "repair Windows without removing your apps, personal files, or settings". RI: "Preserves your apps, files, and settings." |
| Reset this PC في نفس صفحة Recovery ويمسح البرامج | مؤكد (مصدر أقوى) | [MS-RS] + [WL] | 2026-12-19 | MS: Keep my files "removes apps and settings but preserves your documents..."، والمكان Settings > System > Recovery. WL: "you shouldn't click Reset PC on the same page, as you'll lose your apps and settings even if you select Keep my files". بما إن مايكروسوفت نفسها تأكده، انشال "وحسب Windows Latest" من الصوت |

## clip2 | gpu-driver-before-after (20:00، explore): معتمد، 3 تعديلات (2 في الصوت + نص الشاشة)

المصادر:
- **[CB1]** ComputerBase (2026-12-18): Treiber seit Launch der GeForce RTX 5070 Ti im Vergleichs-Test، صفحة 1
  https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/
- **[CB2]** نفس المقال، صفحة 2 (Performanceratings)
  https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/seite-2
- **[CB8]** نفس المقال، صفحة 8 (Fazit)
  https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/seite-8
- **[FPS1]** TheFPSReview (2026-12-05، Brent Justice): NVIDIA GeForce Game Ready Driver 2026 Performance Review، صفحة 1
  https://www.thefpsreview.com/2026/12/05/nvidia-geforce-game-ready-driver-2026-performance-review/
- **[FPS5]** نفس المقال، صفحة 5
  https://www.thefpsreview.com/2026/12/05/nvidia-geforce-game-ready-driver-2026-performance-review/5/
- **[CBR2]** / **[CBR8]** ComputerBase (2026-12-14): Treiber seit Launch der Radeon RX 9070 XT، صفحة 2 و 8 (مو في الصوت)
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-fine-wine-treiber-test.100542/seite-2
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-fine-wine-treiber-test.100542/seite-8

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ComputerBase اختبر 20 لعبة على RTX 5070 Ti | مؤكد | [CB1] | 2026-12-19 | "Mit 20 Spielen testen wir die Performance". الكرت MSI RTX 5070 Ti Ventus 3X OC. منشور 2026-12-18 |
| بأول تعريف وآخر تعريف "بعد سنتين" | مصحّح | [CB1] | 2026-12-19 | 572.47 (فبراير 2025، أول تعريف عام للكرت) و621.24 (نوفمبر 2026) = حوالي 21 شهر. ComputerBase نفسه يقول "innerhalb von beinahe zwei Jahren". صارت "بعد قرابة سنتين" |
| 126 فريم قبل و126 بعد | مصحّح (السياق) | [CB2] | 2026-12-19 | Performancerating 2560×1440 Rasterizer AVG (متوسط هندسي): 621.24 = 126.4، 572.47 = 126.2، 591.74 = 122.9. **هذا التقييم فيه 15 لعبة من الـ 20** (الباقي يحتاج راي تريسنق). فصارت "المتوسط بدون راي تريسنق: ..." عشان ما ينفهم إنه متوسط الـ 20. ومع الراي تريسنق 1440p (11 لعبة): 97.3 ← 98.7، فرق صغير بعد |
| ما يسرّع كرتك (بالمتوسط) | مؤكد | [CB8] | 2026-12-19 | "generell schneller sind die Blackwell-Karten seit dem Launch aber nicht geworden"، والتعريف الحالي أسرع بحوالي 1% حسب الحالة |
| Forza Horizon 6 زادت حوالي 20% في اختبار ثاني | مؤكد | [FPS5] + [FPS1] | 2026-12-19 | الجدول: "Forza Horizon 6 118.3 142.2 +20.2%". الكرت RTX 5080 Founders Edition، من 591.74 (يناير 2026) لـ 621.47 (ديسمبر 2026)، يعني البداية مو تعريف الإطلاق، والصياغة "في اختبار ثاني" صحيحة. الدقة 1440p من رد الكاتب في الصفحة 1، مو من نص المقال، فما انذكرت في الصوت. نص الشاشة صار "+20% (RTX 5080 · تعريفات 2026)" |
| الألعاب القديمة تقريباً ما تتغير | مؤكد | [FPS5] | 2026-12-19 | "older games, pre-2026, aren't getting much of a change in performance throughout 2026" مع استثناءات (Cyberpunk 2077 و Stalker 2)، فكلمة "تقريباً" لازم تبقى |
| تعريف أول يوم يطيح في الألعاب الجديدة | مؤكد | [CB8] | 2026-12-19 | "stürzt bei neuen Spielen gerne ab, was bei neueren Versionen nicht passiert" |
| حدّث عشان الألعاب الجديدة والثبات | مؤكد | [CB8] + [FPS5] | 2026-12-19 | CB8: التعريفات الجديدة ما تطيح وفيها ميزات (DLSS 4.5 و MFG 6×) وهذا لحاله سبب للتحديث. FPS5: الألعاب الجديدة أخذت أكبر زيادة |
| RX 9070 XT: فرق 1% بالكثير (مو في الصوت، للكابشن إذا احتاج) | مؤكد | [CBR2] + [CBR8] | 2026-12-19 | "Die durchschnittliche Differenz zwischen dem Adrenalin 25.6.1 und dem Adrenalin 26.11.2 liegt ... bei maximal einem Prozent." منشور 2026-12-14 |

## clip3 | am4-vs-am5-5800x3d-9800x3d (23:00، amd-recipe): معتمد، تعديل واحد

المصادر:
- **[TS]** TechSpot (Steven Walton، 2026-12-09، datePublished 2026-12-09T05:11-05:00): AM4 vs. AM5: Is the Upgrade Worth It Yet?
  https://www.techspot.com/review/3206-amd-am4-vs-am5-upgrade/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| اختبار TechSpot في ديسمبر على 14 لعبة | مؤكد | [TS] | 2026-12-19 | منشور 2026-12-09 (قبل 10 أيام، داخل الـ 60 يوم). "14 Game Average". Ryzen 7 5800X3D (DDR4-3600) ضد Ryzen 7 9800X3D (DDR5-6000)، 1080p مع RTX 5090، Windows 11 26H2، تعريف 621.24 |
| بالمتوسط AM5 (9800X3D) أسرع بـ 35% | مصحّح | [TS] | 2026-12-19 | "using the Medium settings, the 9800X3D was 35% faster ... Ultra ... 33% faster for the average frame rate". 35 هو الأعلى بس، فصارت "أسرع بالثلث تقريباً" والشاشة "+33–35%" |
| CoD (Modern Warfare 4) على Extreme، حتى مع RTX 5090، نفس متوسط الفريمات | مؤكد | [TS] | 2026-12-19 | "switching over to the Extreme preset neutralized the margins for the average frame rate, though the 9800X3D was still 18% faster for the 1% lows". الصوت يقول "متوسط الفريمات" بس، وهذا دقيق. (على Basic: +12% متوسط و+41% 1% lows) |
| لأن الكرت صار هو الحد، مو المعالج | مؤكد | [TS] | 2026-12-19 | نفس قسم CoD: "For those running the Extreme preset ... performance will be GPU-limited, even with an RTX 5090" و"for native 4K gaming it won't matter if you use the 5800X3D or 9800X3D" |
| في الألعاب اللي تعتمد على المعالج AM5 أسرع بحوالي 40% (ميزة الطرف الثاني) | مؤكد | [TS] | 2026-12-19 | "The 9800X3D is around 40% faster than the 5800X3D in CPU-bound gaming" |
| الحكم: إعدادات عالية على 4K ← خلك على AM4 | مؤكد | [TS] | 2026-12-19 | 007 First Light: "the AM4 processor was able to max out the RTX 5090 at 4K, at least when using the Ultra settings". متوسط 14 لعبة على 4K: "the CPU is less likely to cause you any issues ... you could use even the RTX 5090". الخلاصة: "if you're playing more GPU-intensive games at resolutions and settings that are going to max out your GPU, then sticking with ... the 5800X3D makes sense" |
| الحكم: أعلى فريمات لشاشة سريعة ← AM5 | مؤكد | [TS] | 2026-12-19 | Rainbow Six Siege X: "if you're after the absolute best performance to take advantage of that new 540Hz monitor, then the 9800X3D will be the way to go". والخلاصة: "depending on your needs, an upgrade to the 9800X3D could be well worth it". ملاحظة: TechSpot ما ينصح بالترقية الحين بسبب أسعار DDR5، والسكربت ما فيه أسعار ولا "الحين"، فالحكم المشروط سليم |

فحص الوصفة: الاختبار جديد (2026-12-09)، عدد الألعاب (14) والدقة (1080p) والكرت (RTX 5090) مطابقة. ما فيه رقم قديم من اختبار ثاني (المقارنة كلها داخل نفس الاختبار)، فما فيه تغيير بقائمة الألعاب. الرقم المقلوب (CoD نفس المتوسط) ثابت وينطق عند الكلمة 32 (حوالي 14 ث). الفرق في الحكم كبير (40%) فما ينطبق شرط "متقاربين". بدون أسعار.

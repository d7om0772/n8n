# المصادر: دفعة 2026-12-23

موظف التحقق. التحقق انعاد من الصفر (الأفكار نفس دفعة 12-20 اللي ما انشرت). تاريخ الوصول لكل الروابط: 2026-12-22. كل رابط هنا انفتح وانقرأ محتواه في هذا التشغيل. صفحات ComputerBase وTechSpot وWindows Latest وNotebookcheck وgHacks انفتحت بـ `scripts/fetch_page.py`، وتاريخ نشر TechSpot وComputerBase من بيانات الصفحة (`datePublished`).

## clip1 | windows-update-99-percent-fix (17:00، explore): معتمد، بدون تعديلات

المصادر:
- **[MS-RH]** Microsoft Learn: Windows 11, version 26H2 known issues and notifications (Release Health)
  https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-26h2
- **[MS-RI]** Microsoft Support: Fix issues by reinstalling the current version of Windows
  https://support.microsoft.com/windows/deployment/install-upgrade/fix-issues-by-reinstalling-the-current-version-of-windows
- **[MS-RS]** Microsoft Support: Reset your PC
  https://support.microsoft.com/windows/reset-your-pc-0ef73740-b927-549b-b7c9-e6f2b48d275e
- **[MS-IU]** Microsoft Support: Install Windows Updates
  https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/install-windows-updates
- **[WL]** Windows Latest (2026-12-18): Microsoft warns users to reinstall Windows 11 after an update bug accidentally blocks security updates since December
  https://www.windowslatest.com/2026/12/18/microsoft-warns-users-to-reinstall-windows-11-after-an-update-bug-accidentally-blocks-security-updates-since-december/
- **[NBC]** Notebookcheck: Windows 11 KB5135566 error 0x800f081f gets automatic repair
  https://www.notebookcheck.net/Windows-11-KB5135566-error-0x800f081f-gets-automatic-repair.1481615.0.html
- **[GH]** gHacks (2026-12-19): KB5135566 Error 0x800f081f: How to Fix the Update
  https://www.ghacks.net/2026/12/19/kb5135566-error-0x800f081f-fix/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| تحديث ديسمبر يوصل 99% ويفشل، وهي مشكلة رسمية | مؤكد | [MS-RH] | 2026-12-22 | "December 2026 security update might fail with error 0x800f081f ... In some cases, installation might progress to 99% before failing." KB5135566 (2026-12-08). النسخ: 26H2 و25H2 و24H2 |
| حالة المشكلة وقت التحقق | مؤكد: لسا Mitigated | [MS-RH] + [NBC] + [GH] | 2026-12-22 | "Mitigated"، Last updated: 2026-12-18 15:24 PT، Opened: 2026-12-11. ما نزل حل نهائي: "Microsoft plans to resolve the problem ... in a future Windows update". Notebookcheck: التحديث المجدول الجاي Patch Tuesday يوم 2027-01-12. فالزاوية ما تغيرت |
| رمز الخطأ 0x800f081f (على الشاشة) | مؤكد | [MS-RH] | 2026-12-22 | نفس الصفحة |
| شرط تحديث أكتوبر KB5127936 (للكابشن، مو منطوق) | مؤكد | [MS-RH] + [WL] | 2026-12-22 | "These devices had previously successfully installed the October 2026 preview update (KB5127936)". مايكروسوفت ما قالت إنه السبب، بس إن الأجهزة المتأثرة كانت مثبتته (Notebookcheck يقولها صريحة) |
| ويندوز يحاول يصلح نفسه عن طريق Windows Update | مؤكد | [MS-RH] + [NBC] + [GH] | 2026-12-22 | "Devices that encounter this issue now initiate an automatic repair through Windows Update". الصياغة "يحاول" مناسبة |
| Settings ← Windows Update ← Check for updates (أول خطوة) | مؤكد | [MS-RH] + [MS-IU] + [WL] | 2026-12-22 | المسار نفسه في [MS-RH]: "going to Settings > Windows Update and selecting Check for Windows updates" وفي [MS-IU]. والإصلاح التلقائي يجي من Windows Update. [WL]: "Microsoft wants you to ... try checking for updates again" |
| Settings ← System ← Recovery ← Fix problems using Windows Update ← Reinstall now | مؤكد | [MS-RH] + [MS-RI] | 2026-12-22 | "select Start > Settings > System > Recovery. Under Fix problems using Windows Update, select Reinstall now." |
| حسب مايكروسوفت البرامج والملفات والإعدادات تبقى | مؤكد | [MS-RH] + [MS-RI] | 2026-12-22 | RH: "repair Windows without removing your apps, personal files, or settings". RI: "Preserves your apps, files, and settings." وRI ينبّه: خلّ الجهاز على الكهرباء والإنترنت طول العملية، والخيار ممكن ما يطلع في أجهزة الشغل والمدارس |
| Reset this PC في نفس صفحة Recovery ويمسح البرامج | مؤكد | [MS-RS] + [WL] | 2026-12-22 | MS-RS: المكان Settings > System > Recovery، وKeep my files "removes apps and settings". WL: "you shouldn't click Reset PC on the same page, as you'll lose your apps and settings even if you select Keep my files" |

## clip2 | gpu-driver-before-after (20:00، explore): معتمد، بدون تعديلات

المصادر:
- **[CBA1]** ComputerBase (datePublished 2026-12-22T09:00+01:00): Treiber seit Launch der Arc B580 im Vergleichs-Test، صفحة 1
  https://www.computerbase.de/artikel/grafikkarten/arc-b580-treiber-test.100780/
- **[CBA2]** نفس المقال، صفحة 2 (Performanceratings Full HD)
  https://www.computerbase.de/artikel/grafikkarten/arc-b580-treiber-test.100780/seite-2
- **[CBA8]** نفس المقال، صفحة 8 (Fazit)
  https://www.computerbase.de/artikel/grafikkarten/arc-b580-treiber-test.100780/seite-8
- **[CB1]** ComputerBase (datePublished 2026-12-18T11:15+01:00): Treiber seit Launch der GeForce RTX 5070 Ti im Vergleichs-Test، صفحة 1
  https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/
- **[CB2]** نفس المقال، صفحة 2
  https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/seite-2
- **[CB8]** نفس المقال، صفحة 8 (Fazit)
  https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/seite-8
- **[CBR1]** ComputerBase (datePublished 2026-12-14T11:00+01:00): Treiber seit Launch der Radeon RX 9070 XT im Vergleichs-Test، صفحة 1
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-fine-wine-treiber-test.100542/
- **[CBR2]** / **[CBR8]** نفس المقال، صفحة 2 و8
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-fine-wine-treiber-test.100542/seite-2
  https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-fine-wine-treiber-test.100542/seite-8

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ComputerBase قارن تعريفات أيام الإطلاق بالجديدة | مؤكد (مع ملاحظة) | [CBA1] + [CB1] + [CBR1] | 2026-12-22 | سلسلة "Treiber seit Launch" من 3 مقالات. RTX 5070 Ti: 572.47 (فبراير 2025، "der erste öffentliche Treiber") ← 621.24 (نوفمبر 2026). Arc B580: 6257 (يناير 2025، تعريف إطلاق B570، "nicht der allererste" للـ B580) ← 9175 (نوفمبر 2026). RX 9070 XT: أقدم تعريف 25.6.1 (يونيو 2025، لأن 25.3.1 ما يدعم FSR 4) ← 26.11.2. كلها من أول شهور الكرت، وComputerBase نفسه يسميها "vom Launch- zum aktuellen Treiber" |
| متوسط RTX 5070 Ti بدون راي تريسنق: 126 قبل و126 بعد | مؤكد | [CB2] + [CB8] | 2026-12-22 | Performancerating 2560×1440 Rasterizer AVG (متوسط هندسي): 621.24 = 126.4، 572.47 = 126.2 (و591.74 = 122.9). Fazit: "Der Launch-Treiber GeForce 572.47 arbeitet im Durchschnitt gleich schnell wie der aktuelle GeForce 621.24". لا تكتب "20 لعبة" جنب الرقم |
| RX 9070 XT تقريباً نفس الشي | مؤكد | [CBR2] + [CBR8] | 2026-12-22 | 1440p Rasterizer AVG: 25.6.1 = 117.8، 26.11.2 = 119.2. "Die durchschnittliche Differenz ... liegt sowohl mit als auch ohne Raytracing bei maximal einem Prozent." Fazit: "gerade einmal ein bis zwei Prozent schneller"، "quasi nichts getan" |
| Arc B580 صار أسرع بـ 16% (بدون RT) | مؤكد | [CBA2] + [CBA8] | 2026-12-22 | 1080p Rasterizer AVG: 6257 = 68.3 ← 9175 = 79.1 (+15.8%). "In Rasterizer-Spielen ist die Arc B580 damit um durchschnittlich 16 Prozent schneller geworden." 19 لعبة في الاختبار كامل، Full HD |
| ومع الراي تريسنق 29% | مؤكد | [CBA2] + [CBA8] | 2026-12-22 | 1080p Raytracing AVG: 45.2 ← 58.5 (+29.4%). "um durchschnittlich 29 Prozent schneller geworden – das ist massiv!" |
| الكرتين الثانيين ما تغيّروا | مؤكد | [CBA8] | 2026-12-22 | "ein deutlich anderes Bild als AMD Radeon RX 9070 XT und Nvidia GeForce RTX 5070 Ti ..., bei denen sich wenig getan hat" |
| السبب: تعريفات Arc بالبداية كانت ناقصة | مؤكد | [CBA8] | 2026-12-22 | "zeigt im Kern Intels Nachholbedarf bei den Treibern ... da die Hardware zum Launch noch nicht im Ansatz ausgereizt gewesen ist" |
| حدّث للألعاب الجديدة والثبات | مؤكد | [CB8] + [CBR8] | 2026-12-22 | CB8: 572.47 "stürzt bei neuen Spielen gerne ab, was bei neueren Versionen nicht passiert" و"daher sollten diese mit der Zeit immer mal wieder aktualisiert werden". CBR8: "neue Treiber eine bessere Spiele-Kompatibilität und generell eine höhere Sicherheit bieten. Deswegen sollte man neue Treiber installieren" |
| وإذا كرتك Arc فحدّث دايم | مؤكد | [CBA8] | 2026-12-22 | "Anders als bei der Konkurrenz lautet bei Intel Arc damit abschließend die Empfehlung, am besten immer den aktuellen Treiber aufzuspielen." |
| الهوك: تعريف كرتك ما يسرّعه، إلا Intel Arc | مؤكد بشرط الكابشن | [CB8] + [CBR8] + [CBA8] | 2026-12-22 | تعميم على المتوسط من كرتين (RTX 5070 Ti وRX 9070 XT). CB8: "generell schneller sind die Blackwell-Karten seit dem Launch aber nicht geworden". فيه ألعاب مفردة زادت (مثلاً 007 First Light +13% على RX 9070 XT، CBR2)، فالكابشن لازم يقول "بالمتوسط" ويسمي الكروت الثلاثة |

## clip3 | am4-vs-am5-5800x3d-9800x3d (23:00، amd-recipe): معتمد، تعديل واحد (نص الشاشة)

المصادر:
- **[TS]** TechSpot (Steven Walton، datePublished 2026-12-09T05:11-05:00، وفيه فيديو Hardware Unboxed مضمّن): AM4 vs. AM5: Is the Upgrade Worth It Yet?
  https://www.techspot.com/review/3206-amd-am4-vs-am5-upgrade/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| اختبار TechSpot في ديسمبر على 14 لعبة | مؤكد | [TS] | 2026-12-22 | منشور 2026-12-09 (قبل 13 يوم، داخل الـ 60 يوم). "14 Game Average". Ryzen 7 5800X3D (DDR4-3600 CL14) ضد Ryzen 7 9800X3D (DDR5-6000 CL30)، "at a low resolution of 1080p with ... the RTX 5090" |
| بالمتوسط AM5 أسرع بالثلث تقريباً | مؤكد | [TS] | 2026-12-22 | "using the Medium settings, the 9800X3D was 35% faster ... Ultra ... 33% faster for the average frame rate". 1% lows: +43% (Medium) و+48% (Ultra) للكابشن |
| كول أوف ديوتي (CoD MW4) على Extreme، حتى مع RTX 5090، نفس متوسط الفريمات (الرقم المقلوب) | مؤكد | [TS] | 2026-12-22 | "switching over to the Extreme preset neutralized the margins for the average frame rate, though the 9800X3D was still 18% faster for the 1% lows". على Basic: +12% متوسط و+41% 1% lows. الصوت يقول "متوسط الفريمات" بس، وهذا دقيق. نص الشاشة صار "≈ 0%" لأن TechSpot ما ذكر رقم بالضبط |
| لأن الكرت صار هو الحد، مو المعالج | مؤكد | [TS] | 2026-12-22 | قسم CoD: "For those running the Extreme preset, either of these CPUs will work well, as performance will be GPU-limited, even with an RTX 5090" و"for native 4K gaming it won't matter if you use the 5800X3D or 9800X3D" |
| في الألعاب اللي تعتمد على المعالج AM5 أسرع بحوالي 40% (ميزة الطرف الثاني) | مؤكد | [TS] | 2026-12-22 | "The 9800X3D is around 40% faster than the 5800X3D in CPU-bound gaming" |
| الحكم: إعدادات عالية على 4K ← خلك على AM4 | مؤكد | [TS] | 2026-12-22 | 007 First Light: "the AM4 processor was able to max out the RTX 5090 at 4K, at least when using the Ultra settings". متوسط 14 لعبة على 4K: "the CPU is less likely to cause you any issues ... you could use even the RTX 5090". الخلاصة: "if you're playing more GPU-intensive games at resolutions and settings that are going to max out your GPU, then sticking with ... the 5800X3D makes sense". وعنوان الخلاصة "AM4 Still Has Plenty of Life Left" يسند الهوك |
| الحكم: أعلى فريمات لشاشة سريعة ← AM5 | مؤكد | [TS] | 2026-12-22 | Rainbow Six Siege: "if you're after the absolute best performance to take advantage of that new 540Hz monitor, then the 9800X3D will be the way to go". والخلاصة: "depending on your needs, an upgrade to the 9800X3D could be well worth it". ملاحظة: TechSpot "don't recommend upgrading to AM5 right now given how bad DDR5 pricing is"، والسكربت ما فيه أسعار ولا "الحين" |

فحص الوصفة: الاختبار جديد (2026-12-09). عدد الألعاب (14) والدقة (1080p) والكرت (RTX 5090) مطابقة. الأرقام كلها من نفس الاختبار، فما فيه رقم قديم من اختبار ثاني ولا تغيّر بقائمة الألعاب. الرقم المقلوب (CoD نفس المتوسط) ينتهي عند الكلمة 32 (حوالي 14 ث). الفرق في الحكم كبير (33–40%) فما ينطبق شرط "متقاربين". بدون أسعار.

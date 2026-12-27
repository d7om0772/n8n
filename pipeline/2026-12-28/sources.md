# المصادر: دفعة 2026-12-28

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-27. كل رابط في الجداول انفتح وانقرأ محتواه في هذا التشغيل.

## clip1 | شهادة Secure Boot 2023 (17:00، explore): معتمد بعد تعديل

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| إصدارات ويندوز الكبيرة الجاية ما تتثبّت بدون شهادة 2023 | مؤكد | Microsoft KB5132953 (2026-10-22): https://support.microsoft.com/en-us/servicing/os/secure-boot/2026/10/kb5132953-windows-production-ca-2011-expiration-bootloader-updates | 2026-12-27 | "Future major releases of Windows require the Windows UEFI CA 2023 certificate in the firmware Allowed signature database (DB) to boot installation media and complete Windows Setup". وفي الأسئلة: "installation media will block installation on devices that lack it" |
| الشرط يمس حتى جهاز UEFI ومدعوم | مؤكد | Windows Latest (2026-12-17): https://www.windowslatest.com/2026/12/17/microsoft-confirms-itll-block-future-windows-11-versions-on-fully-supported-pcs-missing-one-secure-boot-certificate-and-how-to-check-yours/ | 2026-12-27 | "even if your PC officially supports Windows 11 and uses UEFI with Secure Boot turned on". ‏27H2 تخمين منهم، ومايكروسوفت ما سمّت إصدار |
| شهادة 2011 انتهت (على الشاشة) | مؤكد | KB5132953 | 2026-12-27 | 19 أكتوبر 2026 |
| جهازك الحالي ما بيوقف | مؤكد | KB5132953، و KB5079373: https://support.microsoft.com/en-us/servicing/os/secure-boot/2026/02/when-secure-boot-certificates-expire-on-windows-devices | 2026-12-27 | "does not cause computers to stop turning on or prevent Windows from starting" |
| المسار: Windows Security ثم Device security ثم Secure Boot | مؤكد | Microsoft KB5087130: https://support.microsoft.com/en-us/servicing/os/secure-boot/2026/03/secure-boot-certificate-update-status-in-the-windows-security-app | 2026-12-27 | بالحرف. فحص للقراءة بس، ما يغيّر شي |
| العلامة الخضرا لحالها ما تكفي | مصحّح | KB5087130 | 2026-12-27 | "A green checkmark alone does not confirm your certificates are updated". انضافت "لحالها" عشان تطابق النص |
| الجملة: Secure Boot is on and all required certificate updates have been applied. | مؤكد | KB5087130 | 2026-12-27 | بالحرف، وبعدها "No further certificate changes are needed." |
| نزّل التحديثات وأعد التشغيل، وغالباً توصلك لحالها | مصحّح | KB5087130 | 2026-12-27 | "In the majority of cases, no action is needed… delivered automatically through Windows Update". وللحالة القديمة: "latest Windows updates installed. Restart if prompted." |
| لو العلة من firmware، راجع الشركة | مؤكد | KB5087130 | 2026-12-27 | "due to hardware or firmware limitations. Contact your device manufacturer for assistance" |
| للكابشن: لا تطفي Secure Boot | مؤكد | KB5079373 | 2026-12-27 | "Secure Boot should not be disabled to work around certificate expiration" |
| للكابشن: لو Secure Boot مطفي ما تنزل الشهادة | مؤكد | Windows Latest | 2026-12-27 | "Windows Update can't apply it to your PC's firmware with Secure Boot turned off"، والتغيير بعد مراجعة الشركة المصنّعة |
| مقطعنا السابق قال UEFI يكفي | مؤكد | `pipeline/2026-12-16/clip2/voice.txt` | 2026-12-27 | "مكتوب UEFI؟ أنت سليم." |

## clip2 | RTX 60 في CES (20:00، explore): معتمد بعد تعديل

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| بيان ASUS الحالي ما فيه "الجيل الجديد" عن الكروت | مؤكد | ASUS Pressroom: https://press.asus.com/news/press-releases/rog-explore-the-rog-lab-virtual-launch-event-ces-2027/ | 2026-12-27 | "This year's lineup will feature innovative graphics card and power solutions". تاريخ آخر تعديل في الصفحة 2026-12-16 |
| النص القديم كان "next-generation graphics cards" | مؤكد | VideoCardz (2026-12-14): https://videocardz.com/newz/asus-confirms-next-generation-graphics-cards-for-ces-2027-rog-event ، و Yahoo Tech: https://tech.yahoo.com/computing/articles/asus-teases-next-generation-graphics-183007861.html | 2026-12-27 | مصدرين نقلوا البيان قبل التعديل |
| انشالت كلمة الجيل الجديد عن الكروت | مصحّح | VideoCardz (2026-12-27): https://videocardz.com/newz/asus-drops-next-generation-graphics-cards-from-ces-2027-announcement | 2026-12-27 | البيان لسا يقول "Next-generation gaming hardware" عن الأجهزة، فانضافت "عنها" عشان الكلام يخص الكروت |
| NVIDIA ما أعلنت RTX 60 للحين | مؤكد | صفحة NVIDIA في CES: https://www.nvidia.com/en-us/events/ces/ ، وغرفة الأخبار: https://nvidianews.nvidia.com/news/latest ، وأخبار GeForce: https://www.nvidia.com/en-us/geforce/news/ | 2026-12-27 | ما فيها أي ذكر لـ RTX 60. ونتائج البحث كلها إشاعات |
| إشاعة: ممكن تتأخر لين 2028 | مؤكد كإشاعة | VideoCardz (2026-12-01): https://videocardz.com/newz/nvidia-reportedly-has-a-release-schedule-for-geforce-rtx-60-rubin-gpus ، و PCGH: https://www.pcgameshardware.de/Grafikkarten-Grafikkarte-97980/Specials/Roadmap-Grafikkarten-Liste-Radeon-Geforce-1128937/ | 2026-12-27 | "in September, Kopite7kimi indicated that the launch had slipped into 2028"، وما وضّح إذا التاريخ لسا صحيح. و PCGH كاتبة 2028 في خريطة غير رسمية. إشاعة أقدم لنفس الشخص قالت النصف الثاني من 2027 |
| ما ندري ليش ASUS عدّلت | مؤكد | VideoCardz (2026-12-27) | 2026-12-27 | "It is unclear whether ASUS changed its CES product plans or simply corrected the wording" |
| كرتك ماشي؟ خله | مؤكد | TechSpot: https://www.techspot.com/bestof/gpu-26-27/ | 2026-12-27 | "If your current graphics card is getting the job done, hang on to it" |
| محتاج؟ لا توقف شراك على كرت ما انعلن | رأي تحريري | مبني على اللي فوق | 2026-12-27 | TechSpot يعترف إن فيه ناس "can no longer" ينتظرون، بس ينصح بالتأجيل لمن يقدر |
| للكابشن: حدث ASUS ‏6 يناير 6 صباحاً بتوقيت الرياض | مؤكد | ASUS Pressroom | 2026-12-27 | 3 a.m. GMT + 3 ساعات |

## clip3 | RTX 5080 ضد RTX 5070 Ti (23:00، amd-recipe): معتمد بعد تعديل

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| اختبارين جدد من ComputerBase | مصحّح | [CB-DOW] Dawn of War IV (2026-11-30): https://www.computerbase.de/artikel/gaming/dawn-of-war-iv-benchmark-test.100491/seite-2 ، و [CB-CRO] Cronos: Lazarus (2026-12-04): https://www.computerbase.de/artikel/gaming/cronos-lazarus-benchmark-test.100627/seite-2 | 2026-12-27 | عمرهم 28 و24 يوم وقت النشر. كانت "لعبتين جديدة"، و Lazarus إضافة قصة (Story-DLC) للعبة من 2025 |
| على 1440p أسرع بـ 8 إلى 12% | مؤكد | [CB-CRO] و [CB-DOW] | 2026-12-27 | 111.2 ضد 103.2 = 7.8%، و102.1 ضد 91.0 = 12.2%. الاختبارين مع DLSS 4 ‏(Performance في Cronos و Quality في Dawn of War IV) وبدون راي تريسنق |
| نفس النتيجة على متوسط أوسع (للرد على التعليقات) | مؤكد | [TH] Tom's Hardware (الصفحة محدّثة 2026-11-18): https://www.tomshardware.com/reviews/gpu-hierarchy,4388.html | 2026-12-27 | 11 لعبة، 1440p بدون DLSS: ‏128.3 ضد 116.8 = 9.8%. ما ينقال "اختبار جديد": الصفحة تكتب عن رسومات الألعاب "up to date as of June 2026" |
| أقل سعر بأمريكا أعلى بـ 43% | مصحّح | Tom's Hardware، متتبع الأسعار (آخر تحديث 2026-12-21): https://www.tomshardware.com/pc-components/gpus/lowest-gpu-prices-tracking | 2026-12-27 | $1,999 ضد $1,399 = 42.9%. الرقم لأقل سعر، فصار النص "أقل سعر". وتغيّر مع الوقت: TechSpot كتب 53% في نوفمبر |
| فرق السعر في ألمانيا (للرد على التعليقات) | مؤكد | ComputerBase: https://www.computerbase.de/artikel/grafikkarten/grafikkarten-preis-leistungs-verhaeltnis.87048/ | 2026-12-27 | 1,939 ضد 1,449 يورو = 34% |
| نفس الجيل ونفس حجم الذاكرة | مصحّح | NVIDIA: https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/ ، و https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5070-family/ | 2026-12-27 | الاثنين 16GB GDDR7. كانت "نفس الذاكرة"، والحجم هو المثبت |
| على 4K الفرق يوصل 14% | مصحّح | [CB-CRO] و [CB-DOW] | 2026-12-27 | Cronos ‏77.1 ضد 67.4 = 14.4%، و Dawn of War IV ‏64.4 ضد 57.4 = 12.2%. و TechSpot يقول 15% في المتوسط على 4K |
| "مع الراي تريسنق لين حوالي 15%" | محذوف | [TH] ضد [CB-CRO] | 2026-12-27 | 42.1 ضد 36.7 = 14.7% موجودة في Tom's، بس اختبار ديسمبر يعطي 9.6% على 4K مع الراي تريسنق (45.5 ضد 41.5)، وعمر أرقام Tom's غير واضح |
| 5080 أسرع | مؤكد | [CB-CRO]، [CB-DOW]، [TH]، TechSpot: https://www.techspot.com/bestof/gpu-26-27/ | 2026-12-27 | في كل الدقات |
| الحكم المشروط | مصحّح | مبني على الأرقام فوق | 2026-12-27 | صار "فور كي وميزانية مفتوحة". TechSpot ما ينصح بشراء أي واحد منهم بسعره الحالي، فالشرط "بتختار بينهم؟" لازم يبقى |

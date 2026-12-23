# المصادر: دفعة 2026-12-24

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-23. كل رابط هنا انفتح وانقرأ محتواه في هذا التشغيل بـ `scripts/fetch_page.py`، ورسوم Tom's Hardware انقرأت كصور. صفحات MSI وIntel الرسمية وGuru3D رجعت 403، فما انكتبت كمصدر.

## clip1 | تعريف AMD 26.12.1 يعيد الفيديو (17:00، explore): معتمد بعد تعديل

المصادر:
- **[AMD-RN]** AMD: Adrenalin Edition 26.12.1 Release Notes (آخر تحديث 2026-12-16)
  https://www.amd.com/en/resources/support-articles/release-notes/RN-RAD-WIN-26-12-1.html
- **[AMD-DL]** AMD: RX 7900 XTX Drivers، Latest Version
  https://www.amd.com/en/support/downloads/drivers.html/graphics/radeon-rx/radeon-rx-7000-series/amd-radeon-rx-7900-xtx.html
- **[AMD-PV]** AMD: RX 7800 XT Drivers، Previous Versions
  https://www.amd.com/en/support/downloads/previous-drivers.html/graphics/radeon-rx/radeon-rx-7000-series/amd-radeon-rx-7800-xt.html
- **[AMD-CU]** AMD: AMD Cleanup Utility (GPU-601)
  https://www.amd.com/en/resources/support-articles/faqs/GPU-601.html
- **[VC-A]** VideoCardz (2026-12-20)
  https://videocardz.com/newz/amd-investigates-video-playback-issues-affecting-its-latest-radeon-driver
- **[FPS-A]** TheFPSReview (2026-12-21)
  https://www.thefpsreview.com/2026/12/21/amds-adrenalin-26-12-1-driver-is-making-videos-stutter-and-loop-on-some-radeon-cards-and-amd-says-a-vanguard-tester-saw-it-too/
- **[HWB-A]** Hardware Busters
  https://hwbusters.com/news/amd-adrenalin-26-12-1-reportedly-loops-videos-on-rx-7000-cards-but-dont-roll-back-too-far/
- **[C386]** Club386 (2026-12-21)
  https://www.club386.com/amd-software-adrenalin-edition-26-11-2-video-bug/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ما نزل 26.12.2 ولا hotfix | مؤكد وقت التحقق | [AMD-DL] | 2026-12-23 | صفحة التعريف الحالي لسا 26.12.1 WHQL (2026-12-16)، وصفحة ملاحظات 26.12.2 ترجع 404، والبحث ما طلع hotfix. **ينعاد الفحص قبل الجدولة** |
| الصورة تتكرر والصوت ماشي | مؤكد (بلاغات مستخدمين) | [VC-A] + [FPS-A] | 2026-12-23 | "repeatedly play the same one- to two-second sequence while audio continues normally" |
| أغلب البلاغات RX 7000 | مؤكد | [VC-A] + [HWB-A] | 2026-12-23 | RX 7600 و7600 XT و7700 XT و7800 XT و7900 GRE و7900 XTX، ومعهم RX 6750 XT. نص الشاشة صار "أغلبها RX 7000" عشان ما يستبعد RX 6000 |
| التعريف 26.12.1 | مؤكد | [AMD-RN] + [VC-A] | 2026-12-23 | الخلل مو في Known Issues |
| الرجوع لـ 26.11.2 هو "الحل" | مصحّح | [FPS-A] + [HWB-A] | 2026-12-23 | "The most reliable fix reported so far"، بس "at least one RX 7800 XT owner still had trouble afterwards". صارت "أكثر حل نجح" |
| 26.11.2 موجود في موقع AMD | مؤكد | [AMD-PV] | 2026-12-23 | 26.11.2 WHQL، 2026-11-18 |
| AMD Cleanup Utility قبل الرجوع | مؤكد | [AMD-RN] + [AMD-CU] | 2026-12-23 | "When downgrading ... it is recommended to use the AMD Cleanup Utility". الأداة تسوي نقطة استعادة، والشاشة ممكن ترمش، ولازم إعادة تشغيل |
| إطفاء Hardware acceleration يوقف التكرار والمعالج يشتغل أكثر | مؤكد | [FPS-A] + [VC-A] | 2026-12-23 | "Turning off hardware acceleration in your browser stops the looping too, at the cost of higher CPU usage" |
| AMD تتابعها (للكابشن) | مؤكد | [VC-A] + [C386] | 2026-12-23 | ممثل AMD في Reddit (AMD_Vik): مختبِر RDNA 3 واحد شافها، وغيره ما قدر يعيدها. Club386 وحده يقول "p1'd" |

## clip2 | رجوع RTX 3070 Ti (20:00، explore): معتمد بعد تعديلين

المصادر:
- **[VC-1]** VideoCardz (2026-12-18)
  https://videocardz.com/newz/geforce-rtx-3070-ti-officially-returns-uses-repurposed-rtx-3080-ti-gpu
- **[VC-2]** VideoCardz (2026-12-19)
  https://videocardz.com/newz/gigabyte-officially-relaunches-geforce-rtx-3070-ti-gaming-oc-with-ga102-gpu
- **[VC-3]** VideoCardz (2026-12-21)
  https://videocardz.com/newz/msi-lists-new-geforce-rtx-3070-ti-ventus-plus-cards-based-on-ga102-gpu
- **[PCGH]** PC Games Hardware: RTX 3070 Ti kommt zurück
  https://www.pcgameshardware.de/Geforce-RTX-3070-Ti-Grafikkarte-277502/Specials/noch-gut-RTX-3070-Ti-vs-RTX-5060-Stromverbrauch-Einschaetzung-1562995/
- **[HWB-R]** Hardware Busters (2026-12-18)
  https://hwbusters.com/news/rtx-3070-ti-returns-at-544-with-a-relabeled-rtx-3080-ti-chip-and-a-320w-power-rating/
- **[NV-5060]** NVIDIA: GeForce RTX 5060 Family
  https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family/
- **[NV-DLSS]** NVIDIA: DLSS Technology
  https://www.nvidia.com/en-us/geforce/technologies/dlss/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| "ما يستاهل" | مؤكد (رأي له سند) | [PCGH] + [HWB-R] | 2026-12-23 | "Unser Rat: Finger weg". HWB: لازم يكون أرخص بكثير من RTX 5060 |
| نزل 2021 | مؤكد | [VC-1] | 2026-12-23 | يونيو 2021 |
| رجع ينباع في الصين | مؤكد | [VC-1] | 2026-12-23 | Gainward على Pinduoduo وJD |
| MSI وGigabyte عرضوه في مواقعهم | مؤكد | [VC-2] + [VC-3] | 2026-12-23 | Gigabyte مدرجة Rev 2.0 من 2025. NVIDIA ما أكدت التوفر برا الصين |
| النسخ الجديدة 320 واط | مصحّح | [VC-3] + [VC-1] + [PCGH] + [HWB-R] | 2026-12-23 | الرقم ثابت لـ MSI (VENTUS 3X PLUS) وGainward. Gigabyte ما لها رقم، فالسكربت صار "نسخة MSI الجديدة". الأصلي 290 |
| RTX 5060 = 145 واط | مؤكد | [NV-5060] | 2026-12-23 | Total Graphics Power 145W. النسبة 2.2 |
| الأداء المتوقع قريب من RTX 5060 | مؤكد (تقدير) | [PCGH] + [HWB-R] | 2026-12-23 | "im Dunstkreis einer Geforce RTX 5060 bis RTX 5060 Ti 8GB"، والكرت الجديد ما انختبر عندهم. HWB ينقل عن Tom's إن 3070 Ti أسرع بحوالي 3% |
| 8GB للكرتين | مؤكد | [VC-1] + [NV-5060] | 2026-12-23 | |
| بدون Frame Generation | مصحّح | [NV-DLSS] + [PCGH] | 2026-12-23 | المقصود DLSS Frame Generation (RTX 40 و50 بس). PCGH: "Nein (nur inoffiziell)". بدون كلمة DLSS الجملة أوسع من المصدر |
| أغلى شوي في الصين | مؤكد | [VC-1] | 2026-12-23 | 3,648 يوان (544$) ضد 3,548 (529$)، سعر سوق 2026-12-18 |

## clip3 | Intel ضد AMD في المحمول (23:00، amd-recipe): معتمد بعد تعديلات

المصادر:
- **[TH-ACER]** Tom's Hardware: Acer Predator Atlas 8 Review (datePublished 2026-12-18)
  https://www.tomshardware.com/video-games/handheld-gaming/acer-predator-atlas-8-review-the-best-priced-arc-g3-extreme-handheld-yet-but-still-pricey
- **[TH-CLAW]** Tom's Hardware: MSI Claw 8 EX AI+ review
  https://www.tomshardware.com/video-games/handheld-gaming/msi-claw-8-ex-ai-plus-review
- **[TH-ALLY]** Tom's Hardware: Asus ROG Xbox Ally X review
  https://www.tomshardware.com/video-games/console-gaming/asus-rog-xbox-ally-x-review
- **[TH-X20]** Tom's Hardware: ROG Xbox Ally X20 tested
  https://www.tomshardware.com/video-games/handheld-gaming/asus-rog-xbox-ally-x20-tested-same-performance-more-comfortable-and-a-glorious-oled-screen
- **[TH-G3]** Tom's Hardware: Intel Arc G3 chips
  https://www.tomshardware.com/video-games/handheld-gaming/intel-challenges-amds-handheld-dominance-with-new-arc-g3-chips-panther-lake-silicon-brings-up-to-14-cores-arc-b390-graphics-to-handhelds
- **[TH-GPD]** Tom's Hardware: GPD Win 5
  https://www.tomshardware.com/video-games/handheld-gaming/gpd-win-5-handheld-soars-with-strix-halo-gaming-deck-is-up-to-twice-as-fast-as-ryzen-ai-9-370-hx-powered-competitors
- **[GN]** Gamers Nexus (2024): The MSI Claw is a Mess
  https://gamersnexus.net/handheld-pcs/msi-claw-mess-gaming-handheld-cant-compete-review-benchmarks
- **[WC]** Windows Central: MSI Claw 8 AI+ review
  https://www.windowscentral.com/gaming/pc-gaming/msi-claw-8-ai-plus-review
- **[TR]** TechRadar: Acer Predator Atlas 8 review
  https://www.techradar.com/computing/gaming-pcs/acer-predator-atlas-8

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| الاختبار جديد (ديسمبر) | مؤكد | [TH-ACER] | 2026-12-23 | 2026-12-18، قبل 5 أيام |
| "أول محمول بمعالج Intel كان أبطأ" | مصحّح | [GN] + [WC] | 2026-12-23 | فيه محمولات Intel قبله، فصار "أول MSI Claw". WC: "failed to keep pace with ... Ryzen Z1 Extreme devices" |
| الرقم القديم: حوالي نص فريمات ROG Ally في Cyberpunk | مؤكد (إضافة) | [GN] | 2026-12-23 | Claw "tied at about 30FPS" ضد Ally Z1X "25W Turbo mode at 59FPS AVG" (51%). الاثنين على البطارية، XeSS ضد FSR. اختبار مختلف عن الجديد، والشاشة تقولها. Engadget لقى تعادل في إعداد ثاني، فالرقم ينتسب لـ Gamers Nexus |
| Intel بدون شاحن 49، وAlly X بالشاحن 46 | مؤكد | [TH-ACER] (النص والرسم) | 2026-12-23 | الرسم: 49.48 ضد 46، الفرق 7.6%. Steam Deck Preset |
| عدالة المقارنة (الدقة والطاقة) | مؤكد إنها ما تظلم AMD | [TH-CLAW] + [TH-ALLY] | 2026-12-23 | الرسم يكتب 1920x1200 للكل، بس Tom's يختبر Ally X على 1080p (16:9)، بكسلات أقل. وعلى الكهرب Ally X في وضع Turbo 35 واط. وضع الطاقة للـ Atlas على البطارية مو مذكور لهذا الاختبار |
| "أحسن AMD" | مصحّح | [TH-GPD] | 2026-12-23 | GPD Win 5 (Strix Halo) محمول AMD أقوى وما كان في الاختبار. صار الاسم ROG Xbox Ally X، والحكم "بين الاثنين" |
| الفرق من معالج Arc G3 Extreme الجديد | مؤكد | [TH-ACER] + [TH-CLAW] + [TH-G3] | 2026-12-23 | "Its Intel Arc G3 Extreme delivers playable frame rates at 1200p, which the ... ROG Xbox Ally X and Legion Go 2 can't match". وTH-CLAW: "The Intel Arc G3 Extreme chip allowed the Claw 8 EX AI+ to absolutely dominate" |
| Ally X أرخص بـ 450$ | مؤكد | [TH-ACER] + [TR] + [TH-X20] | 2026-12-23 | 999.99 ضد 1,449.99، أمريكا. الـ Atlas نزل بـ 1,299.99 وارتفع (TR) |
| "خيار قوي" | مؤكد | [TH-ACER] | 2026-12-23 | "the Asus ROG Xbox Ally X is a solid choice at $999.99" |
| الحكم المشروط | مؤكد | [TH-ACER] | 2026-12-23 | Atlas 8 أعلى من Ally X في Cyberpunk وRDR2 وSOTTR وBorderlands 3 |

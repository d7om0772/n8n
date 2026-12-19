# المصادر: دفعة 2026-12-19

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-18. كل رابط هنا انفتح وانقرأ محتواه (WebFetch رجّع 403 لـ TechSpot و TechPowerUp، فانفتحت TechSpot بـ `scripts/fetch_page.py`، وتاريخ النشر من بيانات الصفحة `datePublished`). TechPowerUp ما انفتح (403 بالطريقتين) فما انعتمد عليه.

## clip1 | windows-power-mode (17:00، explore): معتمد، 3 تعديلات

المصادر:
- **[MS-PS]** Microsoft Support: Power settings in Windows 11
  https://support.microsoft.com/en-us/windows/experience/power-battery/power-settings-in-windows-11
- **[MS-PM]** Microsoft Support: Change the power mode for your Windows PC
  https://support.microsoft.com/en-us/windows/experience/change-the-power-mode-for-your-windows-pc
- **[MS-ES]** Microsoft Learn: Energy Saver
  https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/energy-saver
- **[MS-SL]** Microsoft Learn: Customize the Windows performance power slider
  https://learn.microsoft.com/en-us/windows-hardware/customize/desktop/customize-power-slider
- **[WC]** Windows Central: How to change power modes for performance or battery on Windows 11 (حُدّث 2024-12-03)
  https://www.windowscentral.com/how-change-power-modes-performance-or-battery-windows-11
- **[ASUS]** ASUS Support FAQ: [Windows 11/10] Change Power mode and plan
  https://www.asus.com/us/support/faq/1044699/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| ويندوز 11 فيه إعداد اسمه Power mode | مؤكد | [MS-PS] + [MS-PM] | 2026-12-18 | "Power Mode: Settings > System > Power & battery > Power Mode" |
| ثلاث أوضاع: توفير طاقة، ومتوازن، وأداء أفضل | مؤكد | [MS-PM] | 2026-12-18 | "Best power efficiency - Saves battery life. Balanced - Balances performance and battery. Best performance - Maximizes performance." |
| غالباً الافتراضي متوازن | مؤكد (بصياغة "غالباً") | [WC] + [MS-SL] | 2026-12-18 | WC: "The system, by default, uses the 'balanced' mode". MS-SL: الوضع الافتراضي من ويندوز هو الوضع الوسط، والشركة المصنعة تقدر تغيّر الافتراضي لـ AC و DC، عشان كذا "غالباً" لازم تبقى |
| المسار Settings ← System ← Power & battery ← Power mode ← Best performance | مؤكد | [MS-PM] | 2026-12-18 | "Select Start > Settings > System > Power & battery. Under Power mode, choose the option you want" |
| في اللابتوب اختارها تحت Plugged in | مصحّح | [MS-PM] | 2026-12-18 | كان "اضبطها وهو على الشاحن". ويندوز 11 فيه اختيار منفصل: "choose the option you want for Plugged in or On Battery" |
| الأداء يستهلك بطارية أكثر | مؤكد | [MS-PM] + [WC] | 2026-12-18 | MS: Best power efficiency "Saves battery life". WC: Best Performance "Uses the most energy" |
| إذا Energy saver شغّال ما تقدر تغيّر Power mode | مصحّح (الصياغة) | [MS-ES] | 2026-12-18 | "When energy saver is on ... Users cannot change the power mode in Windows Settings." كان "غالباً" وصار "ممكن"، لأن ما فيه مصدر يقول إنه السبب الأغلب |
| برنامج الشركة (مثل MyASUS) ممكن يرجّع الوضع | مصحّح (الصياغة) | [ASUS] | 2026-12-18 | "Power Mode Synchronization ... in MyASUS, Armoury Crate, or ProArt Creator Hub ... any power mode you manually select in Windows may be overwritten". يعني يرجّعه بعد التغيير، مو يقفله. فصارت "يرجع لحاله؟ برنامج الشركة مثل ماي أسوس ممكن يغيّره" |
| (معلومة إضافية ما انذكرت) خطة طاقة مخصصة تمنع التغيير، والحل Balanced من Control Panel | مؤكد | [MS-PM] | 2026-12-18 | "If you can't change the power mode, a custom power plan might be selected. Open Control Panel > System and Security > Power Options, then select Balanced." تنفع للكابشن |

## clip2 | gpu-price-per-gb (20:00، explore): معتمد، 2 تعديلات

المصادر:
- **[TS-3207]** TechSpot (شريك Hardware Unboxed)، Tim Schiesser: How Much More Expensive Can GPUs Get? (نُشر 2026-12-14)
  https://www.techspot.com/article/3207-how-much-more-expensive-gpu/
- **[NBC]** Notebookcheck، Andrew Sozinov: RTX 5090 prices finally drop, but other GPUs climb another 7 % worldwide (2026-11-29، تحديث 2026-11-30)، ينقل تتبع Hardware Unboxed لنوفمبر
  https://www.notebookcheck.net/RTX-5090-prices-finally-drop-but-other-GPUs-climb-another-7-worldwide.1462929.0.html
- **[TF]** TrendForce Press Center: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists (2026-09-30)
  https://www.trendforce.com/presscenter/news/20260930-13258.html
- **[TS-3192]** TechSpot: GPU Prices Are Spiraling Out of Control: Q4 2026 Update (2026-11-02)، مرجع فقط
  https://www.techspot.com/article/3192-gpu-pricing-q4-2026/

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| الكروت غليت حوالي 50% (فوق السعر الرسمي) كمتوسط تتبع Hardware Unboxed في 10 مناطق | مؤكد | [TS-3207] + [NBC] | 2026-12-18 | TS-3207: "graphics cards are now priced 50% above MSRP on average across 10 regions". NBC (تتبع نوفمبر): "excluding the GeForce RTX 5090 ... approximately 50 % above MSRP on average"، و10 دول (US, Australia, Germany, UK, Canada, India, Philippines, Brazil, Poland, Netherlands). ملاحظة: تحديث TechSpot لأكتوبر [TS-3192] كان 44%، فالـ 50% هو الأحدث (نوفمبر) |
| الزيادة في أغلب الكروت تمشي مع حجم الذاكرة | مؤكد | [TS-3207] | 2026-12-18 | جدول "GPU Price Increases by VRAM Capacity"، والاستثناء RTX 5070 Ti (+$650) و RTX 5080 (+$1,200) "not entirely related to the cost of VRAM"، عشان كذا "أغلب" |
| في أمريكا، كروت 8GB زادت حوالي $200 | مؤكد | [TS-3207] | 2026-12-18 | "8GB models are up about $200" (المرصود $120–$200، و RX 9060 XT 8GB بالضبط +$200). سعر سوق أمريكا، ديسمبر 2026، فوق MSRP |
| وكروت 16GB زادت حوالي $400 | مؤكد | [TS-3207] | 2026-12-18 | "16GB models about $400" (المرصود $370–$420 بدون 5070 Ti و 5080)، و RX 9070 XT "+$400 ... now sitting at a minimum of $1,000" |
| كل GB ذاكرة بحوالي $25 | مؤكد | [TS-3207] | 2026-12-18 | "graphics cards are roughly $25 more expensive per GB of memory in 2026 than they were at their launch MSRP" |
| الذاكرة غليت بسبب طلب سيرفرات الذكاء الاصطناعي | مصحّح (الصياغة) | [TF] + [TS-3207] | 2026-12-18 | كان "طلب الذكاء الاصطناعي". TF: عنوان "AI Server Demand Sustains Memory Contract Price Increases"، و"GDDR7 demand ... continues to be driven primarily by AI chips"، و"GDDR7 output also remains limited as advanced-process capacity is increasingly allocated to applications such as server DRAM. These constraints are expected to keep graphics DRAM prices on an upward trajectory." و TS-3207: أسعار DDR5 "around a fivefold increase over the course of the AI boom" |
| الكرت غلا لأن ذاكرته غليت، مو لأنه صار أقوى | مؤكد (كخلاصة تحليل) | [TS-3207] | 2026-12-18 | تحليل TechSpot: الزيادة تساوي تقريباً خمسة أضعاف تكلفة الذاكرة بعد الهوامش، و NVIDIA و AMD يبيعون المعالج والذاكرة كحزمة ويحطون الهامش على الاثنين. الكروت نفسها ما تغيّرت |

## clip3 | rx9060xt-vs-rtx5060-old-cpu (23:00، amd-recipe): معتمد، 6 تعديلات

المصادر:
- **[TS-3193]** TechSpot / Hardware Unboxed، Steven Walton: The Best GPU for Budget PCs: CPU/GPU Scaling Tested (نُشر 2026-11-06، يعني 42 يوم قبل وقت التحقق و43 يوم قبل النشر: داخل الـ 60 يوم)
  https://www.techspot.com/review/3193-gpu-for-budget-pc-scaling-test/
- **[TS-3084]** TechSpot: How Far Behind is AMD? DLSS 4.5 vs FSR 4 Tested (2026-02-04)
  https://www.techspot.com/article/3084-nvidia-dlss-45-vs-amd-fsr-4/
- **[TS-3102]** TechSpot: Testing AMD FSR 4.1: Sharper Images, But DLSS Still Leads (2026-03-15)، أحدث مقارنة صورة
  https://www.techspot.com/article/3102-amd-fsr-41-tested/

تفاصيل الاختبار [TS-3193]: 10 ألعاب (War Thunder، Marvel Rivals، Space Marine 2، Hitman World of Assassination، Battlefield 6، Horizon Zero Dawn Remastered، Gears of War: E-Day، Hogwarts Legacy، Call of Duty: Modern Warfare 4، Stalker 2)، دقة 1080p، الكروت GeForce RTX 5070 و RTX 5060 و Radeon RX 9060 XT 8GB، المعالجات Ryzen 7 9800X3D و Ryzen 5 7600 (DDR5-6000) و Ryzen 5 5600 و Ryzen 5 5500 (DDR4-3600)، Windows 11 26H2، تعريف NVIDIA 621.01 و AMD Adrenalin 26.10.2. الإعدادات حسب كل لعبة (مثلاً War Thunder: High Quality preset)، وما تنذكر في الصوت. الرقم القديم والجديد من نفس الاختبار ونفس الألعاب، فما فيه تغيّر في قائمة الألعاب.

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| اختبار TechSpot في نوفمبر، 10 ألعاب | مؤكد | [TS-3193] | 2026-12-18 | datePublished 2026-11-06. "with 10 games, that's 360 benchmark passes" |
| الاختبار على 1080p و RX 9060 XT 8GB (على الشاشة بس) | مؤكد | [TS-3193] | 2026-12-18 | "we're concentrating on 1080p testing"، و"Radeon RX 9060 XT 8GB" في مواصفات النظام |
| مع Ryzen 5 5600: RX 9060 XT أسرع من RTX 5060 بـ 12% | مصحّح (الصياغة) | [TS-3193] | 2026-12-18 | "with the Ryzen 5 5600, the margin grew to 12%, a more statistically significant difference" (متوسط 10 ألعاب). قسم المتوسط يقول "up to 17% faster than the RTX 5060" (الأرجح الـ 1% lows)، فنقول 12% بس. الصياغة القديمة ما حددت أسرع من مين، وجات بعد سطر RTX 5070، فممكن ينفهم إنه أسرع من 5070 بـ 12% (وهذا رقم الـ 5500 مو الـ 5600). صارت "أسرع من RTX خمسين ستين" |
| مع Ryzen 5 5600: RX 9060 XT يعادل RTX 5070 | مؤكد | [TS-3193] | 2026-12-18 | "the RX 9060 XT was able to match the RTX 5070" |
| مع أسرع معالج (9800X3D) RTX 5070 يسبق بكثير، وهل الرقم على الكرتين؟ | مؤكد | [TS-3193] | 2026-12-18 | "the RTX 5070 is much faster than the RTX 5060 and RX 9060 XT, offering 36-39% more performance when paired with the Ryzen 7 9800X3D". الرقم على الكرتين، والصياغة الجديدة تربطه بـ RX 9060 XT ("اللي مع أسرع معالج يسبقه بكثير") |
| السبب: تعريف NVIDIA يحمّل المعالج شغل أكثر | مؤكد | [TS-3193] | 2026-12-18 | "Nvidia's CPU driver overhead issue". ويصير مع Intel بعد: "If you have an Intel CPU that delivers gaming performance similar to the Ryzen 5 5500, you're going to see comparable margins". (جزء من فرق Horizon Zero Dawn سببه PCIe x8 في RTX 5060، وما ينذكر) |
| مع أسرع معالج الفرق 2% (متقاربين) | مصحّح (الصياغة) | [TS-3193] | 2026-12-18 | "with the 9800X3D, we found the RX 9060 XT to be just 2% faster than the RTX 5060". كان "مع معالج حديث، ميزة AMD تنزل لاثنين بالمية"، بس مع Ryzen 5 7600 (حديث بعد) الفرق 8%. صارت "مع أسرع معالج، الاثنين متقاربين بفرق اثنين بالمية" (تحت 3% = متقاربين) |
| DLSS صورته أوضح (ميزة الطرف الثاني) | مؤكد | [TS-3084] + [TS-3102] | 2026-12-18 | TS-3084: "DLSS 4.5 typically delivers noticeably better image quality ... Nvidia remains in the lead when it comes to upscaling quality". TS-3102 (FSR 4.1): "DLSS 4.5 generally manages to deliver better clarity while also maintaining superior stability". "أوضح" مو "أسرع" |
| الحكم: معالجك قديم ← RX 9060 XT | مؤكد | [TS-3193] | 2026-12-18 | "if you have a lower-end CPU that you're not ready to upgrade, you're generally better off pairing it with a Radeon GPU, such as the RX 9060 XT" |
| الحكم: قوي وتبي DLSS ← RTX 5060 | مصحّح (الصياغة) | [TS-3193] + [TS-3102] | 2026-12-18 | كان "جديد". مع المعالج القوي الفرق 2% وDLSS صورته أوضح، فالحكم يطلع من الأرقام. "جديد" ما تنفع لأن مع 7600 الجديد AMD أسرع بـ 8% |

# أفكار دفعة 2026-12-23

> موظف الفكرة، رصد 2026-12-22 مساءً (الرياض). بدون Apify.
> **أسبوع وصفة AMD** (docs/strategy.md قسم 9): clip1 و clip2 = `explore`، و clip3 = `amd-recipe`.
> **بعد فجوة التشغيل** (logs/2026-12-21-to-22-gap.md): ما انشر شي من 12-20 لين 12-22. دفعة 12-20 انعتمدت في التحقق بس ما انشرت.
> **الدفعات السابقة في الأسبوع:**
> - **12-19 (انشرت):** زوج الوصفة RTX 5060 ضد RX 9060 XT (NVIDIA ضد AMD = 1 من 3). واختبارات الاستكشاف: هوك "اتهام لطيف" (clip1) وهوك "رقم صادم" (clip2).
> - **12-20 (ما انشرت):** اختبار هوك "نهي مباشر" وشكل "قبل وبعد" ما انعرضوا على أحد، فما انحسبوا. وزوج 5800X3D ضد 9800X3D ما انشر، فما انحسب.
> البيانات: إحصائيات Schedulin لحسابات تيربو بس (8 إلى 22 ديسمبر)، و WebSearch، وصفحات فتحتها فعلاً بـ `scripts/fetch_page.py` و curl. انفتحت: Microsoft Release Health، و ComputerBase (خمس صفحات)، و TechSpot، و Tom's Hardware (أربع مقالات)، و Windows Latest (ثلاث مقالات وأرشيف 4 أيام)، و AMD Release Notes، و PCGH، و TheFPSReview.
> ما اشتغل: WebFetch رجّع 403 لـ TechSpot (انفتح بـ fetch_page). Playboard طلب تسجيل دخول (خلصت الحصة)، فما فيه أرقام يوتيوب جديدة اليوم، والرقم الوحيد مأخوذ من رصد 12-19. و VideoCardz ما طلع في البحث.
> **المدة:** 25–35 ث، يعني 60–75 كلمة. بدون CTA في الكلام ولا بطاقة نهاية.
> "ط/ت/م" = طلب/توقيت/موشن. الدرجة = 0.4×ط + 0.3×ت + 0.3×م.

## ⚠️ لموظف التحقق: الأفكار الثلاث كلها من دفعة 12-20

الأفكار الثلاث نفسها اللي انعتمدت لدفعة 2026-12-20 وما انشرت بسبب الفجوة. **لازم ينعاد التحقق كامل من الصفر** (كل رقم وكل مسار وكل تاريخ)، ولا تعتمد على `pipeline/2026-12-20/clipN/factcheck.md` ولا `pipeline/2026-12-20/sources.md` إلا كمرجع للروابط.
- **clip1:** فتحت Release Health اليوم (2026-12-22). الحالة لسا **Mitigated** وآخر تحديث **2026-12-18 15:24 PT**، والنص ما تغيّر. افتحها مرة ثانية وقت التحقق لأنها ممكن تتغير. وإذا صارت Resolved، الزاوية تتغير.
- **clip2:** **انضاف دليل جديد** (ComputerBase، 2026-12-22): تعريفات Intel Arc B580. هذا يغيّر الخلاصة شوي (شوف تحت).
- **clip3:** نفس الاختبار (TechSpot 2026-12-09)، وانضاف سياق جديد لأسعار DDR5 (PCGH، ديسمبر 2026).
- **ملاحظة للمنسق:** `pipeline/2026-12-20/clip1/` فيه final.mp4 جاهز (ما انفحص). بعد التحقق، إذا ما تغيّر شي في الحقائق، المنتج يقدر يقرر يستفيد منه. القرار لهم، مو لي.

## الملخص

| المقطع | الوقت | الوسم | العنوان | الركيزة | الدرجة | الاختبار |
|---|---|---|---|---|---|---|
| clip1 | 17:00 | explore | تحديث ويندوز يوقف عند 99% ويفشل؟ لا تفرمت جهازك | مشكلة وحل | 7.4 (ط8 ت7 م7) | هوك "نهي مباشر" (لا تسوي…) |
| clip2 | 20:00 | explore | تعريف كرتك الجديد ما يسرّع كرتك… إلا إذا كان Intel Arc | كسر خرافة | 7.9 (ط7 ت9 م8) | شكل "قبل وبعد" (نفس الكرت بتعريف أول يوم وآخر تعريف) |
| clip3 | 23:00 | amd-recipe | AM4 انتهى؟ 5800X3D ضد 9800X3D | قرار شراء (الوصفة) | 7.7 (ط8 ت8 م7) | الوصفة: AMD ضد AMD (منصتين) |

**تنبيه للسكربت:** clip1 عن **تحديث ويندوز** (فشل التثبيت)، و clip2 عن **تعريف كرت الشاشة** (الأداء). في clip2 قل "تعريف"، ولا تقول "تحديث" لحالها. و clip3 عن المعالج والمنصة، فلا تدخل فيه كروت ولا تعريفات.

## أداء حسابنا (Schedulin، 2026-12-08 إلى 2026-12-22، حسابات تيربو بس)
- **المجموع:** انستقرام 24,257 ظهور و310 إعجاب و24 تعليق. تيك توك 14,655 ظهور و344 إعجاب و34 تعليق و72 مشاركة.
- **أعلى ظهور:** RTX 5070 ضد RX 9070 (الوصفة الأصلية) تيك توك **7,278** وانستقرام 3,053. وبعده UEFI (انستقرام 2,035 وتيك توك 1,957). ووصفة 12-19 (RX 9060 XT ضد RTX 5060): انستقرام 1,516 وتيك توك **1,088** (17 إعجاب، 0 تعليق). يعني ما وصلت حد الـ 5,000 للحين.
- **أعلى حفظ (انستقرام):** UEFI **50**، وصحة الـ SSD **47**، و RTX 5070 ضد RX 9070 22، و Power mode 18، و Task Manager 17، و Throttling 14، و Sticky Keys 13. يعني أغلب الحفظ لمسارات ويندوز.
- **اختبارات 12-19:** Power mode (هوك "اتهام لطيف") جاب تيك توك 178 بس، وانستقرام 1,247 و18 حفظ. وأسعار الكروت (هوك "رقم صادم") جاب تيك توك 630 ومشاركة وحدة.
- **الدرس:** مسار ويندوز لمشكلة طارئة = حفظ عالي (clip1). ومقاطع الكروت = أعلى ظهور تيك توك (clip2). والوصفة تحتاج زوج جديد بجمهور مختلف (clip3: منصتين AMD بدل كرتين).

---

## clip1 (17:00): تحديث ويندوز يوقف عند 99% ويفشل؟ لا تفرمت جهازك

- **الوسم:** explore
- **الاختبار:** صيغة هوك **"نهي مباشر"** (يبدأ بـ "لا…"). ما انعرضت ولا مرة: كانت اختبار 12-20 وما انشر. كل هوكاتنا المنشورة أسئلة أو ادعاءات. والباقي ثابت (مشكلة وحل + مسار أزرار رسمي)، عشان المتغير الوحيد يكون الهوك. مثال: "لا تفرمت جهازك عشان تحديث ويندوز." (≤ 7 كلمات).
- **الركيزة:** مشكلة وحل
- **الدرجات:** ط8 ت7 م7 = **7.4** (كانت 8.0 يوم 12-20. التوقيت نزل من 9 لـ 7 لأن آخر تحديث من مايكروسوفت كان 12-18 وأغلب التغطية بين 11 و18 ديسمبر. بس المشكلة مستمرة لين تحديث يصلحها)
- **إعادة من دفعة 12-20:** انعتمدت في التحقق يوم 12-19 وما انشرت. **الحقائق لازم تنعاد.**
- **الدليل:**
  - **المصدر الرسمي (انفتح اليوم 2026-12-22):** Microsoft Release Health لـ Windows 11 26H2: https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-26h2 . المشكلة "December 2026 security update might fail with error 0x800f081f"، الحالة **Mitigated**، آخر تحديث **2026-12-18 15:24 PT** (انفتحت 2026-12-11). النص: "Affected devices might successfully download the December update but encounter error 0x800f081f during installation. In some cases, installation might progress to 99% before failing. These devices had previously successfully installed the October 2026 preview update (KB5127936)". والحل: "Devices that encounter this issue now initiate an automatic repair through Windows Update"، وإذا ما انصلح: "Start > Settings > System > Recovery. Under Fix problems using Windows Update, select Reinstall now" و"without removing your apps, personal files, or settings". و"Next steps: Microsoft plans to resolve the problem … in a future Windows update". المتأثر: 26H2 و 25H2 و 24H2.
  - **التغطية (من نتائج بحث اليوم):** أكثر من 10 مواقع: TechRepublic: https://www.techrepublic.com/article/news-windows-11-december-2026-security-update-failure/ ، و Betanews: https://betanews.com/article/kb5135566-0x800f081f-windows-11-install-failures/ ، و Guru3D: https://www.guru3d.com/story/1-windows-11-december-security-update-fails-at-with-error-0x800f081f/ ، و BleepingComputer: https://www.bleepingcomputer.com/news/microsoft/microsoft-warns-update-failures-may-require-a-windows-reinstall/amp/ ، و Windows Report: https://windowsreport.com/microsoft-finally-acknowledges-windows-11-kb5135566-installation-issues-with-error-0x800f081f-shares-temporary-fix/ ، و Pureinfotech: https://pureinfotech.com/kb5135566-windows-11-installation-problems/ ، و Digital Citizen: https://www.digitalcitizen.life/windows-11-december-update-fails-at-99-on-some-pcs-with-microsoft-recommending-an-operating-system-repair/ ، و Wccftech: https://wccftech.com/microsoft-says-some-windows-11-users-may-have-to-reinstall-the-operating-system-just-to-get-security-updates-working-again/ ، و HelpDeskGeek: https://helpdeskgeek.com/windows-11-december-update-kb5135566-fails-99-percent-0x800f081f/ . ومن رصد 12-19: Windows Latest (18/12): https://www.windowslatest.com/2026/12/18/microsoft-warns-users-to-reinstall-windows-11-after-an-update-bug-accidentally-blocks-security-updates-since-december/ .
  - **من حسابنا:** أعلى حفظ عندنا كله مسارات ويندوز (UEFI 50، والـ SSD 47). ومقطع UEFI (عن تحديث ويندوز الجاي) جاب انستقرام 2,035 وتيك توك 1,957، وهو ثاني أعلى مقطع عندنا.
- **الزاوية:** التحديث يوصل 99% ويفشل مرة بعد مرة، وأول فكرة تجي على بال الواحد "أفرمت". بس مايكروسوفت نفسها تقول: ويندوز يحاول يصلح نفسه، وإذا ما صلح فيه زر يعيد تثبيت ويندوز **وبرامجك وملفاتك تبقى**.
- **نقاط لازم تنقال (2–3):**
  1. المشكلة رسمية: تحديث ديسمبر يوقف عند 99% ويفشل، في الأجهزة اللي نزّلت تحديث أكتوبر الاختياري.
  2. أول شي: Settings ← Windows Update ← Check for updates، وويندوز يحاول يصلح نفسه.
  3. ما انصلح؟ Settings ← System ← Recovery ← Fix problems using Windows Update ← Reinstall now، وبرامجك وملفاتك تبقى. والخلاصة: لا تضغط Reset this PC.
- **منع التكرار:** مقطع "الويندوز يحدّث وقت لعبك؟" (3/12) كان عن إيقاف التحديثات، و UEFI (16/12) عن متطلبات النسخة الجاية، وتجربة DISM/SFC (14/12) مسودة ما نزلت. هذا عن **فشل تثبيت تحديث ديسمبر وحله الرسمي**. لا تذكر DISM ولا SFC.
- **حقائق يثبتها موظف التحقق (من جديد):**
  - نص Release Health بالحرف: 0x800f081f، و"99%"، و KB5135566، والارتباط بـ KB5127936 (تحديث أكتوبر الاختياري)، والنسخ المتأثرة 24H2 و 25H2 و 26H2، و**الحالة وتاريخ آخر تحديث وقت التحقق** (اليوم: Mitigated، 2026-12-18). وإذا صارت Resolved أو نزل إصلاح، قل للمنسق قبل ما تعتمد.
  - الإصلاح التلقائي: الصياغة "ويندوز يحاول يصلح نفسه"، مو "أكيد ينحل".
  - المسار بالحرف: Settings > System > Recovery > Fix problems using Windows Update > Reinstall now، وإنه يحافظ على "apps, personal files, or settings". وإذا الخيار مو موجود، مايكروسوفت تحيل لصفحة "Fix issues by reinstalling the current version of Windows".
  - تحذير Reset this PC: يوم 12-20 صار من صفحة مايكروسوفت نفسها. تأكد منه مرة ثانية.
  - رمز 0x800f081f على الشاشة بس، مو في الصوت (تعديل تحقق 12-20).
  - **ممنوع:** ذكر ثغرات أو اختراق أو "تحديثات أمنية عشان الهكر" (سياسات تيك توك). وممنوع "أكيد ما يمسح شي" بدون "حسب مايكروسوفت". ونصيحة النسخة الاحتياطية قبل Reinstall now عادي تنقال.
- **فكرة بصرية:** كبسولة الهوك فوق. في النص لوح زجاجي فيه شريط تحميل يمشي لين 99% ويوقف، وتحته "0x800f081f" بالبرتقالي. بعدين أيقونة فرمتة (قرص عليه سهم دائري) تنشطب بخط برتقالي. بعدين مسار أزرار زجاجية في المنتصف: Settings ← Windows Update ← Check for updates (مفتاح ربط يلف = إصلاح تلقائي). بعدين المسار الثاني: Settings ← System ← Recovery ← Reinstall now، والزر يلمع، وجنبه 3 أيقونات (برامج، ملفات، إعدادات) عليها صح. ختام: زر "Reset this PC" رمادي عليه ✕ برتقالي. بدون شعار ويندوز.

---

## clip2 (20:00): تعريف كرتك الجديد ما يسرّع كرتك… إلا إذا كان Intel Arc

- **الوسم:** explore
- **الاختبار:** شكل **"قبل وبعد"**: نفس الكرت بتعريف أول يوم وبآخر تعريف، جنب بعض. ما انعرض ولا مرة (كان اختبار 12-20 وما انشر). الهوك من الصيغ المجربة (ادعاء يكسر معتقد)، والركيزة كسر خرافة، عشان الشي الجديد الوحيد هو الشكل. ويختلف عن clip1 في الركيزة (كسر خرافة ضد مشكلة وحل) وصيغة الهوك (ادعاء ضد نهي).
- **ليش مو وصفة:** المقارنة بين تعريفين **لنفس الكرت**، والخرافة عن التعريفات بشكل عام، والحكم عن **متى تحدّث** مو **وش تشتري**. **ممنوع تصيغها كـ NVIDIA ضد AMD ضد Intel** وممنوع حكم شراء ("خذ Intel"). الـ B580 قبل/بعد ثاني لكرت ثاني (استثناء)، مو منافس.
- **الركيزة:** كسر خرافة (أقوى فكرة اليوم، وقت الذروة)
- **الدرجات:** ط7 ت9 م8 = **7.9** (كانت 7.6 يوم 12-20. التوقيت طلع من 8 لـ 9 لأن ComputerBase نشر اليوم آخر جزء من السلسلة عن Intel Arc B580)
- **إعادة من دفعة 12-20 + دليل جديد:** الفكرة انعتمدت يوم 12-19 وما انشرت. **الحقائق لازم تنعاد**، وانضاف لها اختبار Intel.
- **الدليل:**
  - **الاختبار الأساسي (انفتح اليوم، datePublished 2026-12-18):** ComputerBase "So viel schneller ist die GeForce RTX 5070 Ti geworden": https://www.computerbase.de/artikel/grafikkarten/geforce-rtx-5070-ti-treiber-test.100677/ . الخلاصة (seite-8): "Der Launch-Treiber GeForce 572.47 arbeitet im Durchschnitt gleich schnell wie der aktuelle GeForce 621.24". والتعريف الأول "stürzt bei neuen Spielen gerne ab"، و DLSS 4.5 و Multi Frame Generation 6× بس مع التعريفات الجديدة، و"generell schneller sind die Blackwell-Karten seit dem Launch aber nicht geworden". أرقام seite-2 من رصد 12-19: 1440p بدون راي تريسنق 126.2 (أول تعريف) و 126.4 (آخر تعريف).
  - **نفس الشي مع AMD (datePublished 2026-12-14):** ComputerBase RX 9070 XT: https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-fine-wine-treiber-test.100542/ : الفرق "bei maximal einem Prozent" (من رصد 12-19).
  - **الجديد (انفتح اليوم، datePublished 2026-12-22):** ComputerBase "So viel schneller ist die Arc B580 geworden": https://www.computerbase.de/artikel/grafikkarten/arc-b580-treiber-test.100780/ . الخلاصة (seite-8): "Die Arc B580 legt im Test vom Launch- zum aktuellen Treiber um durchschnittlich 16 Prozent bei Rasterizer-Spielen und um satte 29 Prozent in Raytracing-Spielen zu"، و"ein deutlich anderes Bild als AMD Radeon RX 9070 XT und Nvidia GeForce RTX 5070 Ti". ونصيحتهم: "Anders als bei der Konkurrenz lautet bei Intel Arc … die Empfehlung, am besten immer den aktuellen Treiber aufzuspielen". التعريفات: 6257 (يناير 2025) و 8425 (يناير 2026) و 9175 (نوفمبر 2026)، و19 لعبة على 1080p.
  - **اللعبة الجديدة تفرق (من رصد 12-19 وتحقق 12-20):** TheFPSReview (RTX 5080، 2026-12-05): https://www.thefpsreview.com/2026/12/05/nvidia-geforce-game-ready-driver-2026-performance-review/5/ : الألعاب القديمة ما تتغير، و Forza Horizon 6 +20.2% (118.3 ← 142.2، 1440p).
  - **الطلب:** مقال B580 هو **الأكثر قراءة** في ComputerBase اليوم (قائمة "Meistgelesene Artikel"، 100%)، وفيه 57 تعليق. ومقال RTX 5070 Ti كان الأكثر قراءة يوم 12-19. ومن البنك: ‎@haytham_h1 "حل مشكلة الفريمات في كروت نفيديا" جاب 6,884 و259 حفظ (11/12). ومن حسابنا: مقاطع الكروت هي الأعلى ظهوراً في تيك توك (7,278 و1,088 و1,058).
- **الزاوية:** الكل يحدّث التعريف عشان "الفريمات". اختبار قرابة سنتين على نفس الكرت يقول: مع NVIDIA و AMD، بالمتوسط ولا فريم. بس Intel Arc غير: تعريفاتها رفعت الـ B580 بـ 16%. والسبب مو إن Intel أحسن: إن كروتها نزلت وتعريفاتها لسا ما نضجت (ComputerBase).
- **نقاط لازم تنقال (2–3):**
  1. قبل/بعد: RTX 5070 Ti بتعريف أول يوم 126 فريم، وبآخر تعريف بعد قرابة سنتين 126 (متوسط 1440p بدون راي تريسنق).
  2. الاستثناء: Arc B580 بآخر تعريف أسرع بـ 16%، و29% مع الراي تريسنق.
  3. الخلاصة: كرتك NVIDIA أو AMD؟ حدّث عشان الألعاب الجديدة والثبات، مو عشان القوة. Intel Arc؟ حدّث دايم. (Forza +20% اختياري إذا فيه كلمات).
- **منع التكرار:** مقطع 25/11 كان عن كتابة الـ SSD مع تعريفات GeForce 621.14 و621.24، فلا تذكر أرقام نسخ التعريفات في الصوت (قل "تعريف أول يوم" و"آخر تعريف"). ومقطع 8/12 كان شرح DLSS و FSR، فـ DLSS 4.5 اسم بس. وفكرة "ارجع للتعريف السابق" (البنك) ما تنحط بنفس اليوم.
- **حقائق يثبتها موظف التحقق (من جديد):**
  - أرقام ComputerBase seite-2 للـ RTX 5070 Ti (Performancerating 2560×1440 Rasterizer AVG): 126.2 و 126.4، والتعريفين 572.47 (فبراير 2025، أول تعريف عام) و 621.24 (نوفمبر 2026). **تعديل تحقق 12-20:** لا تكتب "20 لعبة" جنب 126 = 126 (المتوسط مو على 20). اكتب "متوسط 1440p بدون راي تريسنق".
  - أرقام الـ B580: +16% (Rasterizer) و +29% (Raytracing) من الخلاصة، **على 1080p** (الاختبار كله Full HD)، والتعريفات 6257 ← 9175. **انتبه:** 6257 هو تعريف إطلاق الـ B570 مو أول تعريف للـ B580 بالضبط ("nicht der allererste Intel-Treiber für die Arc B580")، فالصياغة "تعريف من أيام الإطلاق" أو "تعريف يناير 2025".
  - جملة ComputerBase إن الصورة عند Intel "deutlich anders" عن RX 9070 XT و RTX 5070 Ti، ونصيحة "حدّث دايم" لـ Intel بس.
  - إن تعريف أول يوم للـ 5070 Ti يطيح في الألعاب الجديدة (seite-8) إذا انذكر.
  - رقم Forza Horizon 6 (+20.2%) من جدول TheFPSReview إذا انذكر، بصياغة "زادت بتعريفات السنة".
  - **الصياغة:** "ما يزيد فريماتك بالمتوسط" مو "ما يفرق أبداً". وممنوع "لا تحدّث". وممنوع "Intel أحسن" أو "تعريفات NVIDIA و AMD سيئة". والسبب حسب ComputerBase إن Intel كان عندها نقص في التعريفات وقت الإطلاق ("Nachholbedarf").
  - بدون أي أداة غير رسمية.
- **فكرة بصرية:** كرت شاشة زجاجي في المنتصف (بدون شعار) وتحته لوحين "قبل" (تعريف أول يوم) و"بعد" (آخر تعريف). شريطين يطلعون جنب بعض ويوقفون بنفس الطول، وفوقهم "126" و"126" وعلامة "=" بالبرتقالي. بعدين الكرت يتبدل بكرت ثاني مكتوب عليه "Arc B580" (نفس الشكل، لون ثاني): الشريط "بعد" يطول ويطلع "+16%" بالبرتقالي، وتحته سطر صغير "+29% مع الراي تريسنق". ختام: كبسولتين "NVIDIA و AMD ← حدّث للألعاب الجديدة والثبات" و"Intel Arc ← حدّث دايم". بدون شعارات ولا ألوان الشركات.

---

## clip3 (23:00): AM4 انتهى؟ 5800X3D ضد 9800X3D

- **الوسم:** amd-recipe
- **الركيزة:** قرار شراء (الوصفة)
- **الدرجات:** ط8 ت8 م7 = **7.7** (نفس درجة 12-20)
- **إعادة من دفعة 12-20:** انعتمدت يوم 12-19 وما انشرت. **الحقائق لازم تنعاد.**
- **الدليل:**
  - **الاختبار (انفتح اليوم بـ fetch_page، datePublished 2026-12-09، عمره 13 يوم):** TechSpot (Hardware Unboxed) "AM4 vs. AM5: Is the Upgrade Worth It Yet?": https://www.techspot.com/review/3206-amd-am4-vs-am5-upgrade/ . Ryzen 7 5800X3D (DDR4-3600) ضد Ryzen 7 9800X3D (DDR5-6000)، متوسط 14 لعبة على 1080p مع RTX 5090، ومعها نقاط مرجعية لـ RTX 5090 و RX 9070 XT و RX 9060 XT على 1080p و1440p و4K.
  - **الفيديو (من رصد 12-19، Playboard):** فيديو Hardware Unboxed "AM4 vs. AM5" (2026-12-02) كان **حوالي 346 ألف مشاهدة** يوم 12-19: https://playboard.co/en/channel/UCI8iQa1hv7oV_Z8D35vVuSg (اليوم Playboard طلب تسجيل دخول، فما قدرت أحدّث الرقم). وفي strategy.md: "High End AM4 or Budget AM5?" (Zach's Tech Turf Shorts) جاب 313 ألف.
  - **التوقيت (ت8):** PCGH (RAM barometer ديسمبر 2026، انفتح اليوم): https://www.pcgameshardware.de/RAM-Hardware-154108/Specials/DDR5-prices-December-2026-RAM-barometer-1562045/ : أسعار DDR5 في أعلى مستوى، و32GB DDR5-6000 تبدأ من حوالي 470 يورو، و"Those who already have 32 GiB or more are best advised to wait out the memory crisis". و Windows Latest (12-22، انفتح): طقم Corsair 32GB DDR5 كان $89.99 في يناير 2025 وصار $509.99 في Newegg: https://www.windowslatest.com/2026/12/22/given-where-we-are-with-ram-prices-microsoft-says-windows-11-gaming-upgrades-will-target-your-current-pc-and-steam-games-could-load-faster-next-year/ . يعني الانتقال لـ AM5 يعني رام DDR5 غالية، وهذا يخلي سؤال "أبقى على AM4؟" حار. (الأسعار سياق بس، **ما تنقال في المقطع**.)
  - **من حسابنا:** الوصفة الأصلية 7,278 تيك توك. ووصفة 12-19 (كروت NVIDIA ضد AMD مرة ثانية) جابت 1,088، فالزوج الجديد (منصات بدل كروت) يختبر جمهور ثاني.

### شروط الوصفة (سطر لكل شرط)
1. **طرفين لهم جمهور:** منصة AM4 (Ryzen 7 5800X3D مع DDR4) ضد منصة AM5 (Ryzen 7 9800X3D مع DDR5). كل لاعب عنده AMD عنده واحد منهم، وجمهور AM4 كبير لأنها أرخص منصة.
2. **الخرافة بكلام الناس:** "AM4 انتهى، لازم تنقل AM5" (أو "AM4 مات"). الهوك: "AM4 انتهى؟ مو دقيق." (≤ 7 كلمات).
3. **اختبار منشور في آخر 60 يوم:** TechSpot / Hardware Unboxed، **2026-12-09** (عمره 13 يوم، صالح لين 2027-02-07): https://www.techspot.com/review/3206-amd-am4-vs-am5-upgrade/
4. **رقم يقلب المتوقع (قبل الثانية 15، بالبرتقالي):** في Call of Duty: Modern Warfare 4 على Extreme، حتى مع RTX 5090، **نفس متوسط الفريمات** (TechSpot: "switching over to the Extreme preset neutralized the margins for the average frame rate"). وعلى 4K الـ 5800X3D شغّل حتى RTX 5090 لآخره في 007 First Light على Ultra. على الشاشة: "=" بالبرتقالي.
5. **ميزة الطرف الثاني (إنصاف):** لما اللعبة تعتمد على المعالج، الـ 9800X3D أسرع بحوالي 40% ("around 40% faster … in CPU-bound gaming"). متوسط 14 لعبة: +33–35% بالمتوسط، و+43–48% في أبطأ اللحظات (1% lows).
6. **حكم مشروط (آخر جملة):** "تلعب بإعدادات عالية على 1440p أو 4K؟ خلك على AM4. تبي أعلى فريمات لشاشة سريعة؟ خذ AM5." والمقطع يخلص عندها.

- **الشركتين:** AMD ضد AMD (منصتين). المنشور هالأسبوع: NVIDIA ضد AMD = 1 (12-19). بعد هالمقطع: AMD ضد AMD = 1، و NVIDIA ضد AMD تبقى 1 من 3. والزوج ما انشر قبل (12-20 ما نزلت).
- **الزاوية:** الكل يقول AM4 انتهى. بس الـ 9800X3D أجدد بجيلين وأسرع بالثلث بس بالمتوسط، وفي الألعاب الثقيلة على الكرت أو على 4K الفرق يختفي. القرار حسب **وش تلعب وعلى أي دقة**، مو حسب عمر المنصة.
- **نقاط لازم تنقال (2–3):**
  1. الرقم المقلوب: في CoD MW4 على Extreme نفس متوسط الفريمات، حتى مع RTX 5090.
  2. ليش: على إعدادات ودقة عالية الكرت هو الحد، مو المعالج.
  3. الإنصاف + الحكم: في الألعاب اللي تعتمد على المعالج AM5 أسرع بحوالي 40%. فالحكم حسب لعبك.
- **الكابشن (للسكربت):** أول سطر الهوك، بعده الأرقام (CoD MW4 Extreme: نفس المتوسط ← متوسط 14 لعبة: 9800X3D أسرع بالثلث تقريباً، وأبطأ اللحظات +43%)، وميزة AM5 (الألعاب اللي تعتمد على المعالج)، والمصدر "TechSpot / Hardware Unboxed (ديسمبر 2026)". يختم بسؤال هوية: "AM4 ولا AM5؟ 👇". هاشتاقات: ‎#5800X3D ‎#9800X3D ‎#AM4 ‎#AM5 ‎#Ryzen.
- **منع التكرار:** 19/12 كان كروت (RTX 5060 ضد RX 9060 XT) مع معالج قديم، و11/12 توازن القطع بشكل عام، و15/12 شرايح الرام، و17/12 أسعار الرام. هذا **معالجين ومنصتين** باختبار محدد. لا تدخل في أسعار الرام، ولا تذكر GTA أبداً (TechSpot عنده مقال 17/12 عن AM4 باسم GTA 6، **لا تستخدمه**، و TheFPSReview لخّصه 12-19).
- **حقائق يثبتها موظف التحقق (من جديد):**
  - CoD MW4: على Basic الـ 9800X3D أسرع بـ 12% بالمتوسط و41% في 1% lows، وعلى Extreme "neutralized the margins for the average frame rate" بس 1% lows لسا +18%. فالصوت يقول "نفس **متوسط** الفريمات" بس (تعديل تحقق 12-20).
  - "كول أوف ديوتي" في الصوت، والشاشة "CoD MW4" (تعديل تحقق 12-20).
  - 007 First Light: "the AM4 processor was able to max out the RTX 5090 at 4K, at least when using the Ultra settings".
  - متوسط 14 لعبة: Medium +35% (1% lows +43%)، و Ultra +33% (1% lows +48%)، و"around 40% faster … in CPU-bound gaming". ويوم 12-20 صارت "بالثلث تقريباً" بدل 35%.
  - الاختبار على 1080p مع RTX 5090 (بيانات المعالج)، والنقاط المرجعية للكروت بالـ 1% lows.
  - **بدون أسعار**، وبدون "اشتر AM5 الحين" (TechSpot ما ينصح بالترقية الحين بسبب DDR5). وبدون لغة تعصب.
  - نطق "RTX خمسين تسعين": شيّكه على تفريغ whisper (pronunciation.md).
- **فكرة بصرية:** لوحين زجاجيين بمسافة وحدة: شريحة معالج بنفسجية "5800X3D" وتحتها "AM4 · DDR4"، وشريحة زرقاء "9800X3D" وتحتها "AM5 · DDR5" (بدون شعارات ولا أحمر). كبسولة الهوك فوق. بعدين لوح لعبة (أيقونة هدف مبسطة، "CoD MW4 · Extreme"): شريطين يطلعون ويوقفون بنفس الطول و"=" بالبرتقالي. بعدين لوح "4K": كرت RTX 5090 مرسوم، وسهم من الـ 5800X3D يعبّيه لآخره. بعدين لوح إنصاف: "ألعاب تعتمد على المعالج" والشريط الأزرق يطول "+40%". ختام: كبسولتين متقابلتين "إعدادات عالية · 1440p · 4K ← AM4" و"فريمات عالية لشاشة سريعة ← AM5".

### مرشحات الوصفة (3 غير المختارة)

| المرشحة | الزوج | الاختبار | ط/ت/م | الدرجة | ليش ما انختارت |
|---|---|---|---|---|---|
| الـ Ti أقوى بمراحل؟ RX 9070 XT ضد RTX 5070 Ti | RX 9070 XT ضد RTX 5070 Ti | ComputerBase **2026-11-27** (20 لعبة): https://www.computerbase.de/artikel/grafikkarten/radeon-rx-9070-xt-geforce-rtx-5070-ti-benchmark-2026.100412/ . 1440p: أبطأ اللحظات **103.1 ضد 102.7** (تعادل)، والمتوسط الـ Ti +4%. مع الراي تريسنق الـ Ti +5% (1440p) و+9% (4K) | 8/6/8 | 7.4 | التوقيت نزل (عمر الاختبار 25 يوم). ونفس الكرتين اللي في clip2 (اختبارات تعريفاتهم)، وتصير NVIDIA ضد AMD 2 من 3 |
| 7900 XTX انتهى؟ ضد RX 9070 XT | RX 7900 XTX ضد RX 9070 XT | TechSpot **2026-12-02** (FSR 4.1): https://www.techspot.com/review/3204-radeon-9070-xt-vs-7900-xtx-fsr-upscaling-performance/ (واختبار 51 لعبة 2026-10-28 يطلع من النافذة 12-27) | 5/6/7 | 5.9 | جمهور 7900 XTX صغير، ونفس الشركة مرتين ورا بعض |
| لينكس ما يصلح للألعاب؟ Windows 11 ضد Linux مع Radeon | Windows 11 ضد Linux (CachyOS) | ComputerBase **2026-12-01**: https://www.computerbase.de/artikel/grafikkarten/linux-windows-11-gaming-benchmarks-2026-q4.100283/ . مع Radeon بدون راي تريسنق: 1440p "exakt identisch" | 4/7/6 | 5.5 | جمهور لينكس صغير عندنا، والمقال فيه كلام كثير عن أنظمة الحماية (كلمات حساسة) |

**دورت على Intel ضد AMD (العدّاد 0 هالأسبوع) وما لقيت اختبار في آخر 60 يوم:** Tom's Hardware 270K Plus ضد 7700X3D (2026-08-09) و270K Plus ضد 7800X3D (2026-04-25)، و TechSpot 5800X3D ضد 12900K (أبريل 2026)، كلها برا النافذة. واختبارات Windows 10 ضد Windows 11 من 2025 وبداية 2026.

---

## المرشحات اللي ما انختارت للاستكشاف (راحت للبنك)

| العنوان | الركيزة | ط/ت/م | الدرجة | ليش ما انختارت |
|---|---|---|---|---|
| يوتيوب يقطّع ويعيد نفسه بعد تعريف AMD الجديد؟ ارجع للي قبله ⏳ | مشكلة وحل | 7/9/8 | 7.9 | **تعادلت مع clip2**، بس الاثنين عن تعريفات الكروت ورسالتهم تتعارض بنفس اليوم (واحد يقول "ارجع للقديم" والثاني "حدّث للثبات"). ولو حطيتها clip1، clip2 لازم يكون فكرة ما لها علاقة بالتعريفات (أعلاها 6.9)، فالمجموع أقل (7.9 + 6.9 ضد 7.4 + 7.9). وجمهورها أضيق (أغلبه RX 7000)، و AMD ما أكدت الخلل. الأدلة: Adrenalin 26.12.1 (AMD، 16/12، انفتح: https://www.amd.com/en/resources/support-articles/release-notes/RN-RAD-WIN-26-12-1.html ، الخلل مو مذكور في Known Issues)، و Tom's Hardware (21/12، انفتح): https://www.tomshardware.com/pc-components/gpu-drivers/amds-latest-radeon-driver-reportedly-breaks-video-playback-on-rx-7000-and-some-rx-6000-gpus-a-forum-user-found-the-looping-bug-in-a-test-build-days-before-launch ، و TechPowerUp (19/12): https://www.techpowerup.com/355971/amd-adrenalin-26-12-1-bug-makes-videos-stutter-and-loop-on-radeon-rx-7000-cards ، و Notebookcheck: https://notebookcheck.net/AMD-Radeon-users-report-video-stuttering-and-looping-after-Adrenalin-26-12-1-update.1483789.0.html ، و Guru3D و Wccftech. الحل: الرجوع لـ 26.11.2، أو إطفاء Hardware acceleration في المتصفح |
| تخفيضات Steam: جهازك يشغّل اللعبة قبل تشتري؟ ⏳ (#2 في البنك) | قرار شراء / مشكلة وحل | 6/8/7 | 6.9 | أقل من clip1 و clip2. التخفيضات لين 4/1/2027 |
| شاشة OLED بتحترق؟ والحين صارت أرخص ⏳ (#13 في البنك، انحدّثت) | كسر خرافة (مجال جديد: شاشات) | 6/7/8 | 6.9 | أقل. التحديث: TheFPSReview (19/12، انفتح): https://www.thefpsreview.com/2026/12/19/the-fps-review-weekender-gta-6-on-pc-could-be-rough-for-ryzen-5-3600-owners-plus-9-more-hardware-reviews/ : MSI MAG OLED 271QPX32 (QD-OLED، 320Hz) بـ $519.99 مع **ضمان حرق 3 سنين**، و"OLED stops being a luxury purchase". (الصفحة فيها فقرة عن GTA، لا تستخدمها) |
| لابتوب 8GB رام في 2026؟ مايكروسوفت تقول أسرع 40% ⏳ | أخبار مشروحة / قرار شراء (مجال جديد: لابتوبات) | 6/8/7 | 6.9 | أقل، وكلمة "8GB" قريبة من مقطع 8GB VRAM (17/12). Windows Latest (20/12، انفتح): https://www.windowslatest.com/2026/12/20/what-is-this-2014-era-microsoft-is-pitching-8gb-windows-11-laptops-as-up-to-40-faster-at-multitasking-and-many-users-arent-buying-it/ |
| لابتوبك يطفي أو يسخن وهو مسكّر؟ ويندوز غيّر قاعدة السبات (#10 في البنك) | كيف يشتغل (مجال جديد: لابتوبات) | 6/7/7 | 6.6 | أقل درجة |
| Reflex 2 يقلل التأخير 35%… بشرط 70 فريم (#7 في البنك) | أخبار مشروحة | 7/5/7 | 6.4 | التوقيت نزل من 12-23 (حسب قاعدة البنك) |
| مستكشف الملفات تغيّر 15 مرة هالسنة: ضغطة الزر الأوسط | مشكلة وحل (اختصار) | 4/6/7 | 5.5 | الاختصارات لحالها ضعيفة عندنا. Windows Latest (21/12): https://www.windowslatest.com/2026/12/21/windows-11s-file-explorer-quietly-changed-in-15-ways-this-year-and-the-best-one-is-a-middle-click-trick-i-found-by-accident/ |
| ليش تعريف من Windows Update يخرّب جهازك؟ مايكروسوفت تسكّر ثغرة التعريفات 2027 | كيف يشتغل | 4/7/6 | 5.5 | شرح مجرد وصعب ينرسم، وكلمة "ثغرة" حساسة. Windows Latest (20/12، انفتح): https://www.windowslatest.com/2026/12/20/microsoft-confirms-drivers-that-skipped-its-tests-reached-windows-11-pcs-due-to-a-loophole-and-its-closing-it-in-2027/ |

## استُبعدت (من الرصد)

| الفكرة | السبب |
|---|---|
| RTX 3070 Ti رجع "رسمياً" وسعره قريب RTX 5060 (Tom's Hardware 18/12، انفتح) | في الصين بس، ومن لستات متاجر، وما هو في موقع Gainward نفسه، و NVIDIA ما أعلنت شي |
| DLSS على كروت Radeon (TechSpot 3210 و PC Gamer، ديسمبر) | مود غير رسمي: ممنوع حسب سياسات تيك توك |
| Ryzen 5 3600 ضد 5800X3D (TechSpot 3208، 17/12) | الزاوية كلها عن GTA 6، و GTA ممنوعة من قيد 15/12 |
| أداة مفتوحة المصدر ترفع حد الطاقة للابتوبات RTX 50، وأداة تصلح لابتوبات NVIDIA العالقة على 210 MHz (Tom's Hardware) | أدوات غير رسمية |
| Intel Nova Lake (Core Ultra 4000): مبردك القديم يركب، و DDR5-8000 (عناوين Tom's Hardware، المقال الأول منشور 4/12) | منتج ما انطلق (الإطلاق المكتبي مشاع آخر فبراير 2027 حسب strategy.md). ما فتحت المقالات، العناوين بس |
| مبرد Corsair Nautilus II يقطّر ماي وانسحب من المتاجر (عنوان Tom's Hardware، datePublished 7/12) | عمره أسبوعين، ومنتج واحد. ما فتحت المقال، العنوان والتاريخ بس |

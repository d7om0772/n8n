# أفكار دفعة 2026-12-16

> موظف الفكرة، رصد 2026-12-15 (مساء الرياض). بدون Apify. البيانات: إحصائيات Schedulin لحساباتنا (1 إلى 15 ديسمبر)، و WebSearch، وصفحات فتحتها بـ `scripts/fetch_page.py` و WebFetch (VideoCardz، Tom's Hardware، BleepingComputer، Microsoft Support، Windows Insider Blog، Microsoft Release Health، Club386، NoobFeed، HelpDeskGeek، TechBriefly، Trendblog، PC Guide).
> ما اشتغل: صفحات 3DCenter و Pureinfotech و Windows Report و HotHardware رجّعت 403، فاعتمدت على عناوينها في نتائج البحث وعلى المصادر اللي انفتحت. نتائج يوتيوب في البحث ما فيها أرقام مشاهدات هالمرة.
> تنبيه: تيك توك ‎@.torbo موقوف لين 2026-12-18 20:30 (config/settings.json)، فأرقام انستقرام هي المؤشر الأوضح هالأسبوع.
> "ط/ت/م" = طلب/توقيت/موشن. الدرجة = 0.4×ط + 0.3×ت + 0.3×م.
> **تحديث 2026-12-15 (بعد التحقق):** clip1 الأول (خلل بلوتوث Hands-Free) رُفض لأنه يناقض مصدر مايكروسوفت، وانحط بداله فكرة SSD من بنك الاحتياط (#6) بدون بحث موسّع: فتحت صفحة Microsoft Support الرسمية ومقال Tom's Hardware، وسحبت أعلى المنشورات حفظاً من Schedulin عشان فحص التكرار.

## الملخص

| المقطع | الوقت | العنوان | الركيزة | الدرجة |
|---|---|---|---|---|
| clip1 | 17:00 | SSD حقك كم باقي من عمره؟ ويندوز يقولك من الإعدادات (بديل، من البنك) | مشكلة وحل | 7.6 (ط7 ت8 م8) |
| clip2 | 20:00 | ويندوز 11 الجاي ما بيشتغل على Legacy BIOS: شيّك جهازك في 10 ثواني | أخبار مشروحة (مع فحص عملي) | 8.6 (ط8 ت10 م8) |
| clip3 | 23:00 | RTX 5070 ولا RX 9070؟ حجة "AMD ضعيف بالراي تريسنق" صارت قديمة | قرار شراء / كسر خرافة | 7.3 (ط7 ت7 م8) |

## أداء حسابنا (Schedulin، 2026-12-01 إلى 2026-12-15، حسابات تيربو بس)
- انستقرام: 10,822 ظهور، 145 إعجاب، 6 تعليقات. تيك توك (منشورات الفريق بس): 429 ظهور و13 إعجاب.
- أعلى مشاهدات انستقرام: الشاشة السوداء 1,819 (34 حفظ)، تنظيف القرص C 1,351 (27 حفظ)، DLSS و FSR 1,320، وش يصير داخل البي سي 1,310، تجميعة 3000 ريال 1,304، المايك وقت القيم 1,295 (10 حفظ). Task Manager (15/12) جاب 692 مشاهدة و10 حفظ في أقل من يوم.
- الدرس: **مشكلة طارئة + حل من الإعدادات** هي اللي تنحفظ (أعلى 3 في الحفظ كلها مشكلة وحل). وشرح "كيف يشتغل" و DLSS/FSR جابوا مشاهدات عالية بس حفظ قليل.

---

## clip1 (17:00): SSD حقك كم باقي من عمره؟ ويندوز يقولك من الإعدادات

> **بديل (2026-12-15 مساءً):** الفكرة الأولى (خلل بلوتوث Hands-Free بعد تحديث ديسمبر) رُفضت في التحقق لأنها تناقض مايكروسوفت: الخلل يخص اتصال الكمبيوتر بالجوال (HFP-HF)، والسماعات ما تأثرت. التقرير: `clip1/factcheck-rejected-1.md`. هذي أعلى فكرة "مشكلة وحل" في بنك الاحتياط بعد استبعاد الرام وموضوعَي clip2 و clip3. ملفات `clip1/script.md` و`voice.txt` و`factcheck.md` الحالية تخص الفكرة المرفوضة، وتنكتب من جديد.

- **الركيزة:** مشكلة وحل (فحص عملي من الإعدادات)
- **الدرجات:** ط7 ت8 م8 = **7.6** (كانت 7.2 في البنك بـ ط6، وارتفع الطلب لأن مقطعنا من نفس المسار Settings ← System ← Storage هو ثاني أعلى حفظ عندنا، تحت)
- **الدليل:**
  - **المصدر الرسمي (انفتح):** Microsoft Support "What to do if a storage device shows a critical warning in Windows": https://support.microsoft.com/en-us/windows/258e0042-e091-277d-5fa6-3c710fba70d7 . فيه المسار بالحرف وجدول "disk health attributes" (Estimated remaining life و Available spare و Temperature)، وإن "Windows only monitors NVM SSD and not SATA SSD or hard disk drives (HDD)".
  - **التوقيت (انفتح):** Tom's Hardware: أداة البرمجة بالذكاء الاصطناعي Antigravity من Google كانت تعيد كتابة ملفات السجل كاملة مع كل تحديث لمهمة بالخلفية. أول بلاغ (GitHub) قال إنها كتبت 287GB في حوالي 3 ساعات ونص، ومستخدم ثاني قال إنها أكلت 20% من عمر الـ SSD حقه. والإصلاح في Antigravity App v2.40.1 و CLI v1.5.31 (14 و15 ديسمبر): https://www.tomshardware.com/tech-industry/artificial-intelligence/googles-antigravity-ai-tool-patched-after-it-was-caught-writing-287gb-to-an-ssd-in-3-5-hours-ate-20-percent-of-a-drives-lifespan-excessive-writes-and-rewrites-attributed-to-background-task-tracking . ونفس المقال يقول إن تعريفات NVIDIA و AMD انتُقدت في الشهور الأخيرة بنفس المشكلة، وإن الناس صاروا يهتمون بعمر الـ SSD مع غلاء أسعاره.
  - **وش يدور عليه الناس:** بحث "Drive health / Estimated remaining life" طلّع شروحات حديثة من Windows Central و Pureinfotech و Digital Citizen و BGR و ElevenForum، وسؤال في Microsoft Q&A عن تحذير SSD حرج (عناوين من نتائج البحث بس، ما فتحتها، وما ظهرت أرقام مشاهدات).
  - **من حسابنا (Schedulin، get_top_posts بالحفظ):** "المساحة ما تكفي للعبة الجديدة؟" (Settings ← System ← Storage) = 27 حفظ في انستقرام، ثاني أعلى حفظ بعد الشاشة السوداء (34). وحسب ملخص رصد أمس جاب 1,351 مشاهدة. بالمقابل مقطع M.2 جاب حفظ واحد، فالطلب 7 مو أعلى.
- **الزاوية:** كل SSD له عمر كتابة محدد، وبرامج عادية ممكن تاكل منه بالخلفية بدون ما تحس (مثال هالأسبوع: أداة كتبت 287GB في 3 ساعات ونص حسب بلاغ مطوّر، وانصلحت). الصادم إن ويندوز 11 نفسه يعرض لك "كم باقي من عمر الـ SSD" في الإعدادات، وأغلب الناس ما يدرون. مو تخويف: الحل فحص وتطمين ونسخة احتياطية إذا طلع تحذير.
- **منع التكرار:**
  - مقطع 25/11 (تعريفات GeForce تكتب زيادة على الـ SSD): لا تعيد قصة التعريفات ولا أرقامها. الخبر هنا مجرد "ليش الحين" في جملة وحدة، والمقطع عن الفحص.
  - "المساحة ما تكفي" (7/12) كان تنظيف المساحة بـ Storage Sense. هذا نفس قسم الإعدادات بس خيار ثاني (Advanced storage settings ← Disks & volumes)، فلا تعيد خطوات التنظيف.
  - "M.2 مو دايماً NVMe" (4/12): نذكر NVMe بس كشرط (الفحص يشتغل على NVMe بس)، بدون شرح الفرق من جديد.
  - **تنبيه للسكربت:** clip2 هاليوم صيغته "شيّك جهازك في 10 ثواني" (msinfo32). لا تستخدم نفس الصيغة ولا "10 ثواني" في هوك clip1. الأفضل هوك موقف أو سؤال: "الـ SSD حقك كم باقي من عمره؟".
- **نقاط لازم تنقال:**
  1. الـ SSD عمره بالكتابة مو بالسنين، وفيه برامج تكتب عليه بالخلفية. مثال هالأسبوع: أداة ذكاء اصطناعي للمبرمجين كتبت 287GB في حوالي 3 ساعات ونص حسب بلاغ مطوّر، وانصلحت بتحديث.
  2. ويندوز 11 يوريك صحته: Settings ← System ← Storage ← Advanced storage settings ← Disks & volumes ← اختر القرص ← Properties.
  3. تحت "Drive health": Estimated remaining life (تقدير العمر الباقي حسب الشركة المصنّعة)، و Available spare (المساحة الاحتياطية داخل الـ SSD، مو المساحة الفاضية عندك)، و Temperature.
  4. إذا طلع تحذير (Spare capacity is low أو Reliability is degraded أو Drive is set to read-only): مايكروسوفت تنصح تاخذ نسخة احتياطية من ملفاتك على طول.
  5. الفحص هذا لـ NVMe بس. إذا قرصك SATA أو هارديسك، ويندوز ما يعرض هالقسم. وتذكير يتحفظ: "Disks & volumes ← Properties ← Drive health".
- **حقائق يثبتها موظف التحقق:**
  - المسار بالحرف في ويندوز 11: Start > Settings > System > Storage > Advanced storage settings > Disks & volumes > Properties (Microsoft Support، الرابط فوق). وهل اسم القسم في الصفحة "Drive health" (الصفحة الرسمية تسميها "disk health attributes"، و"Drive health" من الشروحات مثل Windows Central و Pureinfotech). إذا ما ثبت الاسم، الصياغة: "انزل لقسم صحة القرص".
  - تعريف الخصائص الثلاث من الجدول الرسمي، وخصوصاً إن Estimated remaining life تقدير مبني على توقع الشركة، وإن الوصول لـ 0% "does not automatically mean device failure".
  - أنواع التحذير الثلاثة، ونصيحة "Back up your data".
  - "Windows only monitors NVM SSD and not SATA SSD or hard disk drives (HDD)".
  - أرقام Antigravity من Tom's Hardware: 287GB في حوالي 3.5 ساعة (أول بلاغ على GitHub)، و20% من عمر SSD (ادعاء مستخدم ثاني في منتدى Google). **انتبه:** العنوان يدمجهم، بس هم بلاغين منفصلين، فلا تنقال "أكلت 20% في 3 ساعات ونص". والإصلاح App v2.40.1 (14/12) و CLI v1.5.31 (15/12)، و Tom's Hardware يقول "Google appears to have addressed". الأفضل يكون الصوت "حسب بلاغ مطوّر" و"انصلحت بتحديث".
  - إذا انذكر TBW: تعريفه من صفحة رسمية لشركة SSD (Samsung أو Kingston أو WD). اختياري، ويمدي نقول "حد كتابة تحدده الشركة" بدون المصطلح.
  - **سياسات تيك توك:** الموضوع خلل برمجي في برنامج رسمي وانصلح، مو برنامج خبيث. ممنوع أي صياغة مثل "فيروس" أو "برنامج خبيث" أو "يسرق" أو "اختراق"، وممنوع رسم جمجمة أو تحذير مرعب. الشكل إيجابي: "شيّك صحته وخذ نسخة احتياطية".
- **فكرة بصرية:** شريحة M.2 زجاجية مرسومة بالكود (بدون شعار)، وفوقها شريط "عمر الكتابة" يخف كل ما نزلت عليه جزيئات بيانات، ومعه عدّاد "287GB / 3.5h" صغير بالبرتقالي. بعدين مسار أزرار زجاجية: Settings ← System ← Storage ← Advanced storage settings ← Disks & volumes ← Properties. لوح "Drive health" مبسط فيه 3 أسطر تتعبّى: Estimated remaining life (شريط نسبة)، و Available spare (شريط)، و Temperature (ميزان حرارة)، مع وسم "مثال" لأن الأرقام توضيحية. بعدين حالة تحذير برتقالية تتحول لأيقونة "نسخة احتياطية" بعلامة صح. ختام: كبسولتين: NVMe ✓ و SATA / HDD ✗. بدون شعار ويندوز ولا لقطات حقيقية للإعدادات.

---

## clip2 (20:00): ويندوز 11 الجاي ما بيشتغل على Legacy BIOS. شيّك جهازك في 10 ثواني

- **الركيزة:** أخبار مشروحة (مع فحص عملي يتحفظ). أقوى فكرة اليوم ووقت الذروة.
- **الدرجات:** ط8 ت10 م8 = **8.6**
- **الدليل:**
  - المصدر الرسمي: Microsoft Support "Legacy BIOS boot support removal from future Windows releases" (KB5142933، نُشر 12/12/2026): https://support.microsoft.com/en-us/servicing/os/windows/docs/2026/12/kb5143468-legacy-bios-boot-support-removal-from-future-windows-releases
  - Windows Insider Blog (14/12/2026): https://blogs.windows.com/windows-insider/2026/12/14/announcing-new-builds-for-11-december-2026/
  - تغطية 8 مواقع في 3 أيام: Tom's Hardware (15/12): https://www.tomshardware.com/software/windows/microsoft-removes-1980s-era-legacy-bios-support-in-windows-11-27h2-moving-to-uefi-only-to-support-modern-boot-protections ، و VideoCardz: https://videocardz.com/newz/microsoft-to-remove-legacy-bios-boot-support-from-windows-11-in-2027 ، و PC Guide (15/12): https://www.pcguide.com/news/microsoft-is-dropping-legacy-bios-boot-support-starting-with-windows-insider-builds-in-january-2027/ ، و Club386: https://www.club386.com/microsoft-ending-legacy-bios-support-windows-11-server/ ، و HotHardware: https://hothardware.com/news/microsoft-kills-legacy-bios-workarounds-windows-11 ، و Pureinfotech: https://pureinfotech.com/windows-11-27h2-end-legacy-bios-uefi-mandatory/ ، و Windows Report: https://windowsreport.com/microsoft-will-block-windows-11-insiders-on-legacy-bios-from-getting-new-builds-starting-january-2027/
  - بالعربي: بحثت "ويندوز 11 يوقف دعم Legacy BIOS 2027" وما طلع ولا مصدر عربي. فرصة نكون أول حساب سعودي يشرحه.
  - من حسابنا: الفحوصات العملية من الإعدادات هي اللي تنحفظ (الشاشة السوداء 34 حفظ، تنظيف القرص 27 حفظ في انستقرام).
- **الزاوية:** الخبر بحد ذاته صادم: "ويندوزك الجاي ممكن ما يشتغل على جهازك"، بس الحل فحص من 10 ثواني يعرّفك إذا أنت متأثر أو لا. والمفاجأة إن أجهزة جديدة تقدر تكون شغالة على Legacy (وضع CSM) بدون ما يدري صاحبها.
- **منع التكرار:** "وش يصير داخل البي سي من تضغط زر التشغيل؟" (10/12) شرح مراحل التشغيل. هذا خبر + فحص، فلا تعيد شرح مراحل التشغيل.
- **نقاط لازم تنقال:**
  1. مايكروسوفت أعلنت: نسخة ويندوز 11 الجاية تشتغل على UEFI بس، والأجهزة اللي تشتغل بوضع Legacy BIOS (أو CSM) ما تقدر تنزّلها ولا تترقى لها. البداية: نسخ Insider التجريبية من يناير 2027.
  2. ويندوزك الحالي ما يتأثر: يكمل يشتغل وتجيه تحديثات الأمان عادي حسب دورة دعمه، وما ينمسح أي شي من جهازك.
  3. الفحص: Win + R، اكتب msinfo32، وفي System Summary شوف BIOS Mode. إذا مكتوب UEFI أنت سليم، وإذا Legacy جهازك متأثر.
  4. أغلب الأجهزة من السنوات الأخيرة تدعم UEFI، ويمديك تحوّل لها. بس لا تغيّر إعدادات BIOS على طول: مايكروسوفت بتنزّل أداة وطريقة رسمية للتحويل قبل النسخة الجاية، وتنصح تراجع الشركة المصنّعة.
  5. تذكير يتحفظ: "msinfo32 ← BIOS Mode. UEFI تمام، Legacy انتبه."
- **حقائق يثبتها موظف التحقق:**
  - تاريخ الإعلان (صفحة الدعم: Original publish date 12/12/2026، ومدونة Insider: 14/12/2026)، و"January 2027" لنسخ Insider، و"the next version of Windows 11" للنسخة العامة. رقم 27H2 هو توقّع Tom's Hardware مو كلام مايكروسوفت، فلا ينقال إلا "النسخة الجاية".
  - إن "Existing Windows releases are not affected" و"No data is removed from any device".
  - خطوات الفحص بالحرف: Windows logo key + R ← msinfo32 ← OK ← System Summary ← BIOS Mode، و"Legacy" يعني متأثر و"UEFI" يعني لا.
  - إن الأجهزة اللي تدعم UEFI بس مضبوطة على CSM "can likely run the new releases after it is converted to UEFI"، وإن مايكروسوفت "plans to publish additional tooling and guidance".
  - **تحذير لازم يثبت:** إن تغيير BIOS من Legacy لـ UEFI بدون تحويل القرص (MBR إلى GPT) ممكن يخلي الويندوز ما يقلع. المرجع: صفحة MBR2GPT الرسمية في Microsoft Learn. إذا ما ثبت بالنص، نكتفي بـ "انتظر طريقة مايكروسوفت الرسمية أو راجع الشركة المصنّعة".
  - رسالة التثبيت: "The PC must use UEFI firmware (Legacy BIOS isn't supported)" (اختياري).
  - **ممنوع** أي ذكر لطرق تجاوز متطلبات ويندوز 11 أو "تثبيته على أجهزة غير مدعومة" (سياسات تيك توك: تجاوز الحمايات). مايكروسوفت نفسها تقول ما فيه طريقة مدعومة، فنكتفي بهذا بدون تفصيل.
  - السبب الرسمي (Secure Boot وحماية الإقلاع) ينقال بشكل إيجابي في جملة وحدة بس.
- **فكرة بصرية:** شاشة كمبيوتر زجاجية، وفوقها كبسولة "ويندوز 11 الجاي" ومعها بوابة فيها خانتين: UEFI ✓ (أزرق) و Legacy ✗ (برتقالي). بعدين لوح "Run" مبسط ينكتب فيه msinfo32 حرف حرف، ويفتح جدول زجاجي فيه سطر "BIOS Mode" يتلوّن: مرة UEFI بشارة خضراء، ومرة Legacy بشارة برتقالية. ختام: درع "ويندوزك الحالي سليم" وكبسولة "انتظر أداة التحويل الرسمية". بدون شعار ويندوز ولا لقطات حقيقية لواجهة النظام (رسم مبسط بالكود).

---

## clip3 (23:00): RTX 5070 ولا RX 9070؟ حجة "AMD ضعيف بالراي تريسنق" صارت قديمة

- **الركيزة:** قرار شراء (حكم) مع كسر خرافة
- **الدرجات:** ط7 ت7 م8 = **7.3**
- **الدليل:**
  - VideoCardz (9/12) "Radeon RX 9070 catches up with RTX 5070 in ray tracing after 21 months": https://videocardz.com/newz/radeon-rx-9070-catches-up-with-rtx-5070-in-ray-tracing-after-21-months
  - Club386 (9/12): https://www.club386.com/new-data-suggests-amd-rx-9070-matches-nvidia-rtx-5070-ray-tracing-performance/ ، و NoobFeed (10/12): https://www.noobfeed.com/hardware/amd-radeon-rx-9070-closes-rtx-5070-ray-tracing-gap ، و Hardware.com.br: https://www.hardware.com.br/tecnologia/radeon-rx-9070-finalmente-empata-rtx-5070-ray-tracing/
  - المصدر الأصلي: اختبارات PC Games Hardware (نوفمبر 2026، 15 لعبة) وتحليل 3DCenter: https://www.3dcenter.org/news/news-des-7-dezember-2026 (انفتح لي 403، فلازم موظف التحقق يفتحه أو يفتح صفحة PCGH).
  - في يوتيوب، البحث طلّع مقاطع مقارنة كثيرة بين الكرتين في 2026، منها "RTX 5070 vs RX 9070 XT in 2026 - This Comparison Shouldn't Exist…": https://www.youtube.com/watch?v=E8zWvmlOqHU و "RX 9070 vs RTX 5070 — The 1440p GPU I'd Buy": https://www.youtube.com/watch?v=1LwTM6RHMLE (ما ظهرت أرقام مشاهدات).
  - من حسابنا: مقطع DLSS و FSR جاب 1,320 مشاهدة في انستقرام، يعني مقارنات NVIDIA و AMD تجيب مشاهدات. وصيغة الحكم هي الأقوى عند ‎@slm9ny (strategy.md).
- **الزاوية:** أشهر سبب يقوله الناس عشان يختارون RTX 5070 هو "الراي تريسنق". الجديد: بعد 21 شهر من الإطلاق، اختبارات PCGH الجديدة تقول RX 9070 صار متعادل معه في الراي تريسنق، وأسرع منه شوي على 1440p. بس NVIDIA لسا متقدمة في الـ path tracing الثقيل. يعني القرار صار على السعر والميزات، مو على "AMD ضعيف".
- **نقاط لازم تنقال:**
  1. وقت الإطلاق (مارس 2025): RTX 5070 كان أسرع في الراي تريسنق بحوالي 9.9% على 1080p و8.7% على 1440p (PCGH).
  2. اختبارات نوفمبر 2026 (15 لعبة): الفرق على 1080p صار 1.1% بس لـ NVIDIA، وعلى 1440p RX 9070 صار أسرع بـ 1.4%، وفاز في 8 ألعاب من 15.
  3. السبب مو بس التعريفات: الألعاب الجديدة وتحديثاتها غيّرت النتيجة كمان (PCGH و 3DCenter يقولونها بنفسهم).
  4. وين NVIDIA لسا تتفوق: الـ path tracing الثقيل وميزاتها (DLSS). ووين AMD تتفوق: الرام حق الكرت (16GB مقابل 12GB).
  5. الحكم اللي يتحفظ: "على 1440p والسعر متقارب: RX 9070. تبي path tracing أو DLSS: RTX 5070. وقارن السعر عندك قبل تدفع."
- **حقائق يثبتها موظف التحقق:**
  - أرقام PCGH/3DCenter: 9.9% و8.7% (مارس 2025)، و1.1% لـ NVIDIA على 1080p و1.4% لـ AMD على 1440p (نوفمبر 2026)، و8 من 15 لعبة. انتبه: Club386 يكتب الأساس "مارس 2026" والصحيح مارس 2025 (إطلاق الكرتين)، فخذ التاريخ من المصدر الأصلي.
  - إن مجموعة الألعاب تغيّرت، فالمقارنة "مو 100% نفس الاختبار".
  - تفوّق NVIDIA في الـ path tracing: من مراجعة معروفة (TechSpot أو PCWorld أو صفحة Pathtracing في PCGH). وإذا ما فيه رقم حديث، نقولها بدون رقم.
  - VRAM الرسمي: RTX 5070 = 12GB GDDR7 (NVIDIA)، و RX 9070 = 16GB GDDR6 (AMD).
  - السعر الرسمي وقت الإطلاق $549 للاثنين (NVIDIA و AMD). سعرين بالكثير، أو بدون أسعار لأن أسعار الكروت الحين متقلبة (TechSpot يقول الكروت فوق السعر الرسمي بحوالي 50%).
  - صياغة الحكم لازم تكون مشروطة ("إذا السعر متقارب") ومبنية على الأرقام اللي فوق، مو رأي.
- **فكرة بصرية:** كرتين شاشة زجاجيين مرسومين بالكود (3 مراوح، بدون شعارات)، واحد أزرق "RTX 5070" وواحد بنفسجي "RX 9070" كنص. أشرطة مقارنة تتحرك: 2025 (شريط NVIDIA أطول بالبرتقالي "+8.7%") ثم 2026 (الشريطين يتساوون، و RX 9070 يتقدم شوي "+1.4%"). لوحة نتيجة "8 / 15". بعدين شرائح رام على الكرتين: 12GB مقابل 16GB. ختام: ميزان يتوازن، وكبسولتين: "1440p والسعر قريب ← RX 9070" و"Path tracing و DLSS ← RTX 5070".

---

## المرشحات اللي ما انختارت (انضافت أو تحدّثت في البنك)

| الفكرة | الركيزة | ط/ت/م | الدرجة | ليش ما انختارت |
|---|---|---|---|---|
| ليش طقم رام 32GB صار أغلى من RTX 5060؟ (البنك #1) | أخبار / قرار شراء | 8/8/8 | 8.0 | قاعدة البنك: ما نحط مقطع رام في اليوم اللي بعد مقطع رام (15/12 فيه مقطع الشرائح). تصلح من 17/12. دليل جديد: PCGH "DDR5 kit prices hit an all-time high in December 2026": https://www.pcgameshardware.de/RAM-Hardware-154108/Specials/DDR5-prices-December-2026-RAM-barometer-1562045/ |
| تشتري كرت الحين ولا تنتظر 2027؟ (البنك #2) | قرار شراء | 8/8/6 | 7.4 | فيه دليل جديد: Sapphire اليابان تنصح لا تتأخر بالشراء (VideoCardz 15/12): https://videocardz.com/newz/sapphire-tells-gamers-not-to-wait-too-long-to-buy-radeon-gpus . بس الخلاصة تعتمد على تقارير غير رسمية (تخفيض إمداد NVIDIA "reportedly") ورسالة Sapphire مبهمة، فما تنثبت من مصدر رسمي. ننتظر إعلان أسعار رسمي |
| شيّك صحة الـ SSD حقك من الويندوز (أداة AI أكلت 20% من عمر SSD في 3.5 ساعة) | مشكلة وحل / كيف يشتغل | 6/8/8 | 7.2 | **تحديث: انختارت بديل clip1 (7.6 بعد تحديث الطلب)، شوف قسم clip1.** وقت الرصد الأول: Tom's Hardware (15/12): Google Antigravity كتب 287GB على SSD في 3.5 ساعة وانصلح: https://www.tomshardware.com/tech-industry/artificial-intelligence/googles-antigravity-ai-tool-patched-after-it-was-caught-writing-287gb-to-an-ssd-in-3-5-hours-ate-20-percent-of-a-drives-lifespan-excessive-writes-and-rewrites-attributed-to-background-task-tracking . أضعف من الثلاث اليوم، ومقاطع SSD عندنا متوسطة (M.2 جاب 148 في انستقرام) |
| سماعتك البلوتوث صوتها يصير "مكالمة" أول ما تفتح المايك؟ (A2DP و Hands-Free) | كيف يشتغل / مشكلة | 7/6/8 | 7.0 | موضوع بلوتوث ثاني، فما انحط جنب clip1 الأول (تحديث: clip1 صار SSD، فالقيد انشال). مايكروسوفت تختبر حل لسماعات LE Audio بس (BleepingComputer و Windows Latest 22/11): https://www.windowslatest.com/2026/11/22/windows-11-will-stop-making-your-headphones-sound-like-a-phone-call-when-you-use-the-mic-after-years-of-complaints-but-only-on-newer-bluetooth-headsets/ |
| NVIDIA نزّلت Reflex 2 ويشتغل حتى على RTX 20 (البنك #3) | أخبار مشروحة | 7/7/7 | 7.0 | عمر الخبر صار أسبوع، واللعبة الوحيدة الحين The Finals. VideoCardz: https://videocardz.com/newz/nvidia-finally-launches-reflex-2-after-23-months-supports-all-geforce-rtx-gpus |
| تحديث ديسمبر يوقف عند 99% ويفشل (0x800f081f) | مشكلة وحل | 6/9/6 | 6.9 | مايكروسوفت لسا "Investigating" وما فيه حل رسمي (Release Health 26H2، آخر تحديث 11/12). نرجع له إذا نزل حل |
| ويندوزك 24H2 Home أو Pro؟ تحديثاته وقفت | مشكلة وحل | 5/5/8 | 5.9 | انتهى دعمه 13/10/2026 (BleepingComputer). موضوع دائم وأضعف |

## اللي استبعدته هالمرة
- **clip1 الأول (رُفض في التحقق):** "سماعتك البلوتوث وقفت مكالماتها أو اختفى المايك بعد تحديث ويندوز؟" (7.9). مايكروسوفت تقول الخلل في اتصال الكمبيوتر بالجوال (HFP-HF، مثل Phone Link) و"speakers and headphones are not impacted". ما رجّعته للبنك: زاوية Phone Link جمهورها ضيق، والحل انطلق من 11/12.
- **بدائل clip1 اللي ما انختارت من البنك:** "استلمت جهازك الجديد؟ لا توصل الشاشة بهالمنفذ" (7.2): كابشن مقطع 4/12 في Schedulin يقولها بالنص ("كيبل الشاشة لازم يكون في كرت الشاشة، مو في الماذربورد")، وفيها كرت شاشة جنب clip3. و"الفريمات تنزل بعد دقايق لعب؟" (7.2): تتداخل مع "جهازك صاير مثل الطيارة؟" (30/11، منحنى المراوح من BIOS و75°C حسب كابشنه في Schedulin) ومع "جهازك يطفي فجأة وسط اللعب؟" (25/11). وأفكار الرام (#1 و AM4/AM5) ممنوعة اليوم، و8GB VRAM و"تشتري كرت الحين" قرار شراء كروت قريب من clip3.
- كل أخبار GTA VI على PC (منافذ غير رسمية، محاكيات، "خلّصوها على PC"): قرصنة وتسريبات، ممنوعة حسب brand.md.
- ثغرات BIOS في كروت Radeon RX 7000 (VideoCardz): موضوع ثغرات أمنية، قريب من الاختراق.
- فكرة البنك "برنامج إضاءة رامات G.Skill فيه backdoor": برامج خبيثة، ممنوعة. انشالت من البنك.
- فكرة البنك "تحديث ديسمبر سكّر ثغرات مستغلة": صياغتها عن ثغرات واستغلال، وتتداخل مع clip1. انشالت من البنك.
- سعر RTX 5090 بـ $6,499 (مصدر واحد غير معروف)، وطلب رام وهمي بـ $35 وصل بدالها رام بـ $660 (قصة فردية، ورام): ما تنثبت من مصدر رسمي.

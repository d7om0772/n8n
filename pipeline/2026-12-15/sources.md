# المصادر: دفعة 2026-12-15

موظف التحقق. تاريخ الوصول لكل الروابط: 2026-12-14. كل رابط هنا انفتح وانقرأ محتواه.

## clip1: خلل عرض سرعة المعالج في Task Manager (معتمد، 0 تعديلات)

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| بعد تحديثات ويندوز الأخيرة، Task Manager يعرض سرعة المعالج غلط عند بعض الأجهزة | مؤكد | Microsoft Release Health، Windows 11 26H2 known issues: https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-26h2 | 2026-12-14 | "After installing the November 2026 non-security preview update (KB5132057) and later updates, some Windows devices might display an incorrect CPU speed in Task Manager." الحالة Confirmed، فُتح 2026-12-11. المتأثر: 26H2 و26H1 و25H2 و24H2. رقم KB غير مذكور في الصوت عمداً |
| السرعة تظهر ثابتة على رقم قليل | مؤكد | نفس صفحة Microsoft | 2026-12-14 | "remaining at its base frequency or displaying a fixed low value" |
| مايكروسوفت أكدت إنه خلل في العرض بس وما يأثر على الأداء | مؤكد | نفس صفحة Microsoft | 2026-12-14 | "strictly with the Task Manager reading and reporting of processor speed. It does not affect actual device or CPU performance." |
| برامج المراقبة الثانية تعرض السرعة تتغير طبيعي | مؤكد | نفس صفحة Microsoft | 2026-12-14 | "Other system monitoring tools might continue to report CPU frequency changes correctly." |
| مثال HWiNFO يعرض السرعة الصحيحة | مؤكد | Windows Latest (2026-12-12): https://www.windowslatest.com/2026/12/12/its-not-just-you-if-your-windows-11-pc-looks-underclocked-after-the-december-2026-update-its-a-task-manager-cpu-speed-bug-that-even-this-weeks-emergency-update-didnt-fix/ | 2026-12-14 | Task Manager ثابت على 1.15GHz وHWiNFO يعرض سرعات أعلى. وقارئ أكد نفس الشي مع CPU-Z وHWiNFO64. الخلل باقي بعد KB5135566 (8/12) وKB5143579 (10/12) |
| الإصلاح جاي في تحديث قادم | مؤكد | نفس صفحة Microsoft | 2026-12-14 | "a resolution for this issue, which is planned for a future Windows update" |
| لا تفك الجهاز ولا تغيّر BIOS عشان هالرقم | مؤكد (استنتاج آمن) | نفس صفحة Microsoft | 2026-12-14 | نصيحة تمنع إجراء، مبنية على "does not affect actual... CPU performance". ما فيها خطوة خطرة |

## clip2: GTA 6 على PC نسخة مسرّبة والتحميلات فيروسات (معتمد، تعديلين)

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| اللعبة نزلت على PS5 و Xbox بس | مؤكد | Rockstar Games الرسمي: https://www.rockstargames.com/VI | 2026-12-14 | المنصات: PlayStation 5 و Xbox Series X\|S، والصفحة مكتوب فيها "Out Now". ما فيه ذكر لـ PC |
| تاريخ الإطلاق 19/11/2026 (مو مذكور في الصوت) | مؤكد | IBTimes UK (2026-11-20): https://www.ibtimes.co.uk/gta-vi-pc-release-early-2027-report-1833680 | 2026-12-14 | "Grand Theft Auto VI launched worldwide on 19 November 2026 for PlayStation 5 and Xbox Series X\|S." |
| Rockstar ما أعلنت نسخة PC | مصحّح | IBTimes UK (نفس الرابط) + Decrypt: https://decrypt.co/383935/take-two-hits-gta-6-pc-port-leonida-takedown-3007-github-repos | 2026-12-14 | قبل: "ما أعلنت نسخة PC أبداً". بعد: "ما أعلنت نسخة PC للحين". النص: "The developer has not announced a PC version, PC price, storefront listing or system requirements." و Decrypt: "Rockstar has not announced a PC version of GTA 6." كلمة "أبداً" ممكن تنفهم "ما راح تنزل أبداً"، وهذا ما يثبت. إشاعة الربع الأول 2027 (GamesBeat) غير مذكورة |
| اللي في المقاطع مشروع غير رسمي مبني على نسخة مسرّبة | مؤكد | إشعار DMCA الرسمي في GitHub: https://github.com/github/dmca/blob/master/2026/11/2026-11-24-take-two.md + Decrypt | 2026-12-14 | المشروع Leonida: "Native PC Recompilation Of The Xbox Version". الإشعار: "stolen game files from an Xbox Series build of Grand Theft Auto VI were publicly distributed" في 20/11/2026 |
| Take-Two شالته من GitHub بشكوى حقوق | مؤكد | نفس إشعار GitHub + Decrypt | 2026-12-14 | DMCA بتاريخ 2026-11-24، وGitHub طبّقها على "the entire network of 3,007 repositories". الرقم غير مذكور في الصوت |
| شركات الحماية لقت في روابط التحميل برامج تسرق الباسووردات | مؤكد | Huntress (2026-12-10): https://huntress.com/blog/gta-vi-malware + Malwarebytes (2026-08-24): https://www.malwarebytes.com/blog/threat-intel/2026/08/fake-gta-6-extended-look-and-demo-sites-deliver-an-infostealer + TechRadar (2026-12-12): https://techradar.com/pro/security/fake-gta-vi-pc-installers-seen-distributing-infostealers-and-backdoors | 2026-12-14 | Huntress: infostealers تسحب "browser passwords and session cookies". Malwarebytes: مثبّت gta6_installer.exe فيه Vidar يسرق الباسووردات المحفوظة. "شركات" بالجمع صحيحة (شركتين على الأقل) |
| ... و حسابات Steam | مؤكد | Huntress (نفس الرابط) + TechRadar | 2026-12-14 | Huntress الحالة 1: "Steam and Roblox sessions" |
| ملف 113GB طلع تقريباً كله أصفار وفيه فيروس صغير | مصحّح (نسبة للمصدر) | TechRadar: https://techradar.com/pro/of-course-this-fake-gta-vi-iso-download-is-malware-testers-reveal-113gb-download-is-99-99-empty-zeroes-with-a-tiny-virus-attached | 2026-12-14 | ISO حجمه 113GB، 99.99% "empty zeroes" وحوالي 50KB كود ضار. TechRadar نفسها تقول إن التحقق المستقل محدود (المصدر باحث على X)، فصار الكلام منسوب: "وحسب TechRadar، فيه ملف..." |
| إذا شغّلت ملف مشبوه: افصل النت وغيّر باسووردك من جهاز ثاني | مؤكد | Huntress (نفس الرابط) + Malwarebytes (نفس الرابط) | 2026-12-14 | Huntress: افصل الجهاز المصاب عن الشبكة، وغيّر كلمات المرور من جهاز ثاني نظيف. Malwarebytes: "change passwords from a clean device" |
| القاعدة: شيّك المنصات من الموقع الرسمي | مؤكد | Malwarebytes (نفس الرابط) | 2026-12-14 | "Get official content only from Rockstar's channels or major storefronts" |

## clip3: شريحة رام وحدة ولا شريحتين (معتمد، 0 تعديلات)

| الادعاء | الحكم | المصدر | تاريخ الوصول | ملاحظة |
|---|---|---|---|---|
| أغلب أجهزة القيمنق فيها قناتين للذاكرة | مؤكد | AMD Ryzen 9 9950X (AM5): https://www.amd.com/en/products/processors/desktops/ryzen/9000-series/amd-ryzen-9-9950x.html + Intel Core Ultra 9 285K (ARK): https://www.intel.com/content/www/us/en/products/sku/241060/intel-core-ultra-9-processor-285k-36m-cache-up-to-5-70-ghz/specifications.html | 2026-12-14 | AMD: "Memory Channels 2" (من HTML الصفحة). Intel: 2 memory channels، DDR5 لين 6400 MT/s |
| شريحة وحدة = قناة وحدة ونص عرض النطاق | مؤكد | Tom's Hardware، اختبار Single-DIMM DDR5: https://www.tomshardware.com/pc-components/ddr5/single-dimm-ddr5-gaming-works-better-than-you-probably-think-amds-3d-v-cache-chips-drop-less-than-3-percent-one-ddr5-dimm-beats-dual-channel-ddr4-ram | 2026-12-14 | "You are getting half the total bandwidth with a single DDR5 DIMM, absolutely". ودليل ASRock: "unable to activate Dual Channel Memory Technology with only one... memory module" |
| شريحتين (2x16) تشغّل القناتين، ويفرق في الألعاب اللي تعتمد على المعالج | مؤكد | Tom's Hardware (نفس الرابط) | 2026-12-14 | اختبار 1080p مع RTX 5090 عشان يقلل تأثير كرت الشاشة: الشريحة الوحدة نزّلت المتوسط 8% إلى 11% (7600X 10.9%، 270K Plus 8.7%، 14600K 8.3%)، و2.8% بس على 9800X3D، والفرق قليل في الألعاب الثقيلة على كرت الشاشة. "A proper dual-channel configuration is still the way to go". ما فيه رقم فريمات في الصوت |
| ركّبهم غالباً في A2 و B2 (الثانية والرابعة من جهة المعالج) وشيّك دليل لوحتك | مؤكد (بصيغة "غالباً") | ASUS FAQ: https://www.asus.com/us/support/faq/1049387/ + دليل ASRock B650M Pro-A Gen5 (PDF): https://download.asrock.com/Manual/B650M%20Pro-A%20Gen5.pdf + Evetech: https://www.evetech.co.za/how-to-install-ram-pc/e/3668 | 2026-12-14 | ASUS: "If two DRAMs, please install to DIMM_A2 and DIMM_B2 slots" + "check the recommended memory configurations in user manual first". ASRock: جدول 2 DIMMs بالترتيب A1 A2 B1 B2 والمختار A2 و B2. ترتيب "الثانية والرابعة من جهة المعالج" من Evetech (متجر، مصدر ثانوي): "2nd and 4th from CPU". الصياغة "غالباً + شيّك دليل لوحتك" تغطي اختلاف اللوحات |
| AMD: Ryzen 9000 رسمياً DDR5-5600 مع شريحتين و DDR5-3600 مع أربع | مؤكد | AMD Ryzen 9 9950X (نفس الرابط) + AMD Ryzen 7 9800X3D: https://www.amd.com/en/products/processors/desktops/ryzen/9000-series/amd-ryzen-7-9800x3d.html | 2026-12-14 | Max Memory Speed: 2x1R و 2x2R = DDR5-5600، و 4x1R و 4x2R = DDR5-3600. القيمة نفسها للنوعين (1R و2R)، فما يحتاج نذكر "1R" |
| لا تروح لأربع شرائح إلا إذا تحتاج الحجم | مؤكد (استنتاج من المواصفة) | AMD (نفس الرابط) | 2026-12-14 | السرعة الرسمية تنزل من 5600 إلى 3600 مع أربع |

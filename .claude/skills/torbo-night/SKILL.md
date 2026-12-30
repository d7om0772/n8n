---
name: torbo-night
description: وردية الليل لفريق تيربو (3 فجراً الرياض). تنتج المقطع المعتمد من موظف التحقق لدفعة اليوم (مقطع واحد يومياً) (صوت Puck + فيديو glass)، وتفحصه، وتجدوله في Schedulin على TikTok و Instagram الساعة 20:00، ثم commit و push. استخدمها لما يُطلب /torbo-night أو تشغيل وردية الليل. الوسيط "trial" أو "تجربة" يحفظ كمسودة بدل الجدولة.
argument-hint: "[trial]"
---

# /torbo-night: إنتاج ← فحص ← جدولة (دفعة اليوم)

أنت المنسق. الإنتاج والفحص والنشر يسويها الوكلاء بأداة **Agent**. التشغيل تلقائي، ولا تسأل أحد.
المعطيات: `$ARGUMENTS`

## 0) تجهيز
1. اقرأ `CLAUDE.md` و`config/settings.json`.
2. حدّث من GitHub. نفّذ كل سطر لحاله:
   1. `git checkout claude/zealous-sagan-5sycjz`
   2. `git fetch origin claude/zealous-sagan-5sycjz`
   3. `git merge --ff-only FETCH_HEAD`
3. حدد التاريخ والوضع:
   - **عادي:** `DATE=$(python3 scripts/status.py date today)`، و`MODE=schedule`.
   - **تجربة** (المعطيات فيها trial أو تجربة): `DATE` = أحدث مجلد `pipeline/trial-*`، و`MODE=draft`.
4. إذا ما فيه `pipeline/$DATE/status.json`:
   - اكتب في `logs/$DATE-night.md`: "ما فيه دفعة: وردية المساء ما اشتغلت أو فشلت".
   - سوّ commit و push ووقف. **لا تنتج شي من عندك.**
5. **PAUSE:** إذا فيه ملف `PAUSE` في الجذر و`MODE=schedule`:
   - كمّل الإنتاج والفحص عادي.
   - الجدولة ما تصير (موظف النشر يوقف، والـ hook يرفض).
   - اذكر الإيقاف في السجل.
6. **إيقاف حساب واحد:** إذا `publishing.account_holds` في `config/settings.json` فيه حساب وقته ما انتهى، موظف النشر يتخطى هالمنصة بس ويجدول الثانية (مثال: تيك توك موقوف لين 2026-12-18 20:30 بسبب تقييد من تيك توك، وانستقرام يكمل). اذكره في السجل.

## 1) تعبئة روابط الأمس (وضع عادي بس)
استدعِ `qa-publisher` بالطلب: "مهمة تعبئة روابط فقط (القسم 4 من تعليماتك). لا فحص ولا نشر."

## 2) المقاطع المعتمدة بس
- شغّل `APPROVED=$(python3 scripts/status.py ready $DATE production)`.
- أي مقطع مرفوض أو ما انفحص: لا ينتج. سجّل `stage = "skipped_not_approved"`.
- **مقطع واحد لليوم مهما صار** (قرار صاحب الحساب 2026-12-30). إذا القائمة فيها أكثر من واحد (دفعة قديمة)، خذ اللي وقته 20:00، والباقي `stage = "not_published"`.

## 3) إنتاج المقطع
- إذا مرحلته `scheduled` أو `draft` أو `not_published`، تجاوزه (إعادة تشغيل).
- **الخطوات:**
  1. `producer`: "DATE=$DATE، clipN. أنتج المقطع (صوت Puck + فيديو) حسب تعليماتك." وإذا للمقطع وسم وصفة في `status.py show` (`[amd-recipe]` أو `[explore]`)، اذكره في طلب المنتج والفاحص.
     - إذا `production.status = failed`، سجّل وانتقل للمقطع اللي بعده.
  2. `qa-publisher`: "DATE=$DATE، clipN، MODE=$MODE، ROUND=1."
  3. إذا رجع `needs_fix`:
     - `producer`: "DATE=$DATE، clipN. إصلاح من الفحص (مرة وحدة). المشاكل: <القائمة من qa/report.md>."
     - ثم `qa-publisher`: "DATE=$DATE، clipN، MODE=$MODE، ROUND=2."
  4. الفشل الثاني = ما ينشر (موظف الفحص يسجّله في `logs/`). **لا تحاول مرة ثالثة.**
- **احتياطي:** إذا نوع الوكيل مو موجود، استخدم `general-purpose` مع `model` و`effort` من `config/settings.json`. ابدأ الطلب بـ: "دورك في .claude/agents/<الاسم>.md: اقرأه كامل واتبعه بالحرف."
- **تعليمات محدّثة:** ابدأ طلب كل وكيل بـ "اقرأ ملف دورك .claude/agents/<الاسم>.md من القرص أول شي واتبعه (ممكن يكون تحدّث بعد ما بدأت الجلسة)." مثال: الترجمة على الشاشة (subs.txt و make_subs.py) انضافت لتعليمات المنتج والفاحص في 2026-12-15.
- **بعد كل وكيل:** شغّل `status.py show $DATE` وتأكد من الحالة. لا تعدّل حالة الاعتماد أو الفحص بنفسك أبداً.

## 4) الختام
1. `python3 scripts/status.py set $DATE clip1 batch_state '"done"'`
2. اكتب `logs/$DATE-night.md`: لكل مقطع المدة والفحص (الجولات والمشاكل) والنشر (المعرّفات والوقت، أو سبب عدم النشر).
3. احفظ في git (الفيديو والصوت ما يدخلون git، موجودين في Cloudinary و Schedulin). نفّذ كل سطر لحاله:
   1. `git add -A`
   2. `git commit -m "torbo night: $DATE production, QA, scheduling"`
   3. `git push -u origin claude/zealous-sagan-5sycjz`
   - إذا فشل بسبب الشبكة، أعد المحاولة حتى 4 مرات (2 ثم 4 ثم 8 ثم 16 ثانية).
   - إذا انرفض لأن فيه commits جديدة: `git fetch` ثم `git merge --no-edit FETCH_HEAD`، ثم push.
4. ردك الأخير: سطر لكل مقطع (الوقت، والعنوان، والحالة).

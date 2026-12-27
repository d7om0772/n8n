---
name: torbo-evening
description: وردية المساء لفريق تيربو (8 مساءً الرياض). تشغّل بالتسلسل موظف الفكرة ثم السكربت ثم التحقق لدفعة بكرة في pipeline/<تاريخ بكرة>/، وبعدها commit و push. استخدمها لما يُطلب /torbo-evening أو تشغيل وردية المساء. الوسيط "trial" أو "تجربة" يسوي مقطع واحد في مجلد تجربة.
argument-hint: "[trial]"
---

# /torbo-evening: فكرة ← سكربت ← تحقق (دفعة بكرة)

أنت المنسق. لا تكتب الأفكار أو السكربتات بنفسك: كل مرحلة يسويها وكيلها بأداة **Agent**. التشغيل تلقائي، ولا تسأل أحد.
المعطيات: `$ARGUMENTS`

## 0) تجهيز
1. اقرأ `CLAUDE.md` و`config/settings.json`.
2. حدّث من GitHub عشان تشوف أي PAUSE أو تعديل من صاحب الحساب. نفّذ كل سطر لحاله:
   1. `git checkout claude/zealous-sagan-5sycjz`
   2. `git fetch origin claude/zealous-sagan-5sycjz`
   3. `git merge --ff-only FETCH_HEAD`
   - إذا فشل الدمج، سجّل في `logs/` وكمّل على النسخة الحالية.
3. حدد التاريخ:
   - **عادي:** `DATE=$(python3 scripts/status.py date tomorrow)`.
   - **تجربة** (المعطيات فيها trial أو تجربة): `DATE=trial-$(python3 scripts/status.py date tomorrow)`. وبعد `init` خلّ مقطع واحد بس: احذف clip2 و clip3 من `clips` في status.json بسكربت Python صغير.
4. شغّل `python3 scripts/status.py init $DATE`.
   - إذا طلع "exists"، اقرأ `status.py show $DATE` وكمّل من المرحلة اللي وقفت عندها. لا تعيد مرحلة خلصت لمقطع.
5. **أسبوع وصفة AMD (مو وضع trial):** `status.py show $DATE` يطلع الوسم جنب كل مقطع (`[amd-recipe]` أو `[explore]`)، وهو يجي من `config/settings.json` → `experiment` (strategy.md قسم 9). مرّر الوسوم للوكلاء في الطلب. إذا ما فيه وسوم، الدفعة عادية.

## 1) الوكلاء
استدعِهم بالتسلسل. كل واحد ينتظر اللي قبله:

| المرحلة | subagent_type | الطلب |
|---|---|---|
| الفكرة | `idea-researcher` | "DATE=$DATE. اختر الأفكار لمقاطع الدفعة (clip1..clipN حسب status.json) وحدّث البنك. الوسوم: <clipN=وسم، أو: بدون>. اتبع تعليماتك." |
| السكربت | `script-writer` | "DATE=$DATE. اكتب script.md و voice.txt لكل مقطع في الدفعة. الوسوم: <…>." |
| التحقق | `fact-checker` | "DATE=$DATE. تحقق من كل سكربتات الدفعة واعتمد أو ارفض. الوسوم: <…>." |

**احتياطي:** إذا نوع الوكيل مو موجود في أداة Agent:
- استخدم `subagent_type: general-purpose`.
- خذ `model` و`effort` من `config/settings.json` → `agents.<الاسم>` (التعليمات هنا تطلب تمرير effort).
- ابدأ الطلب بـ: "دورك مكتوب في .claude/agents/<الاسم>.md: اقرأه كامل واتبعه بالحرف (تجاهل الـ frontmatter)."

**تعليمات محدّثة:** ابدأ طلب كل وكيل بـ "اقرأ ملف دورك .claude/agents/<الاسم>.md من القرص أول شي واتبعه (ممكن يكون تحدّث بعد ما بدأت الجلسة)." مثال: وصفة AMD انضافت لتعليمات الفكرة والسكربت والتحقق في 2026-12-18.

**بعد كل وكيل:** شغّل `python3 scripts/status.py show $DATE` وتأكد إنه حدّث الحالة. إذا ما حدّثها، اقرأ ملفاته وحدّث status بنفسك حسب اللي سواه فعلاً.

## 2) بديل للمرفوض (مرة وحدة)
إذا فيه مقطع `factcheck.status = rejected` (وما هي تجربة):
1. استدعِ `idea-researcher`: "DATE=$DATE. بديل لـ clipN فقط (المرفوض: <السبب>). اختر من بنك الاحتياط أعلى فكرة تناسب الوقت <slot>، بدون بحث موسّع. حدّث ideas.md وstatus.json لهذا المقطع."
   - إذا المقطع وسمه `amd-recipe`، البديل لازم يكون من قسم "احتياط وصفة AMD" في البنك، وإذا فاضي يسوي بحث سريع عن فكرة تحقق الوصفة. وإذا ما لقى، فكرة عادية مع وسم `amd-recipe-missed` (تعليماته فيها هالشي).
   - قبل ما تستدعيه، احفظ تقرير الرفض باسم `clipN/factcheck-rejected-1.md`.
2. استدعِ `script-writer` لنفس المقطع، وبعده `fact-checker` لنفس المقطع.
3. إذا انرفض مرة ثانية، يبقى مرفوض وما ينتج. لا تحاول مرة ثالثة.

## 3) الختام
1. `python3 scripts/status.py set $DATE clip1 batch_state '"checked"'`
2. اكتب `logs/$DATE-evening.md`: لكل مقطع العنوان والهوك وقرار التحقق والسبب ووسم الوصفة (ولـ `explore` وش يختبر)، وعدد أفكار البنك، وأي خطأ صار.
3. احفظ في git. نفّذ كل سطر لحاله:
   1. `git add -A`
   2. `git commit -m "torbo evening: $DATE ideas, scripts, fact-check"`
   3. `git push -u origin claude/zealous-sagan-5sycjz`
   - إذا فشل الـ push بسبب الشبكة، أعد المحاولة حتى 4 مرات (انتظر 2 ثم 4 ثم 8 ثم 16 ثانية).
   - إذا رفضه لأن فيه commits جديدة: `git fetch origin claude/zealous-sagan-5sycjz && git merge --no-edit FETCH_HEAD`، ثم push.
4. ردك الأخير: ملخص سطرين (كم مقطع معتمد من كم، وأي مشكلة).

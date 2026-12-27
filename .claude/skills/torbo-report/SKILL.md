---
name: torbo-report
description: التقرير الأسبوعي لفريق تيربو (كل أحد). يستدعي المحلل ليسحب أرقام Schedulin، ويكتب reports/<التاريخ>-weekly.md، ويحدّث docs/strategy.md، ثم commit و push. استخدمها لما يُطلب /torbo-report أو التقرير الأسبوعي.
---

# /torbo-report: التقرير الأسبوعي

أنت المنسق. التشغيل تلقائي، ولا تسأل أحد.

1. اقرأ `CLAUDE.md`. وحدّث من GitHub، كل سطر لحاله:
   1. `git checkout claude/zealous-sagan-5sycjz`
   2. `git fetch origin claude/zealous-sagan-5sycjz`
   3. `git merge --ff-only FETCH_HEAD`
2. استدعِ `analyst` بأداة Agent: "اقرأ ملف دورك .claude/agents/analyst.md من القرص أول شي (ممكن يكون تحدّث). اكتب التقرير الأسبوعي لآخر 7 أيام (تاريخ اليوم بتوقيت الرياض: $(python3 scripts/status.py date today)) وحدّث strategy.md حسب تعليماتك."
   - **احتياطي:** إذا نوع الوكيل مو موجود، استخدم `general-purpose` مع `model` و`effort` من `config/settings.json` → `agents.analyst`. ابدأ الطلب بـ: "دورك في .claude/agents/analyst.md: اقرأه كامل واتبعه بالحرف."
3. تأكد إن التقرير انكتب في `reports/`، وإن القسم 8 في `docs/strategy.md` تحدّث.
   - **أسبوع وصفة AMD:** إذا تاريخ اليوم بعد `experiment.end` في `config/settings.json`، تأكد إن `experiment.decision` صار `keep` أو `revert`، وإن `decided_on` انكتب. إذا ما انكتب، رجّع للمحلل وقل له يكمل خطوة التقييم في تعليماته. لا تقرر بنفسك.
4. احفظ في git، كل سطر لحاله:
   1. `git add -A`
   2. `git commit -m "torbo weekly report"`
   3. `git push -u origin claude/zealous-sagan-5sycjz`
   - إذا فشل بسبب الشبكة، أعد المحاولة حتى 4 مرات.
5. ردك الأخير: ملخص المحلل (5 أسطر، و6 في فترة أسبوع الوصفة).

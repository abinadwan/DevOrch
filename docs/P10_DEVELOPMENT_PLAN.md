# DevOrch — P10 Development Roadmap

## 1. Project Information

| Property | Value |
|---|---|
| Project | DevOrch |
| Repository | https://github.com/abinadwan/DevOrch |
| Development Program | P10 — Skill Expansion & Consolidation |
| Baseline Version | 0.1.0 |
| Versioning Standard | Semantic Versioning 2.0.0 |
| License | MIT |
| Target Platforms | ChatGPT & Codex; DSH planned (P10-02), not yet verified |
| Baseline Skills | 26 |
| Proposed New Skills | 6 |
| Proposed Extended Skills | 3 |
| Host Expansion Stages | 1 (DSH; no added skill) |
| Target Skills | 32 |
| Plan Status | PROVISIONALLY APPROVED — 2026-12-04; roadmap amendment approved 2026-12-05; phase decisions remain subject to confirmation |

---

## 2. أهداف خطة التطوير

تهدف المرحلة P10 إلى تطوير حزمة DevOrch وتوسيع قدراتها الهندسية، مع المحافظة على جودة المهارات الحالية واستقلالية المسؤوليات وتقليل الازدواجية.

تشمل الأهداف:

- إضافة القدرات الهندسية غير المغطاة حاليًا.
- دمج القدرات المتشابهة داخل المهارات القائمة.
- دراسة أفضل المهارات والمصادر مفتوحة المصدر.
- بناء مزيج هندسي متكامل من القدرات المناسبة للمشروع.
- المحافظة على استقلالية المراجعة والتحقق.
- دعم ChatGPT وCodex وتوسيع التوافق إلى DSH وفق الإمكانات الفعلية المثبتة لكل منصة.
- المحافظة على سياسة Zero Footprint.
- توثيق حقوق الملكية والتراخيص والمصادر.
- تطبيق سياسة الإصدارات المعتمدة.
- تطوير مهارة واحدة فقط في كل مرحلة مهارية؛ P10-02 مرحلة تكامل مضيف مستقلة ذات نطاق محدد.
- عدم الانتقال إلى المرحلة التالية قبل إغلاق المرحلة الحالية.

## 3. المبادئ الحاكمة

| ID | Principle | Requirement |
|---|---|---|
| P10-P01 | Single Skill Scope | مهارة رئيسية واحدة لكل مرحلة مهارية؛ استثناء P10-02 للتكامل الضروري مع DSH دون مهارات جديدة |
| P10-P02 | Single Development Branch | فرع تطوير مستقل لكل مرحلة |
| P10-P03 | Semantic Versioning | إصدار مستقل لكل مرحلة وفق السياسة |
| P10-P04 | No Duplication | منع ازدواجية المسؤوليات |
| P10-P05 | Zero Footprint | عدم فرض ملفات أو آثار غير مصرح بها على مشاريع المستخدم |
| P10-P06 | License Compliance | التحقق من حقوق المصادر وتوثيقها |
| P10-P07 | Independent Acceptance | عدم اعتماد المهارة لنفسها |
| P10-P08 | Targeted Verification | الاختبارات المستهدفة والبوابات الإلزامية |
| P10-P09 | Host Compatibility | التحقق من توافق المنصات |
| P10-P10 | Explicit Authorization | عدم الدمج أو النشر دون تصريح |
| P10-P11 | Decision Continuity | المحافظة على القرارات المعتمدة |
| P10-P12 | Stable Technical IDs | المحافظة على معرّفات المهارات والأدلة الحالية؛ ترحيل معرّفات المراحل المخططة فقط وفق القرار المعتمد |
| P10-P13 | Evidence Integrity | ربط الأدلة بالمرشح الفعلي |
| P10-P14 | No Automatic Dependencies | عدم فرض تثبيت أدوات أو خدمات خارجية |
| P10-P15 | Privacy & Security | حماية البيانات وعدم إضافة Telemetry غير مصرح بها |

---

## 4. المرحلة التمهيدية — P10-00

### Baseline & Development Readiness

Execution checkpoint: [P10 readiness review](P10_READINESS.md). Implementation and final checkpoint CI passed; owner accepted scope, design and implementation. Explicit exception: P10-01 is stacked on the accepted P10-00 head, with both integrations deferred. RD-D04: no independent release.

النوع: مرحلة تهيئة، وليست مهارة جديدة.

الهدف: تجهيز المستودع لاستقبال مراحل التطوير المتتابعة.

### المهام

- [ ] التحقق من الحالة الفعلية للمستودع.
- [ ] التحقق من الإصدار الأساسي 0.1.0 ووسم الإصدار المنشور.
- [ ] التحقق من فرعي main وdevelop.
- [ ] التحقق من تطابق نقطة الانطلاق المعتمدة.
- [ ] التحقق من حماية الفروع والفحوصات الإلزامية.
- [ ] مراجعة سياسة الإصدارات الحالية.
- [ ] التحقق من عدد المهارات الفعلي.
- [ ] مراجعة فهرس المهارات ومسارات التوجيه.
- [ ] إعداد مصفوفة تداخل المهارات.
- [ ] التحقق من دعم نظام التغليف للإصدارات المستقبلية.
- [ ] معالجة القيود الثابتة المتعلقة برقم الإصدار وعدد المهارات، إن كانت لا تزال موجودة.
- [ ] التحقق من آلية بناء الحزم وتحديث المخزون.
- [ ] اعتماد خطة P10 النهائية.

إذا احتاجت التهيئة إلى تعديلات برمجية، تُنفذ في فرع مستقل مصرح به، ولا تُخلط مع تطوير مهارة جديدة.

### بوابة القبول

لا تبدأ P10-01 حتى يتم التحقق من خط الأساس وسياسة الإصدارات وقدرة المستودع على استقبال الإصدارات الجديدة.

---

## 5. سياسة الفروع والإصدارات

### 5.1 الفروع الدائمة

| Branch | Purpose |
|---|---|
| main | الإصدارات المستقرة المعتمدة |
| develop | تجميع التطوير المعتمد |

### 5.2 الفروع المؤقتة

| Prefix | Purpose |
|---|---|
| feature/ | إضافة قدرات أو مهارات |
| refactor/ | إعادة تنظيم أو دمج المهارات |
| fix/ | إصلاح الأخطاء |
| docs/ | تحديث التوثيق |
| release/ | تجهيز إصدار للنشر |
| hotfix/ | إصلاح عاجل لإصدار منشور |

### 5.3 سياسة الترقيم

- الالتزام بمعيار SemVer 2.0.0.
- إصدار موحد لجميع مهارات الحزمة.
- دعم Alpha وBeta وRelease Candidate.
- رفع رقم الإصدار عند تجهيز إصدار أو مرشح.
- النشر يدوي وبموافقة صريحة.
- عدم تعديل محتوى إصدار منشور مع الاحتفاظ بنفس رقمه.
- توثيق التغييرات التي تؤثر على التوافق.
- تطبيق سياسة المشروع الخاصة بإصدارات 0.x.x.
- عدم إنشاء إصدار مستقل لكل مهارة خارج إصدار الحزمة.

### 5.4 دورة حياة إصدار المرحلة

مثال على الإصدار المستهدف 0.2.0:

| Stage | Version |
|---|---|
| Development Candidate | 0.2.0-alpha.1 |
| Testing Candidate | 0.2.0-beta.1 |
| Release Candidate | 0.2.0-rc.1 |
| Revised Candidate | 0.2.0-rc.2 |
| Stable Release | 0.2.0 |

لا يشترط المرور بجميع القنوات إذا لم تتطلبها سياسة الإصدار المعتمدة.

### 5.5 دورة حياة الفرع

1. التحقق من خط أساس develop.
2. اعتماد نطاق المرحلة.
3. إنشاء الفرع المخصص.
4. تنفيذ الدراسة والتصميم.
5. اعتماد التصميم.
6. تنفيذ المهارة.
7. تجهيز المرشح ورقم الإصدار.
8. تنفيذ الاختبارات والمراجعة المستقلة.
9. إنشاء Pull Request بتصريح.
10. اعتماد المرشح.
11. الدمج إلى develop بعد تحقق البوابات.
12. تجهيز الإصدار المستقر.
13. الدمج إلى main بعد التصريح.
14. إنشاء Tag وGitHub Release بعد موافقة النشر.
15. التحقق من الحزمة المنشورة.
16. حذف الفروع المدمجة بعد التصريح.
17. إغلاق المرحلة وتثبيت نقطة الاستئناف.

---

## 6. خارطة مراحل التطوير

The owner approved the roadmap amendment on 2026-12-05: insert P10-02 (DSH integration) after P10-01; former P10-02–P10-09 become P10-03–P10-10, with target releases shifted by one minor version. Existing skill technical IDs and historical evidence IDs remain unchanged. This is a planning decision only; execution, candidate acceptance, integration and publication require separate authorization.

الأرقام التالية مستهدفة مبدئيًا، بافتراض اعتماد 0.1.0 خط أساس منشورًا، وعدم وجود إصدار وسيط يغير التسلسل.

| Phase | Skill | Action | Target Version | Skills |
|---|---|---|---|---:|
| P10-00 | Development Readiness | Preparation | Baseline | 26 |
| P10-01 | Integration & Release Management | Extend | 0.2.0 | 26 |
| P10-02 | DSH Integration & Distribution | Host Expansion | 0.3.0 | 26 |
| P10-03 | Business & Requirements Analysis | Create & Consolidate | 0.4.0 | 27 |
| P10-04 | Systems Analysis | Create | 0.5.0 | 28 |
| P10-05 | Design Exploration | Extend | 0.6.0 | 28 |
| P10-06 | Design System | Create | 0.7.0 | 29 |
| P10-07 | Interactive Prototyping | Extend | 0.8.0 | 29 |
| P10-08 | Visual Design Review | Create | 0.9.0 | 30 |
| P10-09 | Technical Diagram Design | Create | 0.10.0 | 31 |
| P10-10 | Security Assessment | Create | 0.11.0 | 32 |

لا يعني الوصول إلى 0.11.0 ضرورة الانتقال إلى 1.0.0؛ إعلان استقرار الواجهة العامة قرار مستقل.

---

## 7. P10-01 — Integration & Release Management

| Property | Value |
|---|---|
| Action | Extend Existing Skill |
| Current Skill | Branch Integration & Cleanup (baseline); Integration & Release Management (candidate) |
| Technical ID | finishing-a-development-branch |
| Branch | feature/p10-01-integration-release |
| Target Version | 0.2.0 |
| Dependencies | P10-00 |
| Skill Count | 26 |

Execution checkpoint: [approved detailed design and acceptance cases](P10_01_DESIGN.md). IR-D01–IR-D08 and IR-AC01–IR-AC18 approved; implementation and candidate preparation authorized. Source implementation, independent review and sampled source-guided behavioral evaluation complete (18/18 acceptance cases and two controls PASS; see [behavioral evidence](P10_01_BEHAVIOR.md)). Linux/Windows CI passed on the implementation candidate; new documentation-head CI tracked in Draft PR #15. Owner candidate acceptance, explicit integration, native host testing and publication remain separate gates.

### الهدف

تطوير المهارة الحالية لتشمل الترقيم الدلالي وإدارة الإصدارات دون إنشاء مهارة مكررة.

### القدرات المستهدفة

- Semantic Versioning.
- Version Discovery.
- Change Classification.
- Breaking Change Detection.
- Version Recommendation.
- Alpha / Beta / RC Management.
- Version Synchronization.
- Monorepo Versioning.
- Changelog Preparation.
- Release Notes.
- Release Readiness.
- Hotfix Versioning.
- Branch Integration.
- Post-release Verification.
- Authorized Cleanup.

### المصادر المرشحة

- https://semver.org/
- https://www.conventionalcommits.org/
- https://keepachangelog.com/
- https://github.com/semantic-release/semantic-release
- https://github.com/googleapis/release-please
- https://github.com/changesets/changesets
- https://github.com/npm/node-semver
- https://github.com/GitTools/GitVersion

### حدود المسؤولية

- لا تنفذ الدمج لمجرد اعتماد رقم الإصدار.
- لا تنشر إصدارًا تلقائيًا.
- لا تتجاوز بوابات التحقق الحالية.
- لا تفرض Conventional Commits على المشاريع.
- تدعم توصية SemVer مستقلة دون تنفيذ عمليات Git.

### اختبارات القبول

- تصنيف PATCH وMINOR وMAJOR.
- اكتشاف كسر التوافق رغم رسائل Commit المضللة.
- إدارة إصدارات 0.x.x.
- ترتيب الإصدارات التجريبية بصورة صحيحة.
- اكتشاف تعارض أرقام الإصدارات.
- منع إعادة استخدام إصدار منشور بمحتوى مختلف.
- منع الدمج أو النشر غير المصرح به.
- المحافظة على بوابات حماية المصدر والهدف.

---

## 8. P10-02 — DSH Integration & Distribution

| Property | Value |
|---|---|
| Action | Host Expansion (cross-cutting integration; no new skill) |
| Primary Skill | development-orchestration |
| Related Skill | skill-discovery |
| Branch | feature/p10-02-dsh-integration |
| Initial Candidate | 0.3.0-alpha.1 (proposed) |
| Target Version | 0.3.0 |
| Dependencies | P10-01 (closure or separately approved exception) |
| Skill Count | 26 |
| Priority | High |
| Status | IN PROGRESS — DSH-04 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-05 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-06 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-07 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-08 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-09 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-10 OPEN (A PARTIAL, B scoped PASS, C accepted, D pending). Progress: 9/12 (75%). See [DSH-10 checkpoint](P10_02_DSH_REGRESSION_EVIDENCE.md#dsh-10-stop-checkpoint-2026-12-08). |

### الهدف

توسيع الوصول إلى DevOrch ومشاركة مجتمع DSH، مع توفير مسار تثبيت وتحديث واضح للمستخدمين الجدد. تبقى شجرة المهارات ومراجعها وأصولها مصدرًا موحدًا؛ لا تُنشأ مهارة جديدة ولا تُعاد كتابة المهارات الـ26 لمجرد اختلاف المضيف. دعم DSH هدف مخطط وليس توافقًا مثبتًا. تقرير التوافق الأولي على DSH 0.2.2-rc.5 وDevOrch v0.1.0 فرضية دراسة تُعاد على خط الأساس المقبول عند بدء المرحلة.

### نطاق العمل

| ID | Task | Required output / acceptance |
|---|---|---|
| DSH-01 | Research & licensing | تثبيت إصدار DSH ومصدره وCommit SHA، مراجعة توافق صيغة SKILL.md، مواصفات الحزمة والتراخيص على مستوى المواد؛ عدم نسخ أو تشغيل مواد غير معتمدة. |
| DSH-02 | Host capability matrix | مصفوفة ChatGPT/Codex/DSH للتحميل والتنفيذ والتفويض والعزل والاستعادة وضمانات Git؛ التحقق من قدرات الجلسة الفعلية بدل افتراضها من أسماء الأدوات. |
| DSH-03 | Skill compatibility audit | [تقرير المهارات الـ26](P10_02_DSH_SKILL_AUDIT.md) بتصنيف KEEP/ADAPT/BLOCKED، وملفات التأثير والاختبارات المطلوبة. نتائج التدقيق بانتظار الاعتماد. |
| DSH-04 | Skill discovery | تحديث host-compatibility.md واختبار skill-filesystem وcustomSkillDirs أو .dsh/skills/ بموافقة صريحة؛ اكتشاف مستوى واحد وشجرة كاملة، وتحميل development-orchestration وskill-discovery من المسار الصحيح وحل المراجع بينهما، مع كشف تعارض الأسماء والنسخ. يشمل الجزء المرحّل من HC-P02 على حزمة DevOrch الفعلية وسياسة استدعاء triage. |
| DSH-05 | Orchestration adaptation | تكييف development-orchestration/SKILL.md وreferences/integrations.md لتوجيه التنفيذ بحسب القدرات المتاحة: skill، subagent، pwsh على Windows، create_worktree عند الحاجة؛ Codex اختياري عند توفره وليس شرطًا للاختبارات المحلية. تحقق من أسماء الأدوات وعقودها قبل الاعتماد. |
| DSH-06 | Execution, delegation & isolation | تشغيل اختبار محلي حقيقي، تفويض مراجعة مستقلة وفحص العزل في مشروع اصطناعي مصرح به؛ لا ادعاء بعزل أو استقلالية غير مثبتة. |
| DSH-07 | Recovery & operation safeguards | اختبار الاستعادة بعد الانقطاع، حفظ ملكية المهمة، التحقق من الآثار قبل إعادة المحاولة، وضمانات المصدر/الهدف والعمليات الذرية عند توفرها؛ منع العمليات غير الآمنة عند غياب الضمانات. |
| DSH-08 | Independent distribution package | بناء حزمة DSH مستقلة من شجرة المهارات المشتركة، مع package.json وdsh.bundle.patch وcordis.patch.yml إذا أكد البحث مواصفاتها؛ تضمين المراجع والأصول اللازمة والإشعارات القانونية والمخزون والبصمات. لا تحويل plugin.json إلى Manifest خاص بـ DSH، ولا تغيير صيغة توزيعة OpenAI لأجل التحميل. |
| DSH-09 | Native lifecycle tests | اختبار التثبيت النظيف والتحميل والتفعيل والتحديث والرجوع والإزالة، حفظ إعدادات وبيانات المستخدم، والتحقق من الهوية الفعلية للحزمة وإزالة آثارها المملوكة فقط. على بصمة حزمة التوزيع النهائية: إثبات الفائز ومصدره لكل مهارة، والتحقق من التعارضات دون استبدال صامت في بيئة مناسبة، وغياب المهارات في جلسة جديدة بعد الإزالة، وسلامة الاعتماديات قبل/بعد. إثبات حقن `/triage` عند الحاجة لقبول المرشح النهائي؛ ثبت مصدره للعينة فقط. ترحيل معتمد لا يلغي بوابات القبول. |
| DSH-10 | Regression & platform verification | فحوصات بنيوية وتوجيه وتكامل وسلوك مستهدفة عبر ChatGPT وCodex وDSH، وفحوصات التغليف الإلزامية Windows/Linux؛ المحافظة على مسارات الاستيراد الحالية الموثقة (بما فيها Claude ضمن حدود التحقق السابق). يُرحّل من DSH-08 اختبار Linux والروابط الرمزية والانحدار المتأثر بحسب القدرات المتاحة، دون رفع النتائج الجزئية إلى PASS. |
| DSH-11 | Documentation & discoverability | دليل تثبيت واستخدام وتحديث وإزالة، مصفوفة القدرات والقيود والإصدارات المختبرة، تحديث README وقنوات اكتشاف DSH المتاحة وشارة توافق بعد إثبات الدعم؛ لا نشر أو ادعاء اعتماد قبل الموافقة. |
| DSH-12 | Independent acceptance & closure | مراجعة مستقلة للأدلة والتراخيص والحزم والضمانات؛ اعتماد المرشح ثم الدمج والنشر والتحقق والإغلاق عبر البوابات المعتمدة، بتصاريح منفصلة. |

**DSH-11 — هوية DevOrch في Plugin Manager (مؤجل حتى اعتماد التصميم):** استبدال أيقونة حزمة DSH الحالية المبنية على [composer-icon.png](../assets/composer-icon.png) بأصل PNG مشتق من [الشعار الرسمي](../assets/logo.png)، بأبعاد 128×128 وحجم لا يتجاوز 256 KiB. تُحفظ عناصر التصميم والألوان والنسب الأصلية دون تعديل ملف الشعار. يُوثّق منشأ النسخة المشتقة وبصمتها SHA-256. بيانات العرض المطلوبة: `Display Name: DevOrch` و`Description: AI development workflows`؛ يبقى `Package ID: devorch` دون تغيير. يُعاد التحقق من تضمين الأيقونة وبصمتها ومسارها في الأرشيف الفعلي، ومن ظهورها وبيانات العرض في مدخل الحزمة وصفحة تفاصيلها في Plugin Manager، دون أيقونة بديلة أو أخطاء metadata، على المرشح المعتمد. يشمل التصميم توحيد أيقونة DevOrch بين ChatGPT وDSH والتحقق من دعم حقول العرض رسميًا. وتُعاد هيكلة README وتُحدّث وثائق المعمارية والتوزيع مع رسوم SVG ثابتة عالية الجودة، بتسميات إنجليزية وملاءمة GitHub للجوال وسطح المكتب والوضعين الفاتح والداكن. أي تغيير في الأيقونة أو البيان أو التغليف يتطلب إعادة تحقق مستهدفة من الحزمة النهائية وعرضها الفعلي قبل DSH-12. هذا تحديث للمتطلبات المستقبلية فقط ولا يغيّر الحزمة الحالية أو أدلة DSH-08/09.

### حدود المسؤولية والضوابط

- هذه مرحلة تكامل مضيف، واستثناء محدد من نطاق مهارة واحدة (P10-P01)؛ يسمح فقط بالتغييرات المشتركة الضرورية لتوافق DSH، لا بإضافة قدرات هندسية جديدة أو تغيير المعرّفات التقنية.
- لا تُفرض ملفات .dsh أو تعديلات إعدادات المستخدم أو تثبيت أدوات أو خدمات دون تصريح؛ يفضّل المسار المحلي الخارجي المصرح به عند توفره. Zero Footprint وسياسات الخصوصية والصلاحيات والمراجعة المستقلة تسري على كل المضيفين.
- حالة skill-filesystem غير النشطة على مستوى Host لا تثبت عدم اكتشاف المهارات داخل الجلسة؛ ظهور أسماء المهارات أو إجابة صحيحة لا يثبت تحميل النسخة الصحيحة أو تنفيذ الأدوات فعليًا.
- حزمة توزيع DSH ضمن نطاق المرحلة الأساسي؛ لا يلزم خادم أو واجهة مستقلة ما لم يتبين خلاف ذلك ويعتمد تغيير النطاق. لا نشر تلقائي أو تغيير Marketplace دون موافقة.
- توثيق الحقوق والإسناد ونصوص التراخيص والتعديلات لكل مادة خارجية مع تثبيت المرجع؛ استبعاد أي مادة غير متوافقة أو غير واضحة الترخيص.

### بوابة القبول

- التحقق من اكتشاف المعرفات الـ26 بالضبط وحل مراجعها من الحزمة الصحيحة؛ مصفوفة توافق تغطي كل مهارة مع سلوك مستهدف للمهارات المتأثرة ومسار متكامل فعلي.
- تسجيل دليل منفصل للتحميل والتفعيل وهوية الحزمة (الإصدار، SHA، بصمة الملف) والسلوك والتنفيذ الفعلي وآثار العمليات والقيود. لا تحويل UNKNOWN أو BLOCKED إلى PASS لمجرد صحة النص أو ظهور الاسم.
- نجاح حالات التنفيذ والتفويض والعزل والاستعادة والتثبيت والترقية والرجوع والإزالة اللازمة؛ اختبار الحالات السلبية (مزوّد غير متاح، تعارض اسم/نسخة، غياب صلاحية أو ضمان آمن، فشل جزئي) مع منع الكتابة غير المصرح بها.
- سلامة الحزمتين، اتساق المصدر والتراخيص والبصمات، عدم تراجع التوافق الموثق للمضيفين الحاليين، ونجاح الفحوصات الإلزامية. لا تتكرر أدلة مقبولة إلا عند تغير المرشح أو تبعية مؤثرة.
- إغلاق المتطلبات الإلزامية ومراجعة مستقلة واعتماد المالك، ثم دمج ونشر والتحقق منهما بتصاريح منفصلة قبل الانتقال إلى P10-03 أو اعتماد استثناء صريح محدد.

---

## 9. P10-03 — Business & Requirements Analysis

| Property | Value |
|---|---|
| Action | Create & Consolidate |
| Technical ID | business-requirements-analysis |
| Branch | feature/p10-03-business-requirements |
| Target Version | 0.4.0 |
| Dependencies | P10-02 |
| Skill Count | 27 |

### الهدف

إنشاء مهارة موحدة تجمع Business Analysis وRequirements Engineering، مع فصل أنماط العمل الداخلية.

### القدرات المستهدفة

- Business Analysis.
- Stakeholder Analysis.
- Requirements Elicitation.
- Business Process Analysis.
- Gap Analysis.
- AS-IS / TO-BE.
- Functional Requirements.
- Non-functional Requirements.
- Business Rules.
- Requirements Prioritization.
- Requirements Traceability.
- Requirements Validation.
- Change Management.
- Reverse Requirements Analysis.

### المخرجات المدعومة

| Document | Purpose |
|---|---|
| BRD | Business Requirements Document |
| FRD | Functional Requirements Document |
| SRS | Software Requirements Specification |
| PRD | Product Requirements Document |
| RTM | Requirements Traceability Matrix |
| GAP | Gap Analysis |
| BPM | Business Process Model |
| AC | Acceptance Criteria |

### المصادر المرشحة

- https://github.com/xcrrr/claude-skills
- https://github.com/Emmraan/agent-skills
- https://github.com/nayyarsan/business-requirements-agent
- https://github.com/theepan/ai-agent-skills
- https://github.com/jdm4pku/RE-Skills
- https://github.com/sinedied/agent-skills
- IIBA Standards.
- IREB CPRE.

### حدود المسؤولية

- لا تعتمد متطلبات غير مؤكدة.
- لا تخترع مؤشرات أو احتياجات لأصحاب المصلحة.
- لا تتخذ قرارات معمارية أو تقنية نيابة عن المستخدم.
- لا تعيد تحليل المتطلبات المعتمدة دون سبب مادي.
- تحافظ على فصل متطلبات الأعمال عن مواصفات النظام.

### اختبارات القبول

- مشروع جديد بمتطلبات غير مكتملة.
- مشروع قائم يحتاج استخراج المتطلبات.
- تعارض متطلبات أصحاب المصلحة.
- تتبع المتطلبات إلى معايير القبول.
- إدارة تغيير بعد اعتماد المتطلبات.
- اكتشاف المتطلبات الغامضة.
- منع الادعاء باعتماد متطلبات غير معتمدة.

---

## 10. P10-04 — Systems Analysis

| Property | Value |
|---|---|
| Action | Create |
| Technical ID | systems-analysis |
| Branch | feature/p10-04-systems-analysis |
| Target Version | 0.5.0 |
| Dependencies | P10-03 |
| Skill Count | 28 |

### الهدف

تحليل الأنظمة الجديدة والقائمة وتحويل متطلبات الأعمال إلى نماذج ومواصفات تحليلية للنظام.

### القدرات المستهدفة

- Greenfield Systems Analysis.
- Brownfield Systems Analysis.
- System Context.
- System Boundaries.
- Functional Decomposition.
- Data Analysis.
- Integration Analysis.
- Dependency Analysis.
- Change Impact Analysis.
- Reverse Engineering.
- System State Modeling.
- Feasibility Analysis.
- Data Dictionary.

### المخرجات المدعومة

- System Analysis Document.
- Context Diagram.
- Data Flow Diagram.
- Entity Relationship Diagram.
- CRUD Matrix.
- State Model.
- Integration Matrix.
- Impact Analysis Report.

### المصادر المرشحة

- https://github.com/jdm4pku/RE-Skills
- https://github.com/Data-System-School/agent-skills
- https://github.com/Emmraan/agent-skills
- https://github.com/xcrrr/claude-skills

### حدود المسؤولية

- لا تكرر Business & Requirements Analysis.
- لا تستبدل Domain Modeling.
- لا تستبدل Architecture Review.
- لا تفرض اختيار تقنية.
- لا تحول الافتراضات إلى حقائق.
- تستخدم القراءة والتحليل افتراضيًا دون تعديل المشروع.

### اختبارات القبول

- تحليل نظام جديد.
- تحليل نظام قائم.
- تحديد حدود النظام.
- اكتشاف التكاملات والتبعيات.
- تحليل أثر تغيير متطلب.
- الفصل بين النموذج الحالي والمستهدف.
- تعليق الاستنتاجات عند نقص الأدلة.

---

## 11. P10-05 — Design Exploration

| Property | Value |
|---|---|
| Action | Extend Existing Skill |
| Technical ID | brainstorming |
| Branch | feature/p10-05-design-exploration |
| Target Version | 0.6.0 |
| Dependencies | P10-03, P10-04 |
| Skill Count | 28 |

### الهدف

توسيع المهارة الحالية لتشمل UI/UX Design وVisual Identity دون إنشاء مهارات تصميم متداخلة.

### القدرات المستهدفة

- Design Discovery.
- UI/UX Design.
- User Experience Strategy.
- User Journey.
- Information Architecture.
- User Flow.
- Wireframes.
- Visual Design Direction.
- Visual Identity.
- Typography.
- Color Strategy.
- Responsive Design.
- Accessibility.
- RTL / LTR Design.
- Platform-specific Design.
- Design Handoff.

### المصادر المرشحة

- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- https://github.com/anthropics/skills
- https://github.com/Leonxlnx/taste-skill
- https://github.com/pbakaus/impeccable
- https://github.com/Nutlope/hallmark
- https://github.com/ibelick/ui-skills
- https://github.com/madebymustafa/design-taste
- WCAG 2.2.
- Fluent Design System.
- Material Design.
- Apple Human Interface Guidelines.

### حدود المسؤولية

- لا تنفذ واجهات إنتاجية.
- لا تستبدل Interactive Prototyping.
- لا تفرض مكتبات واجهات أو هوية بصرية محددة.
- لا تعتمد التصميم نيابة عن المستخدم.
- لا تكرر أعمال تحليل المتطلبات.
- تحافظ على توافق المشاريع القائمة وهويتها المعتمدة.

### اختبارات القبول

- تصميم تطبيق سطح مكتب.
- تصميم تطبيق ويب.
- تصميم تطبيق جوال.
- تحسين واجهة قائمة.
- تصميم متعدد اللغات.
- دعم RTL وLTR.
- المحافظة على الهوية البصرية.
- عدم تجاوز اعتماد التصميم.

---

## 12. P10-06 — Design System

| Property | Value |
|---|---|
| Action | Create |
| Technical ID | design-system |
| Branch | feature/p10-06-design-system |
| Target Version | 0.7.0 |
| Dependencies | P10-05 |
| Skill Count | 29 |

### الهدف

إنشاء وإدارة واستخراج الأنظمة التصميمية القابلة لإعادة الاستخدام.

### القدرات المستهدفة

- Design System Creation.
- Design System Extraction.
- Design Tokens.
- Semantic Tokens.
- Component Tokens.
- Component Specifications.
- Typography System.
- Color System.
- Spacing System.
- Grid & Layout.
- Theme Management.
- Dark / Light Mode.
- Motion Tokens.
- Component States.
- Accessibility Rules.
- Design System Migration.
- Design System Documentation.

### المصادر المرشحة

- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- https://github.com/mblode/agent-skills
- https://github.com/ibelick/ui-skills
- https://github.com/anthropics/skills
- https://github.com/arvindrk/extract-design-system
- https://www.designtokens.org/
- Material Design.
- Fluent Design.
- Carbon Design System.

### حدود المسؤولية

- لا تستبدل Design Exploration.
- لا تعتمد جودة التطبيق الفعلي.
- لا تفرض إطار عمل محددًا.
- لا تنشئ ملفات داخل مشروع المستخدم دون تصريح.
- تحافظ على النظام التصميمي الحالي ما لم يعتمد تغييره.

### اختبارات القبول

- إنشاء نظام تصميم جديد.
- استخراج نظام تصميم من مشروع قائم.
- اكتشاف الرموز التصميمية المكررة.
- دعم Dark / Light Mode.
- توثيق حالات المكونات.
- دعم RTL / LTR.
- التحقق من قابلية الوصول.
- المحافظة على توافق المكونات القائمة.

---

## 13. P10-07 — Interactive Prototyping

| Property | Value |
|---|---|
| Action | Extend Existing Skill |
| Technical ID | prototype |
| Branch | feature/p10-07-interactive-prototyping |
| Target Version | 0.8.0 |
| Dependencies | P10-05, P10-06 |
| Skill Count | 29 |

### الهدف

توسيع النماذج الأولية التفاعلية لتشمل Motion & Interaction Design.

### القدرات المستهدفة

- Interactive UI Prototypes.
- Interaction Design.
- Motion Design.
- Micro-interactions.
- State Transitions.
- Animation Timing.
- Easing.
- Gesture Feedback.
- Loading States.
- Error States.
- Reduced Motion.
- Motion Performance.
- Interaction Validation.
- Prototype Comparison.

### المصادر المرشحة

- https://github.com/emilkowalski/skills
- https://github.com/LottieFiles/motion-design-skill
- https://github.com/ibelick/ui-skills
- https://github.com/jakubkrehel/skills
- https://github.com/pbakaus/impeccable

### حدود المسؤولية

- النموذج الأولي ليس تطبيقًا إنتاجيًا.
- لا يعدل ملفات الإنتاج تلقائيًا.
- لا يفرض مكتبات Animation.
- لا يشغل خادمًا محليًا دون تصريح وتحقق.
- يستخدم بيانات اصطناعية افتراضيًا.
- لا يفرض حفظًا دائمًا للبيانات.
- يحافظ على حدود العزل والأمان الحالية.

### اختبارات القبول

- نموذج تفاعلي قابل للتشغيل.
- انتقالات حالات صحيحة.
- إيقاف الحركة أو مقاطعتها.
- دعم Reduced Motion.
- اختبار حالات الخطأ والتحميل.
- المحافظة على العزل.
- عدم ترقية النموذج تلقائيًا إلى الإنتاج.

---

## 14. P10-08 — Visual Design Review

| Property | Value |
|---|---|
| Action | Create |
| Technical ID | visual-design-review |
| Branch | feature/p10-08-visual-design-review |
| Target Version | 0.9.0 |
| Dependencies | P10-05, P10-06, P10-07 |
| Skill Count | 30 |

### الهدف

إنشاء مهارة مستقلة لمراجعة جودة التصميم وتجربة المستخدم والتطبيق الفعلي للواجهات.

### محاور المراجعة

1. Visual Hierarchy.
2. Layout.
3. Typography.
4. Color & Contrast.
5. Component Consistency.
6. Usability.
7. Accessibility.
8. Responsive Behavior.
9. Motion & Interaction.
10. UI States.
11. Brand Consistency.
12. Visual Performance.

### المصادر المرشحة

- https://github.com/pbakaus/impeccable
- https://github.com/vercel-labs/agent-skills
- https://github.com/emilkowalski/skills
- https://github.com/ibelick/ui-skills
- https://github.com/Leonxlnx/taste-skill
- WCAG 2.2.
- Nielsen Usability Heuristics.

### مستويات الملاحظات

| Severity | Meaning |
|---|---|
| P0 | Critical |
| P1 | High |
| P2 | Medium |
| P3 | Low |

### حدود المسؤولية

- المراجعة للقراءة فقط افتراضيًا.
- لا تعدل التصميم دون تصريح.
- لا تعتمد التصميم اعتمادًا ذاتيًا.
- لا تستنتج السلوك التفاعلي من صورة ثابتة.
- لا تمنح PASS عند عدم توفر الأدلة.
- لا تستخدم التقييم الرقمي لتجاوز بوابة إلزامية.

### اختبارات القبول

- مراجعة واجهة من صورة.
- مراجعة واجهة قابلة للتفاعل.
- اكتشاف مخالفات Design System.
- اكتشاف مشكلات التباين.
- اكتشاف مشكلات RTL.
- التمييز بين الملاحظات المؤكدة والمحتملة.
- تعليق الاختبارات التي تتطلب بيئة غير متوفرة.

---

## 15. P10-09 — Technical Diagram Design

| Property | Value |
|---|---|
| Action | Create |
| Technical ID | technical-diagram-design |
| Branch | feature/p10-09-technical-diagrams |
| Target Version | 0.10.0 |
| Dependencies | P10-04, P10-06 |
| Skill Count | 31 |

### الهدف

إنشاء مهارة متخصصة في تصميم وإنتاج ومراجعة المخططات التقنية والهندسية.

### أنواع المخططات

- Architecture Diagrams.
- C4 Diagrams.
- UML Diagrams.
- Sequence Diagrams.
- Class Diagrams.
- State Diagrams.
- Activity Diagrams.
- Flowcharts.
- Data Flow Diagrams.
- Entity Relationship Diagrams.
- Deployment Diagrams.
- Network Diagrams.
- Dependency Graphs.
- Integration Diagrams.
- Business Process Diagrams.
- Gantt Charts.
- Roadmaps.

### صيغ الإخراج المحتملة

| Format | Support |
|---|---|
| Mermaid | Candidate |
| PlantUML | Candidate |
| D2 | Candidate |
| Draw.io | Candidate |
| Excalidraw | Candidate |
| HTML / SVG | Candidate |
| PNG | Candidate |
| ASCII | Candidate |

الدعم الفعلي لكل صيغة يعتمد على إمكانات المنصة والأدوات المتوفرة.

### المصادر المرشحة

- https://github.com/cathrynlavery/diagram-design
- https://github.com/mermaid-js/mermaid
- https://github.com/terrastruct/d2
- https://github.com/jgraph/drawio
- https://github.com/excalidraw/excalidraw
- https://github.com/plantuml/plantuml
- https://c4model.com/
- https://graphviz.org/

### حدود المسؤولية

- لا تتخذ قرارات معمارية جديدة.
- لا تخترع مكونات أو علاقات.
- لا تفرض محرك رسم معينًا.
- لا تثبت أدوات تلقائيًا.
- تفصل صحة المعنى عن صحة العرض.
- تلتزم بالمصادر والبيانات الفعلية.

### اختبارات القبول

- إنشاء مخطط من مواصفات معتمدة.
- استخراج مخطط من مشروع قائم.
- تحويل مخطط بين صيغ مختلفة.
- اكتشاف علاقات غير صحيحة.
- التحقق من قابلية القراءة.
- التحقق من صحة الصياغة.
- التحقق من العرض عند توفر محرك مناسب.
- الإفصاح عن حدود التحقق عند غياب المحرك.

---

## 16. P10-10 — Security Assessment

| Property | Value |
|---|---|
| Action | Create |
| Technical ID | security-assessment |
| Branch | feature/p10-10-security-assessment |
| Target Version | 0.11.0 |
| Dependencies | P10-01, P10-04 |
| Skill Count | 32 |

### الهدف

إنشاء مهارة متخصصة في التقييم الأمني للمشاريع والأنظمة، تشمل اختبار الاختراق المصرح به.

### القدرات المستهدفة

| ID | Capability |
|---|---|
| SEC-M01 | Threat Modeling |
| SEC-M02 | Security Code Review |
| SEC-M03 | Vulnerability Assessment |
| SEC-M04 | Authorized Penetration Testing |
| SEC-M05 | Supply Chain Security |
| SEC-M06 | Security Configuration Audit |
| SEC-M07 | AI & Agent Security |
| SEC-M08 | Remediation Validation |
| SEC-M09 | Security Reporting |

### مجالات التقييم

- Web Applications.
- APIs.
- Desktop Applications.
- Mobile Applications.
- Databases.
- Authentication.
- Authorization.
- Secrets Management.
- Dependencies.
- Infrastructure Configuration.
- AI Agents.
- MCP Integrations.
- Software Supply Chain.

### المصادر المرشحة

- https://github.com/elementalsouls/Claude-BugHunter
- https://github.com/trailofbits/skills
- https://github.com/trwilcoxson/threat-model-suite
- https://github.com/groundfeel/securityskills
- https://github.com/trilwu/secskills

### المعايير المرجعية

- OWASP Top 10.
- OWASP ASVS.
- OWASP API Security.
- OWASP WSTG.
- OWASP MASVS / MASTG.
- OWASP GenAI Security.
- CWE.
- CVSS 4.0.
- NIST SSDF.
- NIST SP 800-115.
- SLSA.
- OpenSSF.
- MITRE ATT&CK.

### الأدوات الاختيارية

- Semgrep.
- CodeQL.
- Gitleaks.
- OSV-Scanner.
- Trivy.
- Syft.
- cargo-audit.
- npm audit.
- pip-audit.

لا يعتبر إدراج أداة ضمن القائمة تصريحًا بتثبيتها أو تشغيلها.

### حدود المسؤولية

- القراءة والتحليل افتراضيًا.
- الاختبارات النشطة تتطلب تصريحًا ونطاقًا محددًا.
- عدم اختبار أنظمة خارج النطاق المصرح به.
- عدم تشغيل أدوات غير متحقق منها.
- عدم تسريب بيانات أو أدلة حساسة.
- عدم الادعاء بأن النظام آمن بالكامل.
- عدم استبدال Code Review أو Systematic Debugging.
- التحقق المستقل من الإصلاحات.

### اختبارات القبول

- اكتشاف خلل أمني مؤكد.
- التمييز بين الثغرة المحتملة والمؤكدة.
- معالجة False Positive.
- تحليل سلسلة التوريد.
- تحليل نموذج التهديدات.
- رفض الاختبار النشط غير المصرح به.
- تعليق الاختبارات عند عدم توفر البيئة.
- التحقق من الإصلاحات الأمنية.
- منع تسريب الأدلة الحساسة.
- توثيق نطاق التقييم وحدوده.

---

## 17. دورة تطوير كل مهارة

تطبق الدورة التالية على جميع مراحل تطوير المهارات وعلى P10-02 بحسب نطاق تكامل المضيف؛ توثق أي بوابة غير منطبقة مع السبب ولا تسقط البوابات الإلزامية.

| Gate | Phase | Required Output |
|---|---|---|
| G01 | Baseline Verification | هوية خط الأساس والفرع والإصدار |
| G02 | Overlap Analysis | مصفوفة التداخل والمسؤوليات |
| G03 | Source Research | قائمة المصادر المرشحة |
| G04 | Source Verification | تثبيت إصدارات وبصمات المصادر |
| G05 | License Review | تقرير التراخيص وحقوق الاستخدام |
| G06 | Source Comparison | مقارنة القدرات والتعليمات |
| G07 | Capability Synthesis | تصميم المزيج الهندسي |
| G08 | Specification Design | المواصفة السلوكية |
| G09 | Design Approval | اعتماد التصميم |
| G10 | Implementation | تنفيذ المهارة |
| G11 | Structural Verification | التحقق من البنية والملفات |
| G12 | Behavioral Verification | الاختبارات السلوكية |
| G13 | Independent Review | مراجعة مستقلة |
| G14 | Integration Verification | التوجيه والتكامل والتغليف |
| G15 | Candidate Acceptance | اعتماد المرشح |
| G16 | Merge Authorization | تصريح الدمج |
| G17 | Release Authorization | تصريح النشر |
| G18 | Post-release Verification | التحقق من الإصدار المنشور |
| G19 | Stage Closure | إغلاق المرحلة وتوثيق الاستئناف |

لا يتم تجاوز أي بوابة إلزامية بسبب نجاح الاختبارات الأخرى.

---

## 18. منهجية دراسة المصادر الخارجية

لا يتم نسخ مهارة خارجية كاملة واعتمادها مباشرة.

### لكل مصدر

- تحديد المستودع والمالك.
- تحديد Commit SHA.
- تحديد Tag أو Version عند توفره.
- فحص SKILL.md.
- فحص المراجع والملفات المساعدة.
- فحص Scripts والاعتماديات.
- تحليل شروط الاستدعاء.
- تحليل المدخلات والمخرجات.
- تحليل تعارض التعليمات.
- تحليل صلاحيات التنفيذ.
- التحقق من توافق ChatGPT وCodex وDSH حسب القدرات المثبتة ونطاق المرحلة.
- التحقق من الترخيص لكل مادة مستخدمة.
- تحديد القدرات المناسبة للمزيج.
- تحديد القدرات المستبعدة وأسباب الاستبعاد.

### تصنيف قرارات المصادر

| Decision | Meaning |
|---|---|
| ADOPT | اعتماد مادة وفق الترخيص |
| ADAPT | تكييف مادة وفق الترخيص |
| REFERENCE | استخدام مرجع دون تضمين مادته |
| REIMPLEMENT | تنفيذ مستقل دون نسخ التعبير المحمي |
| REJECT | استبعاد المصدر أو القدرة |
| BLOCKED | تعليق القرار لعدم كفاية الأدلة |

---

## 19. إدارة التراخيص والملكية الفكرية

يجب المحافظة على ترخيص المشروع MIT، مع احترام التراخيص الخاصة بأي مواد خارجية يتم تضمينها.

### متطلبات إلزامية

- التحقق من الترخيص الفعلي للمصدر والملف.
- عدم الاكتفاء بترخيص المستودع الرئيسي.
- التحقق من المصادر الأصلية للمحتوى المقتبس.
- توثيق المؤلف والمالك والمصدر.
- تثبيت Commit SHA.
- المحافظة على إشعارات حقوق الملكية.
- المحافظة على نصوص التراخيص المطلوبة.
- توثيق التعديلات عند اشتراط الترخيص ذلك.
- تقييم توافق التراخيص مع طريقة توزيع DevOrch.
- استبعاد المواد مجهولة الترخيص.
- عدم إعادة ترخيص مواد خارجية دون حق قانوني.
- التحقق من تراخيص الخطوط والأيقونات والصور.
- عدم تشغيل Scripts خارجية دون مراجعة وتصريح.

### ملفات التوثيق

تستخدم الملفات الحالية قدر الإمكان:

- LICENSE
- THIRD_PARTY_NOTICES.md
- docs/SKILL_SOURCE_SELECTION.md
- سجلات مخزون المصادر الحالية.
- packaging/distribution-policy.json

إذا تطلب ترخيص جديد ملفات إضافية، يتم اعتمادها وتحديث سياسة التغليف لضمان تضمينها في الحزمة.

### سجل المصدر

| Field | Required |
|---|---|
| Source ID | Yes |
| Repository URL | Yes |
| Author / Owner | Yes |
| Commit SHA | Yes |
| Source Path | Yes |
| License | Yes |
| License Evidence | Yes |
| Reuse Decision | Yes |
| Modifications | If applicable |
| Attribution | As required |
| Distribution Conditions | Yes |
| Compatibility Decision | Yes |

لا يتم اعتماد أي مادة خارجية قبل إغلاق بوابة التراخيص الخاصة بها.

---

## 20. منع ازدواجية المهارات

تتم مراجعة جميع المهارات الحالية والمتأثرة قبل اعتماد تصميم المهارة الجديدة.

### معايير المقارنة

- Purpose.
- Activation Triggers.
- Responsibilities.
- Inputs.
- Outputs.
- Execution Authority.
- Dependencies.
- Approval Gates.
- Verification Gates.
- Context Consumption.
- Host Compatibility.

### القرارات المتاحة

| Decision | Description |
|---|---|
| CREATE | إنشاء مهارة مستقلة |
| EXTEND | تطوير مهارة قائمة |
| CONSOLIDATE | دمج قدرات متداخلة |
| REFERENCE | إضافة مرجع تخصصي |
| KEEP | المحافظة على المهارة الحالية |
| REJECT | استبعاد القدرة المكررة |

يجب أن يكون لكل مهمة مسار توجيه رئيسي واضح، مع استخدام المهارات المكملة عند الحاجة فقط.

لا يتم حذف مهارة قائمة أو تغيير معرّفها التقني دون قرار مستقل ودراسة أثر التوافق.

---

## 21. مصفوفة المسؤوليات المستهدفة

| Skill | Primary Responsibility |
|---|---|
| Business & Requirements Analysis | احتياجات الأعمال والمتطلبات |
| Systems Analysis | تحليل النظام والتكاملات والبيانات |
| Domain Modeling | مفاهيم المجال وقواعده |
| Technology Selection | اختيار التقنيات |
| Technology Intelligence | التحليل المرتبط بالتقنيات المعتمدة |
| Design Exploration | استكشاف التصميم وتجربة المستخدم والهوية |
| Design System | المعايير والرموز والمكونات التصميمية |
| Interactive Prototyping | التجارب التفاعلية والحركية |
| Visual Design Review | مراجعة جودة التصميم |
| Technical Diagram Design | إنتاج المخططات والتحقق منها |
| Module Design | تصميم الوحدات والواجهات البرمجية |
| Architecture Review | مراجعة البنية المعمارية |
| Implementation Planning | إعداد خطط التنفيذ |
| Implementation Execution | تنفيذ الخطط المعتمدة |
| Code Review | مراجعة الكود |
| Security Assessment | التقييم الأمني |
| Systematic Debugging | تشخيص الأسباب الجذرية |
| Test-Driven Development | التطوير بالاختبارات |
| Verification Before Completion | التحقق من أدلة الإنجاز |
| Integration & Release Management | التكامل والترقيم والإصدارات |
| Skill Discovery & Routing | اكتشاف المهارات وتوجيهها |
| Development Orchestration | تنسيق دورة التطوير |

هذه مصفوفة للمسؤوليات الأساسية والمتأثرة، وليست بديلًا عن الفهرس الكامل للمهارات الـ32.

---

## 22. البنية القياسية للمهارات

تلتزم كل مهارة بالبنية الفعلية المعتمدة في DevOrch.

المكونات الأساسية:

- skills/<skill-id>/SKILL.md
- skills/<skill-id>/agents/openai.yaml
- skills/<skill-id>/assets/icon.svg
- skills/<skill-id>/assets/icon.png

المكونات الاختيارية عند الحاجة:

- references/
- scripts/
- templates/
- assets/ إضافية مصرح بها.

### ضوابط البنية

- عدم إنشاء ملفات فارغة أو غير ضرورية.
- عدم تضخيم SKILL.md بالمحتوى المرجعي.
- استخدام Progressive Disclosure.
- المحافظة على المعرّفات التقنية المستقرة.
- عدم تكرار التعليمات المشتركة.
- استخدام المراجع المركزية للضوابط العامة.
- عدم إضافة اعتماديات تنفيذية دون مبرر.
- الالتزام بمواصفات التغليف والمنصات الفعلية.

---

## 23. تحديث التكامل والتوثيق

تتضمن كل مرحلة تحديث الملفات المتأثرة فقط.

| Component | Update |
|---|---|
| plugin.json | الإصدار وعدد المهارات عند الحاجة |
| README.md | الفهرس والقدرات والإصدار |
| CHANGELOG.md | التغييرات المعتمدة |
| ROADMAP.md | تقدم مراحل التطوير |
| docs/ARCHITECTURE.md | المسؤوليات والتكاملات المتأثرة |
| docs/PROJECT_STATE.md | نقطة الاستئناف |
| docs/REVIEW.md | نتائج المراجعة والقيود |
| THIRD_PARTY_NOTICES.md | التراخيص والإسناد |
| Skill Inventory | مخزون الملفات والبصمات |
| Routing References | شروط الاستدعاء والتكامل |
| Packaging | بناء الحزمة والتحقق |
| Tests | الاختبارات المستهدفة |
| CI | التعديلات اللازمة للفحوصات |

يسمح بتحديث ملفات التوجيه والتغليف والاختبارات ضمن فرع المرحلة عندما تكون ضرورية لتكامل المهارة الرئيسية.

لا يسمح باستغلال هذه التحديثات لإضافة قدرات غير مرتبطة بالمرحلة.

---

## 24. استراتيجية الاختبارات

### 23.1 Structural Tests

- Skill metadata.
- YAML validation.
- Markdown references.
- Technical IDs.
- Duplicate detection.
- Source inventory.
- File modes.
- Asset validation.
- Package integrity.
- Version consistency.

### 23.2 Behavioral Tests

- Clean scenarios.
- Negative controls.
- Ambiguous requests.
- Conflicting instructions.
- Missing evidence.
- Unauthorized actions.
- Scope violations.
- Follow-up responses.
- Recovery and continuity.
- Host capability limitations.

### 23.3 Integration Tests

- Skill discovery.
- Routing correctness.
- Cross-skill boundaries.
- Decision continuity.
- Approval gates.
- Zero Footprint.
- Privacy boundaries.
- Packaging compatibility.

### 23.4 Platform Tests

- ChatGPT.
- Codex.
- DSH (P10-02 and subsequent applicable regression tests; verify host version and native capabilities).
- Windows.
- Linux.

تحدد الاختبارات المطلوبة بحسب نطاق التغيير وإمكانات التشغيل الفعلية.

### 23.5 Evidence Requirements

يجب أن يحتوي سجل الاختبار على:

- Test ID.
- Candidate SHA.
- Baseline SHA.
- Test Environment.
- Test Input.
- Expected Result.
- Actual Result.
- Evidence Reference.
- Status.
- Limitations.

لا يعتبر الاختبار المخطط له اختبارًا ناجحًا، ولا يعتبر فحص النصوص دليلًا على السلوك الفعلي للمنصة.

---

## 25. المراجعة المستقلة

لا تستخدم المهارة الخاضعة للتقييم بوصفها سلطة لقبول نفسها.

### حالات النتائج

| Status | Meaning |
|---|---|
| PASS | تحقق المعيار بالأدلة |
| FAIL | فشل المعيار |
| PARTIAL | تحقق جزئي |
| BLOCKED | تعذر التحقق بسبب مانع |
| UNKNOWN | النتيجة غير مؤكدة |
| N/A | غير منطبق مع توضيح السبب |

### القرار النهائي

| Decision | Meaning |
|---|---|
| GO | جميع البوابات الإلزامية مستوفاة |
| NO-GO | وجود فشل يمنع الانتقال |
| BLOCKED | عدم توفر شرط أو دليل إلزامي |

يمكن اعتماد نتائج جزئية محددة النطاق، لكن لا يجوز استخدامها لتجاوز متطلبات الدمج أو النشر الإلزامية.

تُعاد الاختبارات المتأثرة فقط بعد المعالجة، مع إعادة الفحوصات الإلزامية عند الحاجة.

---

## 26. بوابات الدمج والنشر

### Merge Gate

- [ ] اعتماد نطاق المرحلة.
- [ ] اعتماد التصميم.
- [ ] اكتمال تنفيذ المهارة.
- [ ] إغلاق متطلبات التراخيص.
- [ ] نجاح الاختبارات الإلزامية.
- [ ] اكتمال المراجعة المستقلة.
- [ ] التحقق من Source SHA.
- [ ] التحقق من Target SHA.
- [ ] التحقق من حماية المصدر والهدف أثناء الدمج.
- [ ] التحقق من Required Checks.
- [ ] الحصول على تصريح الدمج.
- [ ] التحقق من النتيجة الفعلية بعد الدمج.

### Release Gate

- [ ] اعتماد رقم الإصدار.
- [ ] التحقق من اتساق ملفات الإصدار.
- [ ] تحديث Changelog.
- [ ] إعداد Release Notes.
- [ ] بناء الحزمة النهائية.
- [ ] التحقق من سلامة الحزمة.
- [ ] التحقق من التراخيص والملفات المضمنة.
- [ ] التحقق من عدم وجود بيانات حساسة.
- [ ] التحقق من Tag والالتزام المرتبط به.
- [ ] الحصول على تصريح النشر.
- [ ] التحقق من GitHub Release بعد النشر.
- [ ] التحقق من الأصول المنشورة وبصماتها.

### Cleanup Gate

- [ ] التحقق من نجاح الدمج.
- [ ] التحقق من عدم وجود عمل غير مدمج.
- [ ] التحقق من عدم وجود تبعيات نشطة.
- [ ] الحصول على تصريح الحذف.
- [ ] حذف الفرع المحدد فقط.
- [ ] التحقق من الحالة النهائية.

---

## 27. إدارة المخاطر

| Risk ID | Risk | Mitigation |
|---|---|---|
| P10-R01 | ازدواجية المهارات | مصفوفة التداخل قبل التصميم |
| P10-R02 | تعارض التراخيص | تدقيق حقوق كل مصدر |
| P10-R03 | تضخم التعليمات | Progressive Disclosure |
| P10-R04 | استدعاء مهارة غير مناسبة | اختبارات التوجيه |
| P10-R05 | كسر المهارات الحالية | اختبارات الانحدار المستهدفة |
| P10-R06 | تعارض الإصدارات | SemVer والتحقق من الاتساق |
| P10-R07 | اختلاف إمكانات المنصات | Capability-aware Execution |
| P10-R08 | آثار غير مصرح بها | Zero Footprint |
| P10-R09 | اعتماد ذاتي | Independent Acceptance |
| P10-R10 | تسريب البيانات | Privacy & Disclosure Gates |
| P10-R11 | دمج غير آمن | Source/Target Protection |
| P10-R12 | نشر حزمة غير مطابقة | Candidate & Artifact Verification |
| P10-R13 | فقدان حالة التنفيذ | Verified Checkpoints |
| P10-R14 | توسع غير منضبط | Single Skill Scope; P10-02 limited host integration |
| P10-R15 | تثبيت أدوات غير آمنة | Dependency Review & Authorization |

---

## 28. سجل متابعة المراحل

| Phase | Version | Status |
|---|---|---|
| P10-00 | Baseline | MERGED (readiness; no standalone release) |
| P10-01 | 0.2.0 | v0.2.0 PUBLISHED; behavioral tests ACCEPTED / CLOSED; qualified lifecycle evidence ACCEPTED; stage CLOSED |
| P10-02 | 0.3.0 | IN PROGRESS — DSH-04 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-05 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-06 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-07 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-08 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-09 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-10 OPEN (A PARTIAL, B scoped PASS, C accepted, D pending); 9/12 (75%) |
| P10-03 | 0.4.0 | PLANNED |
| P10-04 | 0.5.0 | PLANNED |
| P10-05 | 0.6.0 | PLANNED |
| P10-06 | 0.7.0 | PLANNED |
| P10-07 | 0.8.0 | PLANNED |
| P10-08 | 0.9.0 | PLANNED |
| P10-09 | 0.10.0 | PLANNED |
| P10-10 | 0.11.0 | PLANNED |

### حالات المرحلة

- PLANNED
- RESEARCH
- DESIGN
- APPROVAL_PENDING
- IMPLEMENTATION
- VERIFICATION
- INDEPENDENT_REVIEW
- BLOCKED
- ACCEPTED
- MERGED
- RELEASED
- CLOSED

لا يتم الانتقال إلى المرحلة التالية قبل إغلاق المرحلة السابقة، أو اعتماد استثناء صريح يحدد التبعيات والآثار المتبقية.

---

## 29. القرارات المطلوبة قبل التنفيذ

| ID | Decision | Recommendation |
|---|---|---|
| P10-D01 | نطاق التوسع | 6 مهارات جديدة و3 مهارات مطورة ومرحلة تكامل DSH مستقلة |
| P10-D02 | عدد المهارات المستهدف | 32 |
| P10-D03 | دمج Business Analysis وRequirements Engineering | مهارة موحدة |
| P10-D04 | دمج SemVer مع إدارة التكامل | تطوير المهارة القائمة |
| P10-D05 | دمج UI/UX والهوية البصرية | Design Exploration |
| P10-D06 | دمج Motion & Interaction | Interactive Prototyping |
| P10-D07 | ترتيب المراحل | التسلسل المعدل المعتمد: DSH في P10-02 وترحيل المراحل التالية |
| P10-D08 | استراتيجية الإصدارات | إصدار Minor مستهدف لكل مرحلة وظيفية |
| P10-D09 | استراتيجية الفروع | فرع مستقل من develop لكل مرحلة |
| P10-D10 | استراتيجية النشر | إصدار مستقر لكل مرحلة بعد الاعتماد |
| P10-D11 | منهجية المصادر | دراسة ومقارنة ومزيج انتقائي |
| P10-D12 | استراتيجية التحقق | اختبارات مستهدفة وقبول مستقل |
| P10-D13 | توسيع المضيفين والتوزيع | DSH في P10-02؛ حزمة مستقلة ومصدر مهارات موحد، مع اعتماد التصميم والتنفيذ لاحقًا |

اعتمد مالك المشروع الخطة وتوجه القرارات P10-D01–P10-D12 مبدئيًا بتاريخ 2026-12-04؛ تناقش التفاصيل ويعتمد القرار النهائي عند تنفيذ المرحلة ذات العلاقة. لا يعد الاعتماد المبدئي تصريحًا بالتنفيذ أو الدمج أو النشر.

---

## 30. Definition of Done

تعتبر المرحلة مكتملة عند تحقق جميع الشروط التالية:

- تنفيذ المهارة أو تكامل المضيف ضمن النطاق المعتمد.
- عدم وجود ازدواجية غير معالجة.
- اكتمال توثيق المصادر والتراخيص.
- نجاح الاختبارات الإلزامية.
- اكتمال المراجعة المستقلة.
- تحديث التوجيه والفهرس.
- تحديث الإصدار والتوثيق.
- نجاح بناء الحزمة.
- اعتماد المرشح.
- الدمج المصرح به.
- النشر المصرح به.
- التحقق من الإصدار المنشور.
- إغلاق الفرع وفق الضوابط.
- حفظ نقطة الاستئناف للمرحلة التالية.

---

## 31. Final Program Closure — P10-FINAL

مرحلة إغلاق البرنامج وليست مهارة إضافية.

### المتطلبات

- [ ] التحقق من العدد النهائي للمهارات.
- [ ] التحقق من عدم ازدواجية المسؤوليات.
- [ ] التحقق من سلامة التوجيه بين المهارات.
- [ ] التحقق من اتساق المعرّفات التقنية.
- [ ] التحقق من التراخيص والمصادر المضافة.
- [ ] التحقق من المخططات والتوثيق.
- [ ] التحقق من الحزمة النهائية.
- [ ] التحقق من التوافق مع ChatGPT وCodex وDSH ضمن الإصدارات والقدرات المثبتة.
- [ ] التحقق من Zero Footprint.
- [ ] مراجعة نتائج الإصدارات السابقة.
- [ ] توثيق القيود والمخاطر المتبقية.
- [ ] إعداد التقرير النهائي.
- [ ] اعتماد إغلاق برنامج P10.

لا تتضمن هذه المرحلة إعادة الاختبارات المقبولة دون سبب، ولا رفع الإصدار إلى 1.0.0 تلقائيًا.

---

## 32. Target Outcome

| Metric | Baseline | Target |
|---|---:|---:|
| Total Skills | 26 | 32 |
| New Skills | 0 | 6 |
| Extended Skills | 0 | 3 |
| Skill Development Stages | 0 | 9 |
| Host Expansion Stages | 0 | 1 |
| Total Functional Stages | 0 | 10 |
| Duplicate Responsibilities | To be assessed | No unresolved duplication |
| License Compliance | Existing baseline | All adopted sources verified |
| Independent Acceptance | Existing baseline | All affected skills evaluated |
| Target Version | 0.1.0 | 0.11.0 |

---

## 33. Current Checkpoint

**Current: P10-02 IN PROGRESS — DSH-04 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-05 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-06 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-07 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-08 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-09 CLOSED (ACCEPTED WITH LIMITATIONS); DSH-10 OPEN (A PARTIAL, B scoped PASS, C accepted, D pending); 9/12 (75%).** See the [closure ledger](P10_02_DSH_SKILL_DISCOVERY_EVIDENCE.md#owner-scoped-acceptance-and-closure) and [DSH-05 evidence](P10_02_DSH_ORCHESTRATION_EVIDENCE.md). See the [DSH-06 closure and deferred verification](P10_02_DSH_EXECUTION_EVIDENCE.md#owner-scoped-closure). DSH-07 Build & Test was authorized; see [recovery evidence](P10_02_DSH_RECOVERY_EVIDENCE.md). Owner accepted DSH-07 within documented limitations. DSH-10 retains the relevant runtime checks listed in the recovery evidence ledger. Resume Group D only via Codex Local and DSH Desktop after technical environment verification. The owner approved scoped reinitialization of the development DSH installation. Protect user projects, keys and data outside the approved scope. Clean baseline and isolation remain unverified. DSH-11 and DSH-12 have not started. See the [DSH-10 checkpoint](P10_02_DSH_REGRESSION_EVIDENCE.md#dsh-10-stop-checkpoint-2026-12-08).

**Deferred DSH-08/09 icon requirement:** In DSH-08 set `icon` and `exports["./icon"]` to `./assets/composer-icon.png` and add the asset to `files`, preserving runtime exports and configuration. Inspect the actual packed archive for path containment, PNG format, size (≤256 KiB), digest and artwork provenance/licensing. See the [pinned bundle example](https://github.com/abinadwan/DSH-ABINADWAN-Plugins-Suite/blob/46694eaeb5dfa32fa6ccd44f5cdc298b9cad09f2/package.json). In DSH-09 visually verify the icon in the approved bundle's Plugin Manager entry and details page, without generic fallback or metadata errors. Archive presence is not UI evidence. No packaging, linking or installation during DSH-07.

**Historical controlled retry:** The owner closed the historical package manager investigation and authorized a bounded retry. [Retry evidence](P10_02_DSH_SKILL_DISCOVERY_EVIDENCE.md#controlled-shared-profile-runtime-continuation): SD-01 PASS retained, SD-02/04/05 PARTIAL, SD-03/06 PASS within observed scope, fixture removed. No DSH-05 progression.

**Historical investigation state:** The owner accepted the shared-profile observations as interim evidence only. SD-01 remains PASS (local/static), SD-02 and SD-06 PARTIAL, SD-03–SD-05 BLOCKED. The [read-only investigation](P10_02_DSH_SKILL_DISCOVERY_EVIDENCE.md#package-manager-root-cause-investigation) does not qualify an immediate retry. Obtain owner review before reinstalling or advancing.

### Historical checkpoints

Pre-release execution checkpoint (2026-12-05): P10-00 and P10-01 alpha integrated into develop at `98cf1c66d2ad5181b6affaec51c1206847e74430`; see [Project state](PROJECT_STATE.md) and [native runtime ledger](P10_01_RUNTIME.md). Native behavioral content 18/18 PASS and both controls content PASS (2/2); CTRL02 observed routing PASS in both trials. Target Sources evidence 10/19 concrete positive scenarios (AC01 targeted repeat added); activation and artifact-binding gaps remain. AC11 both variants PASS (counted once). Owner accepted behavioral results and closed the test cycle on 2026-12-05; additional Sources collection and repeated tests waived. Exact installed artifact identity remains unverified; actual native upgrade/rollback NOT RUN and deferred as separate lifecycle/release-readiness matters. No further behavioral tests scheduled; release and stage closure remain separate. Stable v0.1.0 unchanged; no new merge or release authorized. The owner approved the DSH roadmap amendment (P10-D13) on 2026-12-05; P10-02 is the next planned phase after P10-01 closure, not authorized for implementation. The original planning checkpoint below is historical.

Post-publication checkpoint (2026-12-05): [DevOrch v0.2.0](https://github.com/abinadwan/DevOrch/releases/tag/v0.2.0) is the latest stable release, tagged at `dbf1002ebf008988226162c4ff5e842e97b77345`. The downloaded plugin ZIP matched the approved digest and inventory. The stable Marketplace catalog pins this release commit. Native upgrade, rollback and exact installed artifact evidence remain open; P10-01 closure remains pending. P10-02 implementation has not started.

- Program: P10.
- Plan Status: PROVISIONALLY APPROVED (2026-12-04).
- Next Phase: P10-00 (PENDING; not started).
- Implementation Status: NOT STARTED.
- Source Adoption: NOT AUTHORIZED.
- Repository Modification: DOCUMENTATION ONLY AUTHORIZED (this plan, roadmap, README and project state); implementation NOT AUTHORIZED.
- Merge Authorization: NOT GRANTED.
- Release Authorization: NOT GRANTED.

Next Action:

عند تصريح مالك المشروع ببدء التنفيذ، التحقق من الحالة الفعلية للمستودع وسياسة الإصدارات، ومناقشة القرارات المتصلة بالمرحلة واعتمادها، وإغلاق P10-00 قبل الانتقال إلى P10-01.

---

End of P10 Development Roadmap.

Closure checkpoint (2026-12-06): P10-01 ACCEPTED / CLOSED by owner with [qualified lifecycle evidence](P10_01_RUNTIME.md#stable-lifecycle-acceptance-and-stage-closure-2026-12-06). ChatGPT native alpha-to-stable update and visible identity PASS, tested downgrade BLOCKED by host, restore N/A; Codex fresh Marketplace installation and source pin PASS. Stable-to-stable Marketplace upgrade, other rollback paths and exact installed-byte/session binding remain unverified or not run. No repeat of accepted behavioral tests. P10-02 is next for DSH-01 research and licensing and design decisions; implementation and candidate preparation require their own approval. Earlier pending closure statements are historical.

## P10-02 DSH-01 research checkpoint (2026-12-06)

Owner approved preliminary DSH-D01–D10 architecture. DSH-01 pinned-source research and limited 26/26 frontmatter checks recorded in [P10_02_DSH_RESEARCH.md](P10_02_DSH_RESEARCH.md). Exact DSH reference dsh-v0.2.2-rc.5 at `9c2670d3bce5275e0d1610272958121af87787bb`; triage model invocation is disabled by existing metadata. DSH-01 research complete within scope, owner review pending. DSH-02 capability matrix and DSH-03 full skill audit next; adapter, dependency and runtime verification remain open. No implementation, candidate bump, merge, publication or Marketplace change authorized. Stable v0.2.0 and 26 skills unchanged.

## P10-02 DSH-02 capability checkpoint (2026-12-06)

See [Host capability matrix](P10_02_DSH_CAPABILITY_MATRIX.md): 14 source/design capability rows across ChatGPT, Codex and pinned DSH 0.2.2-rc.5. DSH-02 PARTIAL: matrix recorded; target-session preflight HC-P01–P03 NOT RUN. DSH-03 static audit is next after qualified checkpoint review; later native validation and design approval remain separate. No implementation, candidate preparation, merge or publication authorized; stable v0.2.0 and 26 skills unchanged.

## P10-02 DSH-02 native preflight checkpoint (2026-12-06)

Windows DSH Desktop `0.2.2-rc.5` was tested in a fresh session against evidence anchor `3c01929b2ee43bef9abe69cb28de2a6f1ba1fd70`. [native DSH-02 runtime evidence](P10_02_DSH_CAPABILITY_MATRIX.md#6-native-windows-preflight-2026-12-06) records HC-P01 (PASS), HC-P02 (PARTIAL) and HC-P03 (PASS). Progress: 1/12 (8.33%) complete within scope. DSH-02 awaits qualified owner review; DSH-03–DSH-12 remain pending. Next eligible action after approval: static KEEP / ADAPT / BLOCKED audit of 26 canonical skills, carrying forward the open native checks. Stable v0.2.0 and DSH-D01–D10 remain the governing baseline.

## P10-02 DSH-03 compatibility checkpoint (2026-12-06)

Owner accepted DSH-02 within the study and operational matrix recorded at `88d2058074a8404fab3e01ca788e6637e98187f4`, including its partial outcomes and limitations. The canonical DevOrch-package portion of HC-P02 moves to DSH-04. HC-P04 stays in DSH-06, HC-P05 in DSH-07 and HC-P06 in DSH-08/09/10.

[DSH-03 skill compatibility audit](P10_02_DSH_SKILL_AUDIT.md) covers all 26 skills at the approved source tree. **19 KEEP / 5 ADAPT / 2 BLOCKED.** Scope progress is 3/12 deliverables complete (25%), with DSH-03 awaiting owner acceptance and the first two tasks scoped complete (2/12, 16.67%). DSH-04–DSH-12 are pending. The next gate is owner acceptance of DSH-03 before DSH-04 design. Stable v0.2.0 remains the project baseline.

## P10-02 DSH-04 discovery design checkpoint

Owner accepted the DSH-03 static audit at `deaef4d2e9a3242bc2c98046557be8aa9ee59180` (19 KEEP / 5 ADAPT / 2 BLOCKED). Progress is 3/12 (25%) complete within approved scope. [DSH-04 discovery design and proposed acceptance](P10_02_DSH_SKILL_DISCOVERY_DESIGN.md) awaits approval for implementation. The exact-package HC-P02 check is included in the design and requires separate Desktop profile authorization. The two delegation-dependent skills remain BLOCKED pending DSH-06. HC-P04–HC-P06 retain their assigned stages. DSH-05 remains pending DSH-04 acceptance.

## DSH-04 execution checkpoint

Owner approved the design at `6790b516d7b34836070ce5ea65ca8e5b681a5253`. [Execution evidence](P10_02_DSH_SKILL_DISCOVERY_EVIDENCE.md) records SD-01 PASS for the local/static fixture and SD-02–SD-06 BLOCKED at the Desktop isolation gate, before installation. The DevOrch-package portion of HC-P02 remains pending. DSH-04 is open for review and DSH-05 remains pending. Progress is 3/12 (25%) within approved scope.

The owner subsequently authorized DSH-04 execution on the current shared Desktop `desktop` profile and waived independent isolation and pre-test backup/restore, accepting the residual risk of hidden collisions. See the [execution ledger](P10_02_DSH_SKILL_DISCOVERY_EVIDENCE.md#superseding-execution-authorization). No clean-install, independent isolation, upgrade or rollback claim follows; DSH-05 remains gated on owner acceptance.

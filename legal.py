"""Legal texts for the VersoHub apps, hosted on versohub.net.

These are the apps' own privacy policies and terms, moved here verbatim in
substance from their previous locations (kept in "original" for reference;
those pages still work). Do not edit the wording here without updating the
apps' own copies too. Bodies are clean HTML fragments rendered by build.py
inside the site layout; each language carries that language's version of the
original bilingual document.
"""

LEGAL = {
    "privacy": {
        "masroof": {
            "original": "https://masroof-notify.abdallahmohey.workers.dev/privacy",
            "ar": {
                "title": "مصروف البيت — سياسة الخصوصية",
                "updated": "آخر تحديث: ديسمبر 2026 · المطوّر: VersoHub",
                "body": """
<h2>ما نجمعه</h2>
<p>الاسم الذي تكتبه، ودورك في البيت (زوج أو زوجة)، والطلبات والبنود والمبالغ والدفعات التي تسجلونها، وصور التحويل إن أرفقتموها. عند الدخول بحساب جوجل نحفظ بريدك الإلكتروني لربط حسابك. ونحفظ رمز إشعارات الهاتف لإرسال التنبيهات.</p>
<h2>كيف نستخدمه</h2>
<p>فقط لتشغيل التطبيق: مزامنة طلبات البيت بين أفراده وإرسال الإشعارات. لا نبيع البيانات ولا نشاركها مع أي جهة إعلانية، ولا يوجد في التطبيق إعلانات أو تتبع.</p>
<h2>أين تُحفظ</h2>
<p>على Google Firebase (Firestore) في أوروبا. لا يرى بيانات البيت إلا أفراده الذين انضموا بكود البيت. تمر الإشعارات عبر خدمة Cloudflare Workers وخدمة إشعارات جوجل دون حفظ محتوى الطلبات.</p>
<p>وعلى هاتفك، يحتفظ التطبيق بنسخة من بيانات البيت داخل مساحته الخاصة التي يحميها نظام أندرويد من التطبيقات الأخرى. هذه النسخة غير مشفّرة بمفتاح خاص بالتطبيق، لذلك ننصح بتفعيل قفل الشاشة على هاتفك.</p>
<h2>حذف البيانات</h2>
<p>من داخل التطبيق: الإعدادات ← «حذف حسابي وبياناتي». إن كنت آخر فرد في البيت يُحذف البيت كله. أو راسلنا على <a href="mailto:support@versohub.net">support@versohub.net</a> وسنحذف بياناتك خلال 30 يوماً.</p>
<h2>التواصل</h2>
<p><a href="mailto:support@versohub.net">support@versohub.net</a></p>
""",
            },
            "en": {
                "title": "Masroof El Beit — Privacy Policy",
                "updated": "Last updated: December 2026 · Developer: VersoHub",
                "body": """
<p>Masroof El Beit stores the name you enter, your household role, the requests, items, amounts and payments your household records, and transfer screenshots you attach. With Google sign-in we keep your email to link your account, and we keep a push token to send notifications. Data is used only to run the app (syncing a household and notifying its members). We do not sell or share data, and the app has no ads or tracking. Data is stored on Google Firebase (Firestore, Europe) and is visible only to members of the same household. On your phone, the app keeps a copy in its private storage, which Android protects from other apps; that copy is not encrypted with an app-specific key, so we recommend a screen lock. Delete your data in the app (Settings → Delete my account and data) or email <a href="mailto:support@versohub.net">support@versohub.net</a>; we delete it within 30 days.</p>
""",
            },
        },
        "sirr": {
            "original": "https://gist.github.com/AbdallahMoheye/eae216d3cbd990fd956d2783ea7c8fcb",
            "ar": {
                "title": "سر — سياسة الخصوصية",
                "updated": "المطوّر: VersoHub · التواصل: support@versohub.net · سارية من: 21 ديسمبر 2026",
                "body": """
<p>سر تطبيق أندرويد لإدارة كلمات المرور، ومعه إضافة لمتصفح كروم. صُمّم بحيث لا يستطيع أحد غيرك قراءة كلمات مرورك، ولا نحن.</p>
<p><b>ما يبقى على هاتفك:</b> تُحفظ حساباتك وكلمات مرورك وملاحظاتك على جهازك فقط. وهي مشفّرة بخوارزمية AES-256-GCM، بمفتاح مشتق من كلمة مرورك الرئيسية بخوارزمية Argon2id. لا نستلم كلمة مرورك الرئيسية ولا حساباتك ولا المفتاح، وليست لدينا خوادم تحفظ بياناتك.</p>
<p><b>النسخ الاحتياطي على Google Drive (اختياري):</b> إذا سجّلت الدخول بحساب Google، يرفع سر خزنتك مشفّرة إلى مجلد مخفي خاص بالتطبيق في حساب Drive الخاص بك. لا يرى سر إلا الملفات التي أنشأها هو، ولا يمكن قراءة هذه الملفات دون كلمة مرورك الرئيسية. ويُستخدم بريدك على Google فقط لعرض الحساب المتصل والتعرّف على حساب المطوّر نفسه.</p>
<p><b>كود الاسترداد (اختياري):</b> إن أنشأت كود استرداد، يُشفَّر مفتاح الخزنة به أيضًا (Argon2id) حتى تستطيع فتح خزنتك إن نسيت كلمة مرورك. لا نستلم الكود ولا يُحفظ على هاتفك، ويُعرض لك مرة واحدة. احتفظ به في مكان آمن، فمن يملكه مع ملف خزنتك يستطيع فتحها.</p>
<p><b>إضافة كروم:</b> تنزّل الإضافة الملف المشفّر نفسه من حسابك على Drive، وتفكّ تشفيره داخل متصفحك بعد إدخال كلمة مرورك الرئيسية. ويبقى المفتاح في ذاكرة الجلسة إلى أن تُقفل الإضافة (بعد 15 دقيقة افتراضيًا، أو عند إغلاق كروم). أيقونات المواقع في الإضافة مقفولة افتراضيًا، وإن فعّلتها تُطلب من خدمة الأيقونات لدى Google باسم نطاق الموقع فقط.</p>
<p><b>فحص التسريب:</b> يرسل سر أول 5 أحرف فقط من بصمة SHA-1 لكل كلمة مرور إلى خدمة Have I Been Pwned، وتتم المقارنة على هاتفك. لا تغادر كلمات مرورك جهازك أبدًا.</p>
<p><b>أيقونات المواقع (اختيارية، ويمكن إيقافها):</b> تُطلب الأيقونات باسم نطاق الموقع فقط، من خدمتي الأيقونات لدى Google وDuckDuckGo. وتُحفظ الأيقونات المنزّلة على هاتفك باسم مشفّر (بصمة) لا باسم النطاق نفسه.</p>
<p><b>الملء التلقائي:</b> عند تفعيله، يُطلع أندرويد سر على اسم التطبيق أو الموقع الذي تسجّل الدخول إليه، ليقترح الحساب المناسب. لا يحفظ سر هذه المعلومة ولا يرسلها. وإن فعّلت «عرض حساباتي قبل الفتح» (مقفول افتراضيًا)، تُحفظ على هاتفك أسماء حساباتك ومواقعها، دون كلمات المرور، بشكل غير مشفّر حتى تظهر قبل فتح الخزنة.</p>
<p><b>المشتريات وأكواد الهدايا:</b> تتم الاشتراكات عبر Google Play، ولا نستلم بيانات الدفع. نعرف من Google Play فقط ما إذا كان اشتراكك مفعّلًا. وعند استخدام كود هدية، يُسجَّل بريدك على Google ووقت الاستخدام على الكود في خادمنا (Firebase) حتى يعمل الكود لصاحبه فقط.</p>
<p><b>بلا تتبّع:</b> لا إعلانات، ولا أدوات تحليل، ولا تتبّع، ولا بيع أو مشاركة لأي بيانات شخصية.</p>
<p><b>حذف بياناتك:</b> يحذف خيار «مسح كل شيء» في الإعدادات الخزنة من هاتفك، ويحذف أيضًا ملفات النسخ الاحتياطي الخاصة بسر من Google Drive إن كنت مسجّلًا الدخول. وإن تعذّر الوصول إلى Drive يخبرك التطبيق أن نسخ Drive قد تكون باقية؛ ويمكنك حذفها بنفسك من Google Drive ← الإعدادات ← إدارة التطبيقات ← سر ← حذف بيانات التطبيق المخفية. وحذف التطبيق يزيل الخزنة من هاتفك. أما ملفات النسخ الاحتياطي التي صدّرتها بنفسك فحذفها إليك.</p>
<p><b>الأطفال:</b> سر غير موجّه للأطفال دون 13 عامًا.</p>
<p><b>التغييرات:</b> إذا تغيّرت هذه السياسة، سنحدّث هذه الصفحة وتاريخ سريانها.</p>
<p><b>التواصل:</b> <a href="mailto:support@versohub.net">support@versohub.net</a></p>
""",
            },
            "en": {
                "title": "Sirr — Privacy Policy",
                "updated": "Developer: VersoHub · Contact: support@versohub.net · Effective: 21 December 2026",
                "body": """
<p>Sirr is a password manager for Android, with a companion Chrome extension. It is built so that nobody but you can read your passwords. That includes us.</p>
<p><b>What stays on your phone.</b> Your accounts, passwords and notes are stored only on your device. They are encrypted with AES-256-GCM using a key derived from your master password (Argon2id). We never receive your master password, your accounts or the key. We run no servers that hold your data.</p>
<p><b>Google Drive backup (optional).</b> If you sign in with Google, Sirr uploads your vault, already encrypted, to a hidden app folder in your own Google Drive (the "appDataFolder" scope). Sirr can see only the files it created there. The files cannot be read without your master password. Sirr uses your Google email address only to show which account is connected and to recognise the developer's own account.</p>
<p><b>Recovery code (optional).</b> If you create a recovery code, the vault key is also encrypted with it (Argon2id) so you can open your vault if you forget your master password. We never receive the code and it is not stored on your phone; it is shown to you once. Keep it somewhere safe: anyone who has it and your vault file can open the vault.</p>
<p><b>Chrome extension.</b> The extension downloads the same encrypted file from your Google Drive and decrypts it in your browser after you enter your master password. While it is unlocked, the key is kept in the browser's session memory, and it is cleared when the extension locks (after 15 minutes by default, or when Chrome closes). Site icons in the extension are off by default; if you turn them on, they are requested from Google's icon service using only the site's domain.</p>
<p><b>Leak check.</b> When you check for leaked passwords, Sirr sends only the first 5 characters of a SHA-1 hash of each password to the Have I Been Pwned service (api.pwnedpasswords.com). The comparison happens on your phone. Your passwords never leave the device.</p>
<p><b>Website icons (optional, can be turned off).</b> To show icons, Sirr requests them using only the website's domain name, from Google's and DuckDuckGo's icon services. Downloaded icons are cached on your phone under a hashed name, not the domain itself.</p>
<p><b>Autofill.</b> When you allow it, Android's autofill service shows Sirr the names of the app or website you are signing into, so it can suggest the right account. Sirr does not store or send this information. If you turn on "Show my accounts before unlocking" (off by default), the names of your accounts and their sites, never the passwords, are kept on your phone unencrypted so they can appear before the vault is opened.</p>
<p><b>Purchases and gift codes.</b> Subscriptions are processed by Google Play. We do not receive your payment details. We only learn from Google Play whether your subscription is active. When you redeem a gift code, your Google email and the time are recorded on that code on our server (Firebase) so it works only for its owner.</p>
<p><b>No tracking.</b> Sirr contains no ads, no analytics and no third-party tracking. It does not sell or share personal data.</p>
<p><b>Deleting your data.</b> "Erase everything" in Settings deletes the vault from your phone and, when you are signed in, also deletes Sirr's backup files from your Google Drive. If Drive cannot be reached, the app tells you the Drive copies may remain; you can delete them yourself from Google Drive → Settings → Manage apps → Sirr → Delete hidden app data. Uninstalling the app removes the vault from your phone. Backup files you exported yourself are yours to delete.</p>
<p><b>Children.</b> Sirr is not directed at children under 13.</p>
<p><b>Changes.</b> If this policy changes, we will update this page and its effective date.</p>
""",
            },
        },
        "ishtirakati": {
            "original": "https://curadex.app/ishtirakati/privacy.html",
            "ar": {
                "title": "سياسة الخصوصية — اشتراكاتي",
                "updated": "آخر تحديث: 15 ديسمبر 2026",
                "body": """
<p>توضّح هذه السياسة كيف يتعامل تطبيق <b>اشتراكاتي</b> (My Subscriptions) من <b>VersoHub</b> مع بياناتك. المبدأ الأساسي: <b>بياناتك على هاتفك</b>، ولا تُنسخ إلى حسابك إلا إذا ربطت حساب جوجل بنفسك.</p>
<h2>1. البيانات التي تدخلها</h2>
<ul>
<li>الاشتراكات والالتزامات: الاسم، المبلغ، العملة، المواعيد، طريقة الدفع، الملاحظات، وما سجّلته من مدفوعات.</li>
<li>الجمعيات: اسمها، صاحبها ورقمه إن أدخلته، القسط، عدد الأسماء، أدوارك، شريكك في الاسم، وأسماء الأعضاء وأرقامهم إن كنت صاحب الجمعية.</li>
<li>اسمك (اختياري) وإعداداتك (اللغة، التذكير، أسعار العملات).</li>
</ul>
<p>تُحفظ هذه البيانات على هاتفك فقط. عند اختيار جهة اتصال من دفتر الهاتف، يصل للتطبيق الاسم والرقم الذي اخترته فقط، ولا يقرأ التطبيق باقي جهات الاتصال.</p>
<h2>2. عند ربط حساب جوجل (اختياري)</h2>
<p>إذا ربطت حساب جوجل نحفظ بريدك الإلكتروني ومعرّف الحساب، ونحفظ نسخة من بياناتك في Google Firebase (Cloud Firestore، أوروبا) لتعود إليك على هاتف جديد. لا يستطيع أحد غيرك قراءة هذه النسخة.</p>
<h2>3. Pro وأكواد الهدايا</h2>
<p>الاشتراك في Pro يتم عبر Google Play، ولا نرى بيانات الدفع أو البطاقة. عند تفعيل كود هدية نسجّل في سجل الكود البريد الإلكتروني الذي فعّله ووقت التفعيل، حتى يعمل الكود لصاحبه فقط.</p>
<h2>4. ما لا نفعله</h2>
<ul>
<li>لا إعلانات، ولا أدوات تتبّع أو تحليلات.</li>
<li>لا نبيع بياناتك ولا نشاركها مع أي طرف.</li>
<li>التذكيرات تعمل على هاتفك نفسه دون خادم.</li>
</ul>
<p>لعرض شعارات الخدمات (مثل نتفليكس) يطلب التطبيق الشعار من خدمة شعارات جوجل بعنوان موقع الخدمة فقط، دون أي بيانات عنك.</p>
<h2>5. القفل بالبصمة وحفظ البيانات على الهاتف</h2>
<p>يستخدم نظام الهاتف للتحقق من البصمة، ولا يصل التطبيق إلى بصمتك. قفل البصمة يمنع فتح التطبيق فقط، ولا يشفّر البيانات: تُحفظ بياناتك في مساحة التطبيق الخاصة على هاتفك التي يحميها نظام أندرويد من التطبيقات الأخرى، لكنها غير مشفّرة بمفتاح خاص بالتطبيق. وملفات التصدير أو المشاركة التي تُنشئها غير مشفّرة أيضًا، فاحفظها أو شاركها بحذر.</p>
<h2>6. حذف البيانات</h2>
<p>من داخل التطبيق: الإعدادات ← «امسح نسختي من الحساب» لحذف النسخة المحفوظة في حسابك. حذف التطبيق من الهاتف يحذف البيانات المحفوظة عليه. أو راسلنا على <a href="mailto:support@curadex.app">support@curadex.app</a> ونحذف بياناتك خلال 30 يومًا.</p>
<h2>7. الأطفال</h2>
<p>التطبيق موجّه للبالغين ولا يستهدف الأطفال.</p>
<h2>8. التواصل</h2>
<p><a href="mailto:support@curadex.app">support@curadex.app</a></p>
""",
            },
            "en": {
                "title": "Privacy Policy — My Subscriptions (اشتراكاتي)",
                "updated": "Last updated: 15 December 2026",
                "body": """
<p>My Subscriptions by VersoHub keeps your data on your phone. The subscriptions, dues, savings circles (members and phone numbers you enter), payments, your optional name and settings are stored on the device only. When you pick a contact, the app receives only that contact's name and number.</p>
<p><b>Google account (optional):</b> if you link it, we keep your email and account id and store a copy of your data in Google Firebase (Cloud Firestore, Europe), readable only by you, so it comes back on a new phone.</p>
<p><b>Pro and gift codes:</b> Pro is bought through Google Play; we never see payment details. Redeeming a gift code records the redeeming email and time on that code so it works only for its owner.</p>
<p><b>We don't:</b> show ads, use analytics or tracking, or sell or share data. Reminders run on the phone. Service logos are requested from Google's favicon service with the service's web address only. Fingerprint unlock uses the phone's own system; the app never sees your fingerprint. The fingerprint lock only stops the app from opening; it does not encrypt your data. Data is kept in the app's private storage, which Android protects from other apps, but it is not encrypted with an app-specific key, and export or share files you create are not encrypted either.</p>
<p><b>Deletion:</b> in the app, Settings → "Delete my account copy" removes the copy in your account; uninstalling removes the data on the phone. Or email <a href="mailto:support@curadex.app">support@curadex.app</a> and we delete your data within 30 days. The app is for adults and not directed at children.</p>
""",
            },
        },
        "curadex": {
            "original": "https://curadex.app/privacy.html",
            "ar": {
                "title": "سياسة الخصوصية — Curadex",
                "updated": "آخر تحديث: 5 ديسمبر 2026",
                "body": """
<p>توضّح هذه السياسة كيف يتعامل تطبيق <b>Curadex</b> («التطبيق») مع بياناتك. نحن نتعامل مع بياناتك الصحية بأقصى درجات الحرص، والمبدأ الأساسي لدينا: <b>بياناتك تبقى على هاتفك وفي حسابك أنت</b>.</p>
<h2>1. من نحن</h2>
<p>يُقدَّم التطبيق من <b>فيرسو هب لتجارة مستحضرات التجميل</b> (Verso Hub for Cosmetics Trading)، منشأة فردية مسجلة في جمهورية مصر العربية، العنوان: 8 شارع السلاموني، قليوب البلد، القليوبية. للتواصل في أي شأن يخص الخصوصية: <a href="mailto:support@curadex.app">support@curadex.app</a>.</p>
<h2>2. البيانات التي تدخلها في التطبيق</h2>
<ul>
<li>بيانات الملف الطبي لك ولأفراد عائلتك: الاسم، الصورة، تاريخ الميلاد، النوع، فصيلة الدم، الطول والوزن، الأمراض المزمنة، الحساسية، الأدوية، الملاحظات.</li>
<li>الملفات الطبية: صور وملفات PDF للتحاليل والأشعات والروشتات والتقارير وعلب الأدوية.</li>
<li>القراءات: الضغط والسكر وعدد أكواب الماء.</li>
<li>المواعيد والتذكيرات والشكاوى والملاحظات حسب التخصص.</li>
<li>جهة اتصال للطوارئ تختارها بنفسك من جهات الاتصال (الاسم والرقم فقط).</li>
</ul>
<p><b>تُحفظ كل هذه البيانات محليًا على هاتفك</b> داخل مساحة التطبيق الخاصة، ولا تُرسل إلى خوادم نملكها، فنحن لا نملك خوادم تخزّن بياناتك.</p>
<h2>3. متى تخرج بياناتك من هاتفك</h2>
<p>لا تخرج بياناتك من هاتفك إلا في الحالات التالية، وكلها بطلب منك:</p>
<div class="table-wrap"><table class="support-table legal-table">
<thead><tr><th scope="col">الميزة</th><th scope="col">ما يُرسل</th><th scope="col">إلى أين</th></tr></thead>
<tbody>
<tr><td data-label="الميزة">تسجيل الدخول بحساب Google</td><td data-label="ما يُرسل">الاسم والبريد الإلكتروني ومعرّف الحساب</td><td data-label="إلى أين">Google Firebase Authentication، لتعريفك فقط</td></tr>
<tr><td data-label="الميزة">النسخ الاحتياطي</td><td data-label="ما يُرسل">نسخة من قاعدة بيانات التطبيق وملفاتك</td><td data-label="إلى أين">مجلد مخفي خاص بالتطبيق داخل <b>حساب Google Drive الخاص بك</b>. لا نستطيع نحن الوصول إليه</td></tr>
<tr><td data-label="الميزة">القراءة بالذكاء الاصطناعي</td><td data-label="ما يُرسل">صورة أو ملف التقرير الذي تختار قراءته فقط</td><td data-label="إلى أين">خدمة Google Gemini عبر Firebase AI Logic، لاستخراج القيم وكتابة الملخص، ثم تعود النتيجة إلى هاتفك</td></tr>
<tr><td data-label="الميزة">إنشاء رابط للطبيب</td><td data-label="ما يُرسل">تقرير PDF تختار مشاركته</td><td data-label="إلى أين">مجلد «Curadex shared reports» في Google Drive الخاص بك، بصلاحية عرض لمن يملك الرابط، ويمكنك إيقافه في أي وقت</td></tr>
<tr><td data-label="الميزة">إرسال PDF</td><td data-label="ما يُرسل">تقرير PDF</td><td data-label="إلى أين">التطبيق الذي تختاره أنت (واتساب، البريد...)</td></tr>
<tr><td data-label="الميزة">كود هدية</td><td data-label="ما يُرسل">الكود وبريدك الإلكتروني على Google، فقط عند إدخالك كود هدية</td><td data-label="إلى أين">خدمة أكواد الهدايا المشتركة بين تطبيقات VersoHub (Google Firebase)، لربط الكود بحسابك حتى لا يُستخدم على حساب آخر</td></tr>
<tr><td data-label="الميزة">الاشتراك</td><td data-label="ما يُرسل">بيانات الشراء</td><td data-label="إلى أين">Google Play. نستلم حالة الاشتراك فقط ولا نرى بيانات الدفع</td></tr>
<tr><td data-label="الميزة">حماية التطبيق</td><td data-label="ما يُرسل">إشارات سلامة الجهاز والتطبيق</td><td data-label="إلى أين">Google Play Integrity و Firebase App Check، لمنع إساءة الاستخدام</td></tr>
</tbody></table></div>
<h3>القراءة بالذكاء الاصطناعي</h3>
<p>عند طلبك قراءة تقرير، يُرسل ملف التقرير وحده إلى Google لمعالجته وفق <a href="https://ai.google.dev/gemini-api/terms" rel="noopener" target="_blank">شروط Gemini API</a>. لا نحتفظ بنسخة منه على أي خادم. نستخدم حاليًا الفئة المجانية من الخدمة، وفيها قد تستخدم Google المحتوى المرسل لتحسين منتجاتها، وقد يراجعه موظفون لديها. لذلك لا يُرسل أي مستند إلا بعد موافقتك عليه في كل مرة، ولا ترسل مستندًا لا تريد مشاركته بهذه الطريقة. النتائج استرشادية وقد تحتوي على أخطاء، فراجعها دائمًا مع طبيبك.</p>
<h2>4. ما لا نفعله</h2>
<ul>
<li>لا نبيع بياناتك ولا نؤجرها ولا نشاركها مع معلنين أو وسطاء بيانات.</li>
<li>لا نعرض إعلانات ولا نستخدم أدوات تتبع إعلاني.</li>
<li>لا نستخدم بياناتك الصحية لأي غرض غير تشغيل الميزات التي تطلبها.</li>
</ul>
<h2>5. الأذونات التي يطلبها التطبيق</h2>
<ul>
<li><b>الكاميرا والصور والملفات:</b> لتصوير التقارير أو اختيارها.</li>
<li><b>جهات الاتصال:</b> عند اختيارك جهة اتصال للطوارئ فقط.</li>
<li><b>الإشعارات والمنبّهات الدقيقة:</b> لتذكيرك بالأدوية والمواعيد في وقتها.</li>
<li><b>الإنترنت:</b> للنسخ الاحتياطي والقراءة بالذكاء الاصطناعي والاشتراك.</li>
</ul>
<h2>6. الاحتفاظ بالبيانات وحذفها</h2>
<ul>
<li>تبقى بياناتك على هاتفك حتى تحذفها من التطبيق أو تحذف التطبيق.</li>
<li>يمكنك حذف حسابك ونسختك الاحتياطية من داخل التطبيق: <b>الإعدادات ← الحساب ← حذف الحساب والنسخة الاحتياطية</b>.</li>
<li>يمكنك أيضًا حذف النسخة الاحتياطية من Google Drive: الإعدادات ← إدارة التطبيقات ← Curadex ← حذف البيانات المخفية.</li>
</ul>
<h2>7. الأمان</h2>
<p>تنتقل البيانات عبر اتصالات مشفرة (HTTPS)، وتُحفظ النسخ الاحتياطية في حسابك على Google المحمي بكلمة مرورك. وعلى هاتفك، تُحفظ ملفاتك ونتائجك في مساحة التطبيق الخاصة التي يحميها نظام أندرويد من التطبيقات الأخرى، لكنها غير مشفّرة بمفتاح خاص بالتطبيق، وقفل التطبيق بالرمز أو البصمة يمنع فتحه فقط ولا يشفّر البيانات. لذلك ننصحك بتفعيل قفل الشاشة على هاتفك والتحقق بخطوتين على حساب Google.</p>
<h2>8. الأطفال</h2>
<p>التطبيق موجّه للبالغين الذين يديرون ملفاتهم وملفات أسرهم، بما فيها ملفات أطفالهم. لا نجمع عن قصد بيانات من أطفال يستخدمون التطبيق بأنفسهم.</p>
<h2>9. حقوقك</h2>
<p>وفق قانون حماية البيانات الشخصية المصري رقم 151 لسنة 2020 والقوانين المعمول بها في بلدك، لك الحق في الوصول إلى بياناتك وتصحيحها وحذفها والاعتراض على معالجتها. ولأن بياناتك محفوظة لديك، يمكنك ممارسة أغلب هذه الحقوق مباشرة من التطبيق، أو مراسلتنا على <a href="mailto:support@curadex.app">support@curadex.app</a>.</p>
<h2>10. تنبيه طبي</h2>
<p>Curadex أداة لتنظيم المعلومات الصحية، <b>وليس جهازًا طبيًا</b>، ولا يشخّص أو يعالج أو يشفي أو يمنع أي مرض.</p>
<h2>11. التعديلات</h2>
<p>قد نحدّث هذه السياسة، وسنعرض تاريخ آخر تحديث أعلى الصفحة، ونخطرك داخل التطبيق بأي تغيير جوهري.</p>
""",
            },
            "en": {
                "title": "Privacy Policy — Curadex",
                "updated": "Last updated: December 5, 2026",
                "body": """
<p>This policy explains how <b>Curadex</b> (“the app”) handles your data. Our core principle: <b>your data stays on your phone and in your own accounts</b>.</p>
<h2>1. Who we are</h2>
<p>The app is provided by <b>Verso Hub for Cosmetics Trading</b>, a sole proprietorship registered in Egypt, 8 El Salamouny St, Qalyub El Balad, Qalyubia, Egypt. Privacy contact: <a href="mailto:support@curadex.app">support@curadex.app</a>.</p>
<h2>2. Data you enter</h2>
<ul>
<li>Medical profiles for you and your family: name, photo, date of birth, gender, blood type, height and weight, chronic conditions, allergies, medications, notes.</li>
<li>Medical files: photos and PDFs of lab results, scans, prescriptions, reports and medicine boxes.</li>
<li>Readings: blood pressure, blood sugar and water intake.</li>
<li>Appointments, reminders, complaints and notes by specialty.</li>
<li>An emergency contact you pick from your contacts (name and number only).</li>
</ul>
<p><b>All of this is stored locally on your phone</b> in the app's private storage. We do not operate servers that store your data.</p>
<h2>3. When data leaves your phone</h2>
<p>Only in these cases, each started by you:</p>
<div class="table-wrap"><table class="support-table legal-table">
<thead><tr><th scope="col">Feature</th><th scope="col">What is sent</th><th scope="col">Where</th></tr></thead>
<tbody>
<tr><td data-label="Feature">Google sign-in</td><td data-label="What is sent">Name, email, account ID</td><td data-label="Where">Google Firebase Authentication, to identify you</td></tr>
<tr><td data-label="Feature">Backup</td><td data-label="What is sent">A copy of the app database and your files</td><td data-label="Where">A hidden app folder in <b>your own Google Drive</b>. We cannot access it</td></tr>
<tr><td data-label="Feature">AI reading</td><td data-label="What is sent">Only the report you choose to read</td><td data-label="Where">Google Gemini via Firebase AI Logic. The result comes back to your phone</td></tr>
<tr><td data-label="Feature">Doctor link</td><td data-label="What is sent">A PDF report you choose to share</td><td data-label="Where">A “Curadex shared reports” folder in your Google Drive, viewable by anyone with the link, which you can stop any time</td></tr>
<tr><td data-label="Feature">Send PDF</td><td data-label="What is sent">A PDF report</td><td data-label="Where">The app you choose (WhatsApp, email…)</td></tr>
<tr><td data-label="Feature">Gift code</td><td data-label="What is sent">The code and your Google email, only when you enter a gift code</td><td data-label="Where">The gift-code service shared by VersoHub (Google Firebase), to tie the code to your account so it cannot be used on another one</td></tr>
<tr><td data-label="Feature">Subscription</td><td data-label="What is sent">Purchase data</td><td data-label="Where">Google Play. We only receive the subscription status, never payment details</td></tr>
<tr><td data-label="Feature">App protection</td><td data-label="What is sent">Device and app integrity signals</td><td data-label="Where">Google Play Integrity and Firebase App Check, to prevent abuse</td></tr>
</tbody></table></div>
<h3>AI reading</h3>
<p>When you ask for an AI reading, only that report is sent to Google for processing under the <a href="https://ai.google.dev/gemini-api/terms" rel="noopener" target="_blank">Gemini API terms</a>. We keep no copy on any server. We currently use the free tier of the service, under which Google may use the content sent to improve its products, and it may be reviewed by people at Google. That is why nothing is sent without your consent each time; do not send a document you would not share this way. AI results are for guidance only and may contain errors; always review them with your doctor.</p>
<h2>4. What we never do</h2>
<ul>
<li>We do not sell, rent or share your data with advertisers or data brokers.</li>
<li>We show no ads and use no advertising trackers.</li>
<li>We do not use your health data for anything other than the features you ask for.</li>
</ul>
<h2>5. Permissions</h2>
<ul>
<li><b>Camera, photos and files:</b> to capture or pick reports.</li>
<li><b>Contacts:</b> only when you pick an emergency contact.</li>
<li><b>Notifications and exact alarms:</b> for timely medicine and appointment reminders.</li>
<li><b>Internet:</b> for backup, AI reading and subscriptions.</li>
</ul>
<h2>6. Retention and deletion</h2>
<ul>
<li>Your data stays on your phone until you delete it or uninstall the app.</li>
<li>Delete your account and backup in the app: <b>Settings → Account → Delete account and backup</b>.</li>
<li>You can also remove the backup from Google Drive: Settings → Manage apps → Curadex → Delete hidden app data.</li>
</ul>
<h2>7. Security</h2>
<p>Data travels over encrypted connections (HTTPS), and backups live in your password-protected Google account. On your phone, your files and results are kept in the app's private storage, which Android protects from other apps, but they are not encrypted with an app-specific key, and the app's PIN or fingerprint lock only stops it from opening; it does not encrypt the data. We recommend a screen lock and 2-step verification.</p>
<h2>8. Children</h2>
<p>The app is intended for adults managing their own and their family's records, including their children's. We do not knowingly collect data from children using the app themselves.</p>
<h2>9. Your rights</h2>
<p>Under Egypt's Personal Data Protection Law No. 151 of 2020 and applicable laws where you live, you may access, correct, delete and object to processing of your data. Most of this you can do directly in the app, or contact <a href="mailto:support@curadex.app">support@curadex.app</a>.</p>
<h2>10. Medical disclaimer</h2>
<p>Curadex is a tool to organise health information. <b>It is not a medical device</b> and does not diagnose, treat, cure, or prevent any medical condition.</p>
<h2>11. Changes</h2>
<p>We may update this policy. The date above shows the latest version, and we will notify you in the app of material changes.</p>
""",
            },
        },
        "darsi": {
            "ar": {
                "title": "درسي ومدرستي — سياسة الخصوصية",
                "updated": "آخر تحديث: ديسمبر 2026 · المطوّر: VersoHub",
                "body": """
<p>توضّح هذه السياسة كيف يتعامل تطبيق <b>درسي ومدرستي</b> من <b>VersoHub</b> مع بياناتك وبيانات أبنائك. التطبيق ينظّم جدول المدرسة والدروس الخصوصية داخل الأسرة الواحدة.</p>
<h2>البيانات التي نحفظها</h2>
<ul>
<li><b>الحساب:</b> البريد الإلكتروني، والاسم الذي يكتبه ولي الأمر. كلمة المرور تديرها خدمة Firebase Authentication من Google، ولا نستطيع الاطلاع عليها.</li>
<li><b>ملف الابن:</b> الاسم والصف والمدرسة والمواد وجدول الحصص، والشخصية المرسومة التي تختارها (ولد أو بنت)، وصورة شخصية إن أضفتها.</li>
<li><b>الدروس:</b> أسماء المدرسين وأرقام هواتفهم، والمواعيد والأماكن (وقد تتضمن عنوانًا إن كتبته) والأسعار، وطلبات التعديل ومن وافق عليها ومتى.</li>
<li><b>بيانات خاصة اختيارية:</b> هاتف الطالب وبريده. لا تظهر هذه البيانات إلا لأولياء الأمر في الأسرة.</li>
<li><b>الدعوات:</b> بريد الشخص المدعو، واسم من دعاه وبريده.</li>
<li><b>موافقة ولي الأمر:</b> اسم من وافق وبريده وتاريخ الموافقة.</li>
</ul>
<h2>كيف نستخدمها</h2>
<p>لتشغيل التطبيق ومزامنة الجدول بين أجهزة الأسرة فقط. لا إعلانات، ولا أدوات تحليل أو تتبّع، ولا نبيع بياناتك.</p>
<h2>من يراها</h2>
<ul>
<li><b>أولياء الأمر</b> (واحد أو اثنان) يرون بيانات أسرتهم كلها.</li>
<li><b>الطالب</b> يرى ملفه وجدوله ودروسه وأسعارها ومدرسي الأسرة، ولا يرى ملفات إخوته ولا البيانات الخاصة.</li>
<li>لا تستطيع أي أسرة أخرى الوصول إلى بياناتكم.</li>
</ul>
<h2>بيانات الأطفال وموافقة ولي الأمر</h2>
<p>قبل إضافة أول ابن، يعرض التطبيق على ولي الأمر ما نحفظه وسببه ومكانه ومدته، ولا تُضاف ملفات أبناء جديدة ولا تُرسل دعوة لطالب قبل أن يقرّ بأنه ولي الأمر أو الوصي ويوافق. نسجّل هذه الموافقة، ويستطيع ولي الأمر مراجعتها من «حسابي». ويمكن سحبها في أي وقت بحذف الحساب والأسرة من التطبيق، أو بمراسلتنا لتصحيح بيانات ابن أو حذفها.</p>
<p>قد يكون الطالب طفلًا دون 13 عامًا. يطلب منه التطبيق انتظار دعوة ولي أمره قبل إنشاء حسابه. لا يرتبط حساب الطالب بأي ملف إلا بدعوة من ولي أمره على بريد يحدّده هو. ويستطيع ولي الأمر في أي وقت إلغاء الربط، أو تعديل بيانات الملف، أو طلب حذف حساب ابنه. لا يوجد في التطبيق محادثات ولا محتوى عام ولا تواصل مع غرباء.</p>
<h2>أين تُحفظ</h2>
<p>على خدمة Google Firebase (Authentication وCloud Firestore)، وقاعدة البيانات في أوروبا. تنتقل البيانات مشفّرة، وقد تعالج Google بيانات تقنية مثل عنوان IP لتشغيل الخدمة وحمايتها. يحتفظ الهاتف بنسخة من جدولك لعرضها، وتُمسح عند تسجيل الخروج.</p>
<h2>أذونات الهاتف</h2>
<p>البصمة اختيارية لفتح التطبيق، ويتحقق منها الهاتف نفسه ولا تصل إلينا. والصور تختارها بنفسك، ولا يطلب التطبيق الوصول إلى موقعك أو جهات اتصالك.</p>
<h2>مدة الحفظ والحذف</h2>
<p>نحفظ البيانات ما دام حسابك موجودًا. ما تزيله من الشاشات يختفي من التطبيق، وقد يبقى محفوظًا حتى حذف الأسرة أو حتى تطلب منا حذفه. لحذف حسابك أو أسرتك كلها: من داخل التطبيق «حسابي» ← «احذف حسابي»، أو من <a href="/delete/darsi/">صفحة طلب الحذف</a>.</p>
<h2>التغييرات والتواصل</h2>
<p>إذا تغيّرت هذه السياسة سنحدّث هذه الصفحة وتاريخها. لأي سؤال: <a href="mailto:support@versohub.net">support@versohub.net</a></p>
""",
            },
            "en": {
                "title": "Darsi & Madrasti — Privacy Policy",
                "updated": "Last updated: December 2026 · Developer: VersoHub",
                "body": """
<p>This policy explains how <b>Darsi &amp; Madrasti</b> (درسي ومدرستي) by <b>VersoHub</b> handles your data and your children’s data. The app organises the school timetable and private lessons within one family.</p>
<h2>What we store</h2>
<ul>
<li><b>Account:</b> email address, and the name a parent enters. Passwords are handled by Google’s Firebase Authentication; we cannot see them.</li>
<li><b>Child profile:</b> name, grade, school, subjects and timetable, the illustrated character you choose (boy or girl), and a profile photo if you add one.</li>
<li><b>Lessons:</b> tutors’ names and phone numbers, times, places (which may include an address if you type one) and prices, and change requests with who decided on them and when.</li>
<li><b>Optional private details:</b> the student’s phone and email. Only the parents in the family can see these.</li>
<li><b>Invitations:</b> the invited person’s email, and the name and email of the parent who invited them.</li>
<li><b>Parental consent:</b> the name and email of the parent who consented, and the date.</li>
</ul>
<h2>How we use it</h2>
<p>Only to run the app and sync the timetable between the family’s devices. No ads, no analytics or tracking, and we do not sell your data.</p>
<h2>Who can see it</h2>
<ul>
<li><b>Parents</b> (one or two) see all of their family’s data.</li>
<li><b>A student</b> sees their own profile, timetable, lessons and prices, and the family’s tutors. They do not see siblings’ profiles or the private details.</li>
<li>No other family can access your data.</li>
</ul>
<h2>Children’s data and parental consent</h2>
<p>Before the first child is added, the app shows the parent what we store, why, where and for how long. No new child profile can be added and no student can be invited until the parent confirms they are the parent or legal guardian and agrees. We record this consent, and the parent can review it under My account (حسابي). Consent can be withdrawn at any time by deleting the account and family in the app, or by emailing us to correct or delete a child’s data.</p>
<p>A student may be a child under 13. The app asks them to wait for a parent’s invitation before creating an account. A student account is linked to a profile only through an invitation that a parent sends to an email address the parent chooses. A parent can unlink the account, edit the profile, or ask us to delete their child’s account at any time. The app has no chat, no public content and no contact with strangers.</p>
<h2>Where it is stored</h2>
<p>On Google Firebase (Authentication and Cloud Firestore), with the database in Europe. Data is encrypted in transit, and Google may process technical data such as IP addresses to run and protect the service. The phone keeps a copy of your timetable for display, and it is erased when you sign out.</p>
<h2>Phone permissions</h2>
<p>Fingerprint unlock is optional; the phone itself checks it and it never reaches us. You choose any photos yourself, and the app does not ask for your location or contacts.</p>
<h2>Retention and deletion</h2>
<p>We keep data for as long as your account exists. Items you remove disappear from the app and may stay stored until the family is deleted or you ask us to delete them. To delete your account or your whole family: in the app, My account (حسابي) → Delete my account (احذف حسابي), or use the <a href="/en/delete/darsi/">deletion request page</a>.</p>
<h2>Changes and contact</h2>
<p>If this policy changes we will update this page and its date. Questions: <a href="mailto:support@versohub.net">support@versohub.net</a></p>
""",
            },
        },
    },
    # Account deletion request pages (Google Play needs a web link that works without the app).
    "delete": {
        "darsi": {
            "ar": {
                "title": "درسي ومدرستي — حذف الحساب والبيانات",
                "updated": "آخر تحديث: ديسمبر 2026 · المطوّر: VersoHub",
                "body": """
<p>تستطيع حذف حسابك في تطبيق <b>درسي ومدرستي</b> من VersoHub بطريقتين.</p>
<h2>1. من داخل التطبيق (فوري)</h2>
<ol><li>افتح «حسابي».</li><li>اضغط «احذف حسابي»، أو «احذف حسابي والأسرة» إن كنت المسؤول الأساسي.</li><li>اكتب كلمة المرور وكلمة «حذف» للتأكيد.</li></ol>
<h2>2. من دون التطبيق</h2>
<p>أرسل إلينا من <b>البريد نفسه الذي سجّلت به</b>، وسنحذف الحساب خلال 30 يومًا. قد نطلب منك تأكيد أن الطلب منك. ويستطيع ولي الأمر أن يطلب حذف حساب ابنه المرتبط بأسرته.</p>
<p><a class="btn btn-primary" href="mailto:support@versohub.net?subject=%D8%B7%D9%84%D8%A8%20%D8%AD%D8%B0%D9%81%20%D8%AD%D8%B3%D8%A7%D8%A8%20%D8%AF%D8%B1%D8%B3%D9%8A%20%D9%88%D9%85%D8%AF%D8%B1%D8%B3%D8%AA%D9%8A&amp;body=%D8%A3%D8%B1%D8%AC%D9%88%20%D8%AD%D8%B0%D9%81%20%D8%AD%D8%B3%D8%A7%D8%A8%D9%8A%20%D9%88%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA%D9%8A%20%D9%85%D9%86%20%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D8%AF%D8%B1%D8%B3%D9%8A%20%D9%88%D9%85%D8%AF%D8%B1%D8%B3%D8%AA%D9%8A.%20%D8%A7%D9%84%D8%A8%D8%B1%D9%8A%D8%AF%20%D8%A7%D9%84%D9%85%D8%B3%D8%AC%D9%91%D9%84%3A%20">اطلب حذف حسابك بالبريد</a></p>
<h2>ما الذي يُحذف</h2>
<ul>
<li><b>المسؤول الأساسي:</b> حسابه والأسرة كلها: ملفات الأبناء والجداول والدروس والمدرسون والأسعار والطلبات والصور.</li>
<li><b>ولي الأمر الثاني:</b> حسابه وعضويته. وتبقى بيانات الأسرة لدى المسؤول الأساسي.</li>
<li><b>الطالب:</b> حسابه وربطه بملفه. ويبقى ملفه وجدوله لدى ولي أمره، ويستطيع ولي الأمر طلب حذفهما.</li>
</ul>
<p>لحذف جزء من البيانات دون حذف الحساب، مثل ملف ابن أو صورة، راسلنا على العنوان نفسه. الحذف نهائي ولا يمكن التراجع عنه، ولا نحتفظ بنسخة احتياطية من البيانات المحذوفة.</p>
<p>التواصل: <a href="mailto:support@versohub.net">support@versohub.net</a></p>
""",
            },
            "en": {
                "title": "Darsi & Madrasti — Delete your account and data",
                "updated": "Last updated: December 2026 · Developer: VersoHub",
                "body": """
<p>You can delete your <b>Darsi &amp; Madrasti</b> (درسي ومدرستي) account, by VersoHub, in two ways.</p>
<h2>1. In the app (immediate)</h2>
<ol><li>Open My account (حسابي).</li><li>Tap Delete my account (احذف حسابي), or Delete my account and family (احذف حسابي والأسرة) if you are the primary parent.</li><li>Enter your password and the word «حذف» to confirm.</li></ol>
<h2>2. Without the app</h2>
<p>Email us from <b>the address you signed up with</b> and we will delete the account within 30 days. We may ask you to confirm the request is yours. A parent can ask us to delete the account of a child linked to their family.</p>
<p><a class="btn btn-primary" href="mailto:support@versohub.net?subject=Delete%20my%20Darsi%20%26%20Madrasti%20account&amp;body=Please%20delete%20my%20Darsi%20%26%20Madrasti%20account%20and%20data.%20Registered%20email%3A%20">Request deletion by email</a></p>
<h2>What is deleted</h2>
<ul>
<li><b>Primary parent:</b> the account and the whole family: children’s profiles, timetables, lessons, tutors, prices, requests and photos.</li>
<li><b>Second parent:</b> the account and membership. The family’s data stays with the primary parent.</li>
<li><b>Student:</b> the account and its link to the profile. The profile and timetable stay with the parent, who can ask us to delete them.</li>
</ul>
<p>To delete part of your data without deleting the account, such as a child’s profile or a photo, email the same address. Deletion is permanent, and we keep no backup copy of deleted data.</p>
<p>Contact: <a href="mailto:support@versohub.net">support@versohub.net</a></p>
""",
            },
        },
    },
    "terms": {
        "curadex": {
            "original": "https://curadex.app/terms.html",
            "ar": {
                "title": "شروط الاستخدام — Curadex",
                "updated": "آخر تحديث: 5 ديسمبر 2026",
                "body": """
<p>باستخدامك تطبيق <b>Curadex</b> فإنك توافق على هذه الشروط. يُقدَّم التطبيق من فيرسو هب لتجارة مستحضرات التجميل، جمهورية مصر العربية.</p>
<h2>1. طبيعة الخدمة</h2>
<p>Curadex أداة لحفظ المعلومات الصحية وتنظيمها ومشاركتها. <b>التطبيق ليس جهازًا طبيًا ولا بديلًا عن الطبيب</b>، ولا يقدّم تشخيصًا أو علاجًا. لا تتخذ أو تؤجل أي قرار طبي بناءً على التطبيق وحده. في الحالات الطارئة اتصل بالإسعاف فورًا.</p>
<h2>2. القراءة بالذكاء الاصطناعي</h2>
<p>القيم والملخصات التي يستخرجها الذكاء الاصطناعي استرشادية وقد تحتوي على أخطاء في القراءة أو التفسير. راجعها دائمًا مقابل التقرير الأصلي ومع طبيبك. لا نتحمل مسؤولية أي قرار يُبنى على هذه النتائج.</p>
<h2>3. حسابك وبياناتك</h2>
<ul>
<li>أنت مسؤول عن صحة البيانات التي تدخلها، وعن الحصول على موافقة أفراد عائلتك البالغين قبل حفظ بياناتهم.</li>
<li>بياناتك محفوظة على هاتفك وفي حساب Google الخاص بك. احرص على تفعيل النسخ الاحتياطي، فنحن لا نحتفظ بنسخة منها ولا نستطيع استرجاعها إذا فُقدت.</li>
<li>عند مشاركة رابط أو ملف مع طبيب أو غيره، فأنت مسؤول عن اختيار من تشاركه.</li>
</ul>
<h2>4. الخطة المجانية والاشتراك Premium</h2>
<div class="table-wrap"><table class="support-table legal-table">
<thead><tr><th scope="col">الميزة</th><th scope="col">مجاني</th><th scope="col">Premium</th></tr></thead>
<tbody>
<tr><td data-label="الميزة">أفراد العائلة</td><td data-label="مجاني">2</td><td data-label="Premium">غير محدود</td></tr>
<tr><td data-label="الميزة">القراءة بالذكاء الاصطناعي</td><td data-label="مجاني">3 شهريًا</td><td data-label="Premium">30 شهريًا</td></tr>
<tr><td data-label="الميزة">الملفات الطبية حسب التخصص</td><td data-label="مجاني">2</td><td data-label="Premium">غير محدود</td></tr>
<tr><td data-label="الميزة">إرسال PDF ورابط للطبيب</td><td data-label="مجاني">—</td><td data-label="Premium">✓</td></tr>
</tbody></table></div>
<ul>
<li>يُدفع الاشتراك عبر Google Play شهريًا أو سنويًا، ويتجدد تلقائيًا حتى تلغيه من Google Play.</li>
<li>قد تتوفر تجربة مجانية لمدة 7 أيام للمشتركين الجدد. إذا ألغيت قبل نهايتها فلن يُخصم منك أي مبلغ.</li>
<li>تخضع المبالغ المستردة لسياسات Google Play.</li>
<li>قد نعدّل الأسعار أو المزايا، وسيُخطَر المشتركون الحاليون عبر Google Play قبل أي زيادة في السعر.</li>
</ul>
<h2>5. الاستخدام المقبول</h2>
<p>يُمنع استخدام التطبيق لحفظ بيانات أشخاص دون إذنهم، أو محاولة اختراقه أو تعطيله أو التحايل على حدود الاستخدام.</p>
<h2>6. حدود المسؤولية</h2>
<p>يُقدَّم التطبيق «كما هو». إلى أقصى حد يسمح به القانون، لا نتحمل مسؤولية أي ضرر غير مباشر أو فقد للبيانات أو قرارات طبية تُتخذ بناءً على التطبيق. ولا تتجاوز مسؤوليتنا في جميع الأحوال قيمة ما دفعته لنا خلال الاثني عشر شهرًا السابقة.</p>
<h2>7. القانون الواجب التطبيق</h2>
<p>تخضع هذه الشروط لقوانين جمهورية مصر العربية.</p>
<h2>8. التواصل</h2>
<p><a href="mailto:support@curadex.app">support@curadex.app</a></p>
""",
            },
            "en": {
                "title": "Terms of Use — Curadex",
                "updated": "Last updated: December 5, 2026",
                "body": """
<p>By using <b>Curadex</b> you agree to these terms. The app is provided by Verso Hub for Cosmetics Trading, Egypt.</p>
<h2>1. The service</h2>
<p>Curadex is a tool to store, organise and share health information. <b>It is not a medical device or a substitute for a doctor</b>, and it does not diagnose or treat. Do not make or delay medical decisions based on the app alone. In an emergency, call emergency services immediately.</p>
<h2>2. AI reading</h2>
<p>Values and summaries extracted by AI are for guidance only and may contain reading or interpretation errors. Always check them against the original report and with your doctor. We are not responsible for decisions based on these results.</p>
<h2>3. Your account and data</h2>
<ul>
<li>You are responsible for the accuracy of what you enter, and for getting consent from adult family members before storing their data.</li>
<li>Your data lives on your phone and in your Google account. Keep backup on: we hold no copy and cannot recover lost data.</li>
<li>When you share a link or file, you are responsible for whom you share it with.</li>
</ul>
<h2>4. Free plan and Premium</h2>
<div class="table-wrap"><table class="support-table legal-table">
<thead><tr><th scope="col">Feature</th><th scope="col">Free</th><th scope="col">Premium</th></tr></thead>
<tbody>
<tr><td data-label="Feature">Family members</td><td data-label="Free">2</td><td data-label="Premium">Unlimited</td></tr>
<tr><td data-label="Feature">AI readings</td><td data-label="Free">3 / month</td><td data-label="Premium">30 / month</td></tr>
<tr><td data-label="Feature">Specialty folders</td><td data-label="Free">2</td><td data-label="Premium">Unlimited</td></tr>
<tr><td data-label="Feature">PDF and doctor link</td><td data-label="Free">—</td><td data-label="Premium">✓</td></tr>
</tbody></table></div>
<ul>
<li>Premium is billed through Google Play monthly or yearly and renews automatically until you cancel in Google Play.</li>
<li>New subscribers may get a 7-day free trial. Cancel before it ends and you won't be charged.</li>
<li>Refunds follow Google Play policies.</li>
<li>We may change prices or features; existing subscribers are notified through Google Play before any price increase.</li>
</ul>
<h2>5. Acceptable use</h2>
<p>Do not store other people's data without permission, or attempt to hack, disrupt or bypass the app's limits.</p>
<h2>6. Limitation of liability</h2>
<p>The app is provided “as is”. To the extent permitted by law, we are not liable for indirect damages, data loss, or medical decisions made using the app. Our total liability will not exceed what you paid us in the previous 12 months.</p>
<h2>7. Governing law</h2>
<p>These terms are governed by the laws of the Arab Republic of Egypt.</p>
<h2>8. Contact</h2>
<p><a href="mailto:support@curadex.app">support@curadex.app</a></p>
""",
            },
        },
    },
}

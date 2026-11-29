"""All words on keydayapp.com, English and Arabic side by side.

Rules (from the Keyday project):
- Only claims the app proves: the timing run (defect with photo < 30 s, report shared in 3 taps), the
  approved Play lines ("Pay once. Everything in the app is included." / "No account needed. Your data
  stays on your phone.") and the test-backed reliability lines.
- Never promise "no subscription ever", "no in-app purchases" or "never uses the internet": a paid cloud
  add-on may come later.
- English first (US, UK, Australia); Arabic is a full, natural translation, not a word-for-word one.
Every entry is {'en': ..., 'ar': ...}; build.py refuses to run if one side is missing.
"""

PRICE_USD = '9.99'
SUPPORT_EMAIL = 'support@keydayapp.com'
PLAY_ID = 'com.tadbirlabs.keyday'
# Flip to True on the day the app is live in Google Play production. Until then the site says
# "Coming soon to Google Play" and shows no badge (the listing is not public yet).
LAUNCHED = False
# The launch offer (Sayed 2026-11-28): no public testing. People email us, we tell them at launch, and the
# first 20, in any country, get a promo code (a new promotion, made once the app is live).
# It disappears by itself when LAUNCHED is True.
LAUNCH_OFFER_OPEN = True
# Set to False as soon as 20 people have written: the page then offers the launch email only.
PROMO_CODES_LEFT = True


def L(en, ar):
    return {'en': en, 'ar': ar}


META = {
    'home_title': L('Keyday: snag list and punch list app with PDF reports',
                    'Keyday | تطبيق فحص العقارات وتقارير الاستلام بصيغة PDF'),
    'home_desc': L('Snag list, punch list and handover inspection app. Log defects with photos, mark them up, '
                   'send a branded PDF in English or Arabic. Works offline. US$9.99.',
                   'افحص الوحدة غرفة غرفة، وحدّد العيوب على الصور، وأرسل تقرير PDF يحمل شعارك بالعربية أو '
                   'الإنجليزية. يعمل دون اتصال وبلا حساب. شراء لمرة واحدة بسعر 9.99 دولار.'),
    'privacy_title': L('Privacy policy | Keyday', 'سياسة الخصوصية | Keyday'),
    'privacy_desc': L('How Keyday handles your information: fully offline, no account, no ads, no tracking.',
                      'كيف يتعامل Keyday مع معلوماتك: يعمل دون اتصال، بلا حساب ولا إعلانات ولا تتبع.'),
    'og_alt': L('Keyday: walk the unit, send the report before you leave',
                'Keyday: افحص الوحدة، وأرسل التقرير قبل أن تغادر'),
    'og_line': L('US$9.99 · one-time purchase · for Android', '9.99 دولار · شراء لمرة واحدة · لأندرويد'),
}

UI = {
    'skip': L('Skip to content', 'انتقل إلى المحتوى'),
    'nav_aria': L('Main', 'القائمة الرئيسية'),
    'foot_aria': L('Footer', 'روابط أسفل الصفحة'),
    'nav_features': L('Features', 'الميزات'),
    'nav_reports': L('Reports', 'التقارير'),
    'nav_pricing': L('Pricing', 'السعر'),
    'nav_faq': L('FAQ', 'الأسئلة'),
    'lang_other': L('العربية', 'English'),
    'lang_other_aria': L('اقرأ هذه الصفحة بالعربية', 'Read this page in English'),
    'header_cta_launched': L('Get the app', 'حمّل التطبيق'),
    'header_cta_soon': L('Pricing', 'السعر'),
    'soon': L('Coming soon to Google Play', 'قريباً على Google Play'),
    'play_alt': L('Get it on Google Play', 'احصل عليه من Google Play'),
    'see_how': L('See how it works', 'تعرّف على طريقة العمل'),
    'footer_made': L('Keyday is made by Tadbir Labs.', 'Keyday من تطوير Tadbir Labs.'),
    'footer_privacy': L('Privacy policy', 'سياسة الخصوصية'),
    'footer_support': L('Support', 'الدعم'),
    'footer_tm': L('Google Play and the Google Play logo are trademarks of Google LLC.',
                   'Google Play وشعار Google Play علامتان تجاريتان لشركة Google LLC.'),
    'back_home': L('Back to the home page', 'العودة إلى الصفحة الرئيسية'),
}

HERO = {
    'eyebrow': L('Snag list and punch list app for Android', 'تطبيق أندرويد لفحص العقارات وقوائم الملاحظات'),
    'h1': L('Walk the unit. Send the report before you leave.', 'افحص الوحدة، وأرسل التقرير قبل أن تغادر.'),
    'lead': L('Keyday turns your walkthrough into a clean, branded PDF report. Log a defect with a photo in '
              'under 30 seconds, mark it up, and share the report in three taps.',
              'يحوّل Keyday جولة الفحص إلى تقرير PDF أنيق يحمل شعار شركتك. سجّل ملاحظة مع صورتها في أقل '
              'من 30 ثانية، وحدّد العيب على الصورة، ثم شارك التقرير بثلاث نقرات.'),
    'price': L('US$9.99', '9.99 دولار أمريكي'),
    'price_rest': L(', one-time purchase. Everything in the app is included.',
                    ' تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
    'trust': [L('Works fully offline', 'يعمل دون اتصال بالكامل'),
              L('No account', 'بلا حساب'),
              L('No ads or tracking', 'بلا إعلانات ولا تتبع'),
              L('Backup and restore', 'نسخ احتياطي واستعادة')],
    'shot_alt': L('Keyday on an Android phone: a handover inspection with issues grouped by room, each with a photo '
                  'and its status',
                  'تطبيق Keyday على هاتف أندرويد: فحص استلام بملاحظات مرتبة حسب الغرفة، لكل منها صورة وحالة'),
    'page_alt': L('A page of a Keyday PDF report: Before and After photos of a defect side by side, with its '
                  'priority and status',
                  'صفحة من تقرير Keyday بصيغة PDF: صورتا «قبل» و«بعد» لعيب جنباً إلى جنب، مع الأولوية والحالة'),
}

HOW = {
    'kicker': L('How it works', 'طريقة العمل'),
    'h2': L('From first photo to finished report', 'من أول صورة إلى تقرير جاهز'),
    'steps': [
        {'t': L('Capture', 'سجّل'),
         'p': L('Take a photo and the issue is created in the right room. Pick a ready phrase, set the priority and '
                'who fixes it, and Save & next opens the camera again.',
                'التقط صورة فتُنشأ الملاحظة في الغرفة الصحيحة. اختر عبارة جاهزة، وحدّد الأولوية والجهة '
                'المسؤولة، ثم يفتح زر «حفظ والتالي» الكاميرا من جديد.'),
         'alt': L('The issue editor: a photo of a wall crack with its title, room, trade, priority and status',
                  'شاشة الملاحظة: صورة شرخ في الجدار مع العنوان والغرفة والتخصص والأولوية والحالة')},
        {'t': L('Mark up', 'حدّد'),
         'p': L('Point at the problem with arrows, circles, boxes, freehand and text. Your original photo is never '
                'changed.',
                'أشِر إلى العيب بسهم أو دائرة أو مستطيل أو بالقلم أو بنص، ولا تتغير صورتك الأصلية أبداً.'),
         'alt': L('The mark-up editor: a red arrow and circle drawn on a photo of a defect',
                  'محرر العلامات: سهم ودائرة باللون الأحمر على صورة عيب')},
        {'t': L('Send', 'أرسل'),
         'p': L('Generate a PDF with your logo, grouped by room, trade or contractor, and share it by email or any '
                'app.',
                'أنشئ تقرير PDF يحمل شعارك، مرتباً حسب الغرفة أو التخصص أو المقاول، وشاركه بالبريد أو بأي '
                'تطبيق.'),
         'alt': L('The report preview on the phone, ready to share', 'معاينة التقرير على الهاتف، جاهزاً للمشاركة')},
    ],
    'proof': L('Tested on a real phone: a defect with a photo in under 30 seconds, and a report shared in 3 taps.',
               'اختبرناه على هاتف حقيقي: ملاحظة مع صورتها في أقل من 30 ثانية، وتقرير يُشارَك بثلاث نقرات.'),
}

FEATURES = {
    'kicker': L('Features', 'الميزات'),
    'h2': L('Everything a walkthrough needs', 'كل ما تحتاجه جولة الفحص'),
    'items': [
        {'icon': 'camera', 't': L('Fast capture', 'تسجيل سريع'),
         'p': L('Start from a template for an apartment, villa, office or shop. Pick from about 100 defect phrases by '
                'trade, or add your own. Import gallery photos in bulk, one issue each.',
                'ابدأ من قالب لشقة أو فيلا أو مكتب أو محل. اختر من نحو 100 عبارة للعيوب مرتبة حسب التخصص، أو '
                'أضف عباراتك. واستورد صور المعرض دفعة واحدة، لكل صورة ملاحظة.')},
        {'icon': 'markup', 't': L('Mark-up that stays put', 'علامات ثابتة على الصور'),
         'p': L('Arrows, circles, boxes, freehand and text in 4 colours. Shapes stay exactly where you drew them, '
                'and you can edit them any time.',
                'أسهم ودوائر ومستطيلات ورسم حر ونص بأربعة ألوان. تبقى العلامات في مكانها تماماً، ويمكنك '
                'تعديلها في أي وقت.')},
        {'icon': 'report', 't': L('Reports you control', 'تقارير بخياراتك'),
         'p': L('Group by room, trade or responsible party. Choose 1, 2, 4 or 6 photos per page, Before and After '
                'side by side, Letter or A4, and up to two sign-off lines. Call the items snags, punch items, defects '
               'or issues.',
                'رتّب حسب الغرفة أو التخصص أو الجهة المسؤولة. اختر صورة أو 2 أو 4 أو 6 في الصفحة، وصورتَي «قبل» '
                'و«بعد» جنباً إلى جنب، ومقاس Letter أو A4، وما يصل إلى سطرين للتوقيع. وسمِّ البنود ملاحظات أو '
                'عيوباً أو عيوب تشطيب.')},
        {'icon': 'recheck', 't': L('Re-inspections', 'إعادة الفحص'),
         'p': L('Show only the open items, mark each fix resolved with an After photo, and send the re-inspection '
                'report.',
                'اعرض الملاحظات المفتوحة فقط، وعلِّم كل ملاحظة أُصلحت بأنها «مُعالَجة» مع صورة «بعد»، ثم أرسل '
                'تقرير إعادة الفحص.')},
        {'icon': 'language', 't': L('English and Arabic', 'بالعربية والإنجليزية'),
         'p': L('A full Arabic interface with right-to-left layout. The report language is separate: work in Arabic '
                'and deliver in English, or the reverse.',
                'واجهة عربية كاملة من اليمين إلى اليسار، ولغة التقرير مستقلة: اعمل بالعربية وسلّم '
                'بالإنجليزية، أو العكس.')},
        {'icon': 'save', 't': L('Your work is saved', 'عملك محفوظ'),
         'p': L('Everything saves as you type, even if the phone kills the app, and reopens where you left off. '
                'Deleted items wait 30 days in Trash.',
                'يُحفظ كل شيء أثناء الكتابة حتى لو أغلق الهاتف التطبيق فجأة، ويعود إلى حيث توقفت. وتبقى '
                'العناصر المحذوفة 30 يوماً في سلة المهملات.')},
        {'icon': 'lock', 't': L('Private by design', 'الخصوصية أولاً'),
         'p': L('No account, no ads, no tracking. Your projects stay on your phone, and location data is removed '
                'from photos in your reports.',
                'بلا حساب ولا إعلانات ولا تتبع. تبقى مشاريعك على هاتفك، وتُزال بيانات الموقع من الصور في '
                'تقاريرك.')},
        {'icon': 'archive', 't': L('Backup in one file', 'نسخة احتياطية في ملف واحد'),
         'p': L('Back up one project, or all of them, to a single file. Keep it anywhere and restore it on a new '
                'phone.',
                'احفظ نسخة من مشروع واحد أو من كل مشاريعك في ملف واحد، واحتفظ به أينما تشاء واستعده على هاتف '
                'جديد.')},
        {'icon': 'sheet', 't': L('Spreadsheet export', 'تصدير إلى جداول البيانات'),
         'p': L('Export a CSV file with the photos in a ZIP, ready for Excel, Numbers or Google Sheets.',
                'صدّر ملف CSV مع الصور في ملف ZIP، جاهزاً لبرامج Excel وNumbers وGoogle Sheets.')},
    ],
}

REPORTS = {
    'kicker': L('Reports', 'التقارير'),
    'h2': L('Reports that are ready to send', 'تقارير جاهزة للإرسال'),
    'lead': L('Your logo and details on the cover, a summary by room and status, an index of every issue, then each '
              'defect with its photos, mark-up, priority and who is responsible.',
              'شعارك وبياناتك على الغلاف، وملخص حسب الغرفة والحالة، وفهرس لكل الملاحظات، ثم كل عيب مع صوره '
              'والعلامات عليه وأولويته والجهة المسؤولة عنه.'),
    'points': [
        L('Turn each part on or off: cover, summary, index, issues, sign-offs and disclaimer',
          'أظهر كل جزء أو أخفِه: الغلاف والملخص والفهرس والملاحظات والتوقيعات وإخلاء المسؤولية'),
        L('The date and time a photo was taken, printed with it', 'تاريخ التقاط الصورة ووقته مطبوعان معها'),
        L('A separate report for each contractor', 'تقرير مستقل لكل مقاول'),
        L('Too big for email? Make a smaller copy', 'التقرير كبير على البريد؟ أنشئ نسخة أصغر منه'),
    ],
    'download': L('Download the sample report', 'حمّل نموذج التقرير'),
    'note': L('Made in Keyday from the app\'s sample project.', 'أُنشئ في Keyday من المشروع النموذجي في التطبيق.'),
    'cover_alt': L('The cover of a Keyday report with the company logo, project and client',
                   'غلاف تقرير Keyday مع شعار الشركة والمشروع والعميل'),
    'summary_alt': L('The report summary: issue counts by room and status',
                     'ملخص التقرير: عدد الملاحظات حسب الغرفة والحالة'),
}

RELIABLE = {
    'kicker': L('Reliability', 'الموثوقية'),
    'h2': L('Built so your work survives', 'مصمَّم ليحفظ عملك'),
    'items': [
        L('Your work is saved, even if the phone kills the app.', 'يُحفظ عملك حتى لو أغلق الهاتف التطبيق فجأة.'),
        L('Your mark-up stays where you drew it.', 'تبقى العلامات على الصورة حيث رسمتها.'),
        L('The same project gives the same report.', 'المشروع نفسه يعطي التقرير نفسه في كل مرة.'),
    ],
}

WHO = {
    'h2': L('Made for the people who walk the site', 'صُمّم لمن يعمل في الموقع'),
    'p': L('Property inspectors, snagging surveyors, engineers, property managers, builders and contractors: anyone '
           'who hands over, inspects or fixes a home or an office.',
           'مفتشو العقارات، ومهندسو الاستلام والفحص، ومديرو العقارات، وشركات البناء والمقاولون: كل من يسلّم منزلاً أو '
           'مكتباً أو يفحصه أو يصلحه.'),
}

PRICING = {
    'kicker': L('Pricing', 'السعر'),
    'h2': L('One price. Everything included.', 'سعر واحد. كل شيء مشمول.'),
    'name': L('Keyday for Android', 'Keyday لأندرويد'),
    'price': L('US$9.99', '9.99 دولار أمريكي'),
    'unit': L('one-time purchase', 'شراء لمرة واحدة'),
    'local': L('Google Play shows the price in your local currency.', 'يعرض Google Play السعر بعملتك المحلية.'),
    'list': [L('Every feature in the app', 'كل ميزات التطبيق'),
             L('No account and no ads', 'بلا حساب وبلا إعلانات'),
             L('Works fully offline', 'يعمل دون اتصال بالكامل'),
             L('Your logo on every report', 'شعار شركتك في كل تقرير')],
    'line': L('Pay once. Everything in the app is included.', 'ادفع مرة واحدة. كل ما في التطبيق مشمول.'),
}

FAQ = {
    'kicker': L('FAQ', 'الأسئلة الشائعة'),
    'h2': L('Questions, answered', 'أسئلة وإجابات'),
    'items': [
        (L('How much does Keyday cost?', 'كم سعر Keyday؟'),
         L('US$9.99, paid once on Google Play, which shows the price in your currency. That one purchase includes '
           'every feature in the app.',
           '9.99 دولار أمريكي تدفعها مرة واحدة على Google Play، ويعرض لك السعر بعملتك. وهذا الشراء الواحد يشمل كل '
           'ميزات التطبيق.')),
        (L('Does it work without internet?', 'هل يعمل دون إنترنت؟'),
         L('Yes. Keyday needs no connection at all: capture, mark-up and reports all work offline. To email a report, '
           'your email app needs its usual connection.',
           'نعم. لا يحتاج Keyday إلى أي اتصال: التسجيل والعلامات على الصور وإنشاء التقارير كلها تعمل دون إنترنت. '
           'ولإرسال التقرير بالبريد، يحتاج تطبيق البريد إلى اتصاله المعتاد.')),
        (L('Do I need an account?', 'هل أحتاج إلى حساب؟'),
         L('No. There is no sign-up and no login. You never give us your name or email to use Keyday.',
           'لا. لا يوجد تسجيل ولا تسجيل دخول، ولا تعطينا اسمك أو بريدك لكي تستخدم Keyday.')),
        (L('Where are my projects stored?', 'أين تُحفظ مشاريعي؟'),
         L('Only on your phone. Keyday has no cloud, so keep a backup: Settings > Backup saves one project, or all '
           'of them, to a file you can keep in Google Drive, email to yourself or copy to a computer.',
           'على هاتفك فقط. لا يستخدم Keyday أي خدمة سحابية، لذا احتفظ بنسخة احتياطية: من الإعدادات > النسخ '
           'الاحتياطي تحفظ مشروعاً أو كل المشاريع في ملف يمكنك حفظه في Google Drive أو إرساله إلى بريدك أو '
           'نسخه إلى حاسوب.')),
        (L('How do I move to a new phone?', 'كيف أنتقل إلى هاتف جديد؟'),
         L('Back up all projects to one file on the old phone, then install Keyday on the new phone and import the '
           'file from Settings > Backup. With the same Google account, you do not pay again.',
           'احفظ كل المشاريع في ملف نسخة احتياطية على الهاتف القديم، ثم ثبّت Keyday على الهاتف الجديد واستورد '
           'الملف من الإعدادات > النسخ الاحتياطي. وما دمت تستخدم حساب Google نفسه، لا تدفع مرة أخرى.')),
        (L('Can I add my company logo?', 'هل يمكنني إضافة شعار شركتي؟'),
         L('Yes. Add your company name, logo and contact details once, and they appear on every report.',
           'نعم. أضف اسم شركتك وشعارها وبيانات التواصل مرة واحدة، فتظهر في كل تقرير.')),
        (L('Which paper sizes can I use?', 'ما مقاسات الورق المتاحة؟'),
         L('Letter and A4. Keyday picks the one your region uses, and you can change it in Settings.',
           'Letter وA4. يختار Keyday المقاس المعتمد في منطقتك، ويمكنك تغييره من الإعدادات.')),
        (L('Can I open my data in Excel?', 'هل يمكنني فتح بياناتي في Excel؟'),
         L('Yes. Export a CSV file with a ZIP of the photos, and open it in Excel, Numbers or Google Sheets.',
           'نعم. صدّر ملف CSV مع ملف ZIP للصور، وافتحه في Excel أو Numbers أو Google Sheets.')),
        (L('Is there an iPhone version?', 'هل يوجد إصدار للآيفون؟'),
         L('Not yet. Keyday runs on Android 8.0 and later.', 'ليس بعد. يعمل Keyday على أندرويد 8.0 وما بعده.')),
        (L('Which languages does Keyday support?', 'ما اللغات المتاحة؟'),
         L('The app is in English and Arabic, with a full right-to-left layout. You choose each report\'s language '
           'separately.',
           'التطبيق بالعربية والإنجليزية بواجهة كاملة من اليمين إلى اليسار، وتختار لغة كل تقرير على حدة.')),
        (L('Who handles refunds?', 'من يتولى استرداد المبلغ؟'),
         L('Google Play handles every payment and refund for Keyday, under '
           '<a href="{refund_url}">Google Play\'s refund policy</a>.',
           'يتولى Google Play كل المدفوعات وطلبات الاسترداد الخاصة بتطبيق Keyday، وفق '
           '<a href="{refund_url}">سياسة الاسترداد في Google Play</a>.')),
        (L('How do I contact support?', 'كيف أتواصل مع الدعم؟'),
         L('Email <a href="mailto:{email}">{email}</a>.', 'راسلنا على <a href="mailto:{email}">{email}</a>.')),
    ],
}

FINAL = {
    'h2': L('Your next walkthrough, finished on site.', 'جولة الفحص القادمة، تنتهي في الموقع.'),
    'p': L('Pay once. Everything in the app is included. No account needed. Your data stays on your phone.',
           'ادفع مرة واحدة. كل ما في التطبيق مشمول. بلا حساب، وتبقى بياناتك على هاتفك.'),
}

LAUNCH = {
    'kicker': L('Launch offer', 'عرض الإطلاق'),
    'h2': L('Coming soon to Google Play.', 'قريباً على Google Play.'),
    'p': L('Email us and we will tell you when Keyday is out. The first 20 people to write get a '
           'free promo code for the full app, worth US$9.99.',
           'راسلنا لنخبرك عند صدور Keyday. وأول 20 شخصاً يراسلوننا يحصلون على رمز ترويجي مجاني '
           'للتطبيق كاملاً، قيمته 9.99 دولار أمريكي.'),
    'steps': [
        L('Send us a short email.', 'أرسل إلينا رسالة قصيرة.'),
        L('When Keyday is out, we email you the Google Play link.',
          'عند صدور Keyday نرسل إليك رابطه على Google Play.'),
        L('If you are one of the first 20, your promo code is in the same email.',
          'وإن كنت من أول 20 شخصاً، تجد رمزك الترويجي في الرسالة نفسها.'),
    ],
    'cta': L('Email us', 'راسلنا'),
    'direct': L('Or write to', 'أو اكتب إلى'),
    'privacy': L('How we use your email', 'كيف نستخدم بريدك'),
    # shown instead of 'p', 'steps' and 'fine' once the 20 codes are taken (PROMO_CODES_LEFT = False)
    'p_gone': L('Email us and we will tell you when Keyday is out.', 'راسلنا لنخبرك عند صدور Keyday.'),
    'fine_gone': L('The 20 launch promo codes are taken. We send one email and no newsletter.',
                   'نفدت رموز الإطلاق العشرون. نرسل رسالة واحدة، ولا نرسل نشرة بريدية.'),
    'fine': L('One code per person, with nothing to buy and nothing to do in return. You redeem it on Google Play, '
              'wherever Keyday is sold, before the date in our email. When the 20 codes are taken, we still '
              'tell you when Keyday is out. We send that one email and no newsletter.',
              'رمز واحد لكل شخص، دون شراء ودون أي مقابل. تستخدمه على Google Play حيث يُباع Keyday، قبل التاريخ '
              'المذكور في رسالتنا. وبعد نفاد الرموز العشرين نخبرك أيضاً عند صدور Keyday. '
              'نرسل هذه الرسالة وحدها، ولا نرسل نشرة بريدية.'),
    'subject': L('Tell me when Keyday is out', 'أخبروني عند صدور Keyday'),
    'body': L('Hi Keyday team,\n\nPlease tell me when Keyday is out on Google Play.\n',
              'مرحباً فريق Keyday،\n\nأرجو إخباري عند صدور Keyday على Google Play.\n'),
    'hero_cta': L('Tell me at launch', 'أخبرني عند الإطلاق'),
    'header_cta': L('Launch offer', 'عرض الإطلاق'),
    'or': L('Get notified at launch', 'أخبرني عند الإطلاق'),
}

NOT_FOUND = {
    'title': L('Page not found | Keyday', 'الصفحة غير موجودة | Keyday'),
    'h1': L('This page does not exist.', 'هذه الصفحة غير موجودة.'),
    'p': L('The link may be old or mistyped.', 'ربما يكون الرابط قديماً أو مكتوباً بشكل خاطئ.'),
}

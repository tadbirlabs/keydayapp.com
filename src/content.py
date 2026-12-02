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
    'contact_title': L('Contact and support | Keyday', 'التواصل والدعم | Keyday'),
    'contact_desc': L('How to reach Keyday support by email, what to include so we can help quickly, and where '
                      'refunds are handled.',
                      'كيف تتواصل مع دعم Keyday بالبريد الإلكتروني، وما الذي ترسله لنساعدك بسرعة، ومن يتولى '
                      'استرداد المبلغ.'),
    'og_alt': L('Keyday: walk the unit, send the report before you leave',
                'Keyday: افحص الوحدة، وأرسل التقرير قبل أن تغادر'),
    'og_line': L('US$9.99 · one-time purchase · for Android', '9.99 دولار · شراء لمرة واحدة · لأندرويد'),
    'snag_title': L('New-build snagging checklist, room by room | Keyday',
                    'قائمة فحص المنزل الجديد قبل الاستلام | Keyday'),
    'snag_desc': L('A free room-by-room snagging checklist for a new-build home: what to check outside and inside, '
                   'and how to report snags so your builder fixes them.',
                   'قائمة مجانية لفحص المنزل الجديد قبل الاستلام، غرفة غرفة: ما الذي تفحصه في الخارج والداخل، '
                   'وكيف تسجّل الملاحظات ليصلحها المطوّر أو المقاول.'),
    'punch_title': L('New construction punch list: final walkthrough | Keyday',
                     'قائمة الجولة النهائية قبل استلام المنزل الجديد | Keyday'),
    'punch_desc': L('A free punch list for the final walkthrough of a new home: what to check outside, room by room '
                    'and in the systems, and how to write items your builder will fix.',
                    'قائمة مجانية للجولة النهائية قبل استلام منزل جديد: ما الذي تفحصه في الخارج وفي كل غرفة وفي '
                    'الأنظمة، وكيف تكتب الملاحظات ليصلحها المقاول.'),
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
    'foot_guides': L('Free guides', 'أدلة مجانية'),
    'foot_company': L('Company', 'الشركة'),
    'footer_privacy': L('Privacy policy', 'سياسة الخصوصية'),
    'footer_support': L('Support', 'الدعم'),
    'footer_contact': L('Contact', 'تواصل معنا'),
    'footer_snagging': L('Snagging checklist', 'قائمة فحص المنزل الجديد'),
    'footer_punch': L('Punch list checklist', 'قائمة الجولة النهائية'),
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
    'shot_alt': L('Keyday on an Android phone: a new-home inspection with issues grouped by room, each with a photo '
                  'and its status',
                  'تطبيق Keyday على هاتف أندرويد: فحص استلام بملاحظات مرتبة حسب الغرفة، لكل منها صورة وحالة'),
    'page_alt': L('A page of a Keyday PDF report: Before and After photos of a defect side by side, with its '
                  'priority and status',
                  'صفحة من تقرير Keyday بصيغة PDF: عيبان في غرفة المعيشة، لكل منهما صورته والأولوية والحالة'),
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
         'alt': L('The issue editor: two photos of a chipped floor tile with its title, ready phrases, room, trade and priority',
                  'شاشة الملاحظة: صورة تطبيل في بلاط الأرضية مع العنوان والعبارات الجاهزة والمنطقة والتخصص والأولوية')},
        {'t': L('Mark up', 'حدّد'),
         'p': L('Point at the problem with arrows, circles, boxes, freehand and text. Your original photo is never '
                'changed.',
                'أشِر إلى العيب بسهم أو دائرة أو مستطيل أو بالقلم أو بنص، ولا تتغير صورتك الأصلية أبداً.'),
         'alt': L('The mark-up editor: a red arrow and a "Crack" label drawn on a photo of a wall crack',
                  'محرر العلامات: سهم أحمر وكلمة «شرخ» على صورة شرخ في الجدار')},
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
    'note': L('Made in Keyday 1.0 from a demo punch list. The address, client and company are made up.', 'أُنشئ في Keyday 1.0 من قائمة عيوب تجريبية. العنوان والعميل والشركة أسماء غير حقيقية.'),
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

# /snagging-checklist/: a free guide for new-home buyers and inspectors (UK "snagging", US "punch list").
# General building advice in our own words; the app lines reuse claims already proven above.
SNAG = {
    'eyebrow': L('Free checklist', 'قائمة مجانية'),
    'h1': L('New-build snagging checklist: what to check, room by room',
            'قائمة فحص المنزل الجديد قبل الاستلام، غرفة غرفة'),
    'lead': L('Use this checklist to inspect a new home before you move in, or soon after. Go room by room, '
              'photograph each snag, and send your builder one clear list.',
              'استخدم هذه القائمة لفحص منزلك الجديد قبل أن تسكنه أو بعد استلامه بقليل. افحصه غرفة غرفة، وصوّر كل '
              'ملاحظة، ثم أرسل إلى المطوّر أو المقاول قائمة واحدة واضحة.'),
    'before_h2': L('Before you start', 'قبل أن تبدأ'),
    'before': [
        L('Go in daylight and allow a few hours. A careful check of a family home is slow work.',
          'اذهب في وضح النهار وخصّص بضع ساعات، ففحص منزل عائلي بعناية يحتاج إلى وقت.'),
        L('Bring a torch, a small spirit level and a charged phone. A plug-in socket tester helps too.',
          'أحضر مصباحاً يدوياً وميزان ماء صغيراً وهاتفاً مشحوناً، ويفيدك أيضاً جهاز صغير لاختبار المقابس الكهربائية.'),
        L('Read your contract or new-home warranty: it says how long the builder has to fix defects, and how to '
          'report them.',
          'اقرأ عقدك أو ضمان المنزل: فيه المدة التي يلتزم فيها المطوّر أو المقاول بإصلاح العيوب، وطريقة الإبلاغ '
          'عنها.'),
        L('Check every room in the same order: ceiling, walls, floor, then doors, windows and fittings.',
          'افحص كل غرفة بالترتيب نفسه: السقف ثم الجدران ثم الأرضية، ثم الأبواب والنوافذ والتجهيزات.'),
    ],
    # Each item is "Label: what to look for"; build.py sets the label in bold.
    'sections': [
        {'id': 'outside', 'h': L('Outside', 'خارج المنزل'), 'items': [
            L('Walls and cladding: no cracks, chips, stains or gaps in the mortar.',
              'الجدران والواجهات: لا شروخ ولا كسور ولا بقع ولا فراغات في المونة بين الطوب.'),
            L('Roof: from a safe spot, look for damaged or missing tiles and blocked rainwater outlets. Never climb '
              'onto a pitched roof.',
              'السطح: من مكان آمن، ابحث عن بلاط تالف أو ناقص وعن مصارف مطر مسدودة. ولا تصعد أبداً إلى سقف مائل.'),
            L('Gutters and downpipes: fixed firmly, joined up and not leaking.',
              'المزاريب وأنابيب تصريف المطر: مثبّتة جيداً ومتصلة ولا تسرّب.'),
            L('Paths and driveway: level, with no loose slabs, and rainwater runs away from the house instead of '
              'pooling.',
              'الممرات ومدخل السيارات: مستوية بلا بلاط مخلخل، وتنصرف مياه المطر بعيداً عن المنزل ولا تتجمّع.'),
            L('Garden: fences and gates firm, gates latch, and the ground is level and clear of building rubble.',
              'الحديقة: الأسوار والبوابات ثابتة، والبوابات تُغلق جيداً، والأرض مستوية وخالية من مخلفات البناء.'),
            L('Garage: the door opens, closes and locks smoothly; lights and sockets work.',
              'المرآب: الباب يُفتح ويُغلق ويُقفل بسلاسة، والإنارة والمقابس تعمل.'),
            L('Outside lights, taps and vents: all fitted, working and not blocked.',
              'الإنارة الخارجية والصنابير وفتحات التهوية: كلها مركّبة وتعمل وغير مسدودة.'),
        ]},
        {'id': 'every-room', 'h': L('In every room', 'في كل غرفة'), 'items': [
            L('Ceilings and walls: no cracks, holes, bumps or patchy paint. Hold a torch flat against the wall to '
              'show up bumps.',
              'الأسقف والجدران: لا شروخ ولا ثقوب ولا تموجات ولا دهان غير متساوٍ. سلّط المصباح موازياً للجدار لتظهر '
              'التموجات.'),
            L('Floors: level, with no creaks, gaps or lifting edges; tiles and carpets undamaged.',
              'الأرضيات: مستوية، بلا صرير ولا فراغات ولا أطراف مرتفعة، والبلاط والسجاد بلا تلف.'),
            L('Doors: open and close without catching, latch first time, and every lock has its key.',
              'الأبواب: تُفتح وتُغلق دون احتكاك، وتنغلق من أول مرة، ولكل قفل مفتاحه.'),
            L('Windows: open, close and lock; seals intact; no scratched or chipped glass.',
              'النوافذ: تُفتح وتُغلق وتُقفل، والعوازل سليمة، والزجاج بلا خدوش ولا كسور.'),
            L('Skirting boards and trims: fixed tight, joints filled and painted cleanly.',
              'الوزرات والحواف: مثبّتة جيداً، ووصلاتها معبّأة ومدهونة بإتقان.'),
            L('Sockets, switches and lights: straight, firmly fixed and all working.',
              'المقابس والمفاتيح والإنارة: مستقيمة ومثبّتة جيداً وتعمل كلها.'),
            L('Heating and cooling: every radiator, heater or air-conditioning unit works, and the controls '
              'respond.',
              'التدفئة والتكييف: كل مشعاع أو مدفأة أو وحدة تكييف تعمل، وأجهزة التحكم تستجيب.'),
            L('Smoke alarms: fitted and working. Press the test button.',
              'أجهزة إنذار الدخان: مركّبة وتعمل. اضغط زر الاختبار.'),
            L('Sealant: neat, unbroken lines around baths, basins, worktops and window frames.',
              'السيليكون: خطوط متصلة ونظيفة حول أحواض الاستحمام والمغاسل وأسطح المطبخ وإطارات النوافذ.'),
        ]},
        {'id': 'kitchen', 'h': L('Kitchen and utility room', 'المطبخ وغرفة الغسيل'), 'items': [
            L('Cupboards and drawers: lined up, open fully, close properly and are not chipped.',
              'الخزائن والأدراج: متناسقة، وتُفتح بالكامل، وتُغلق جيداً، وبلا كسور.'),
            L('Worktops: no scratches or chips, tight joints, sealed along the wall.',
              'أسطح العمل: بلا خدوش ولا كسور، ووصلاتها محكمة، ومعزولة عند الجدار.'),
            L('Appliances: switch each one on, including the cooker hood.',
              'الأجهزة: شغّل كل جهاز، ومنها شفاط المطبخ.'),
            L('Sink and taps: hot and cold are the right way round, nothing drips, and the water drains quickly.',
              'الحوض والصنابير: الساخن والبارد في مكانيهما الصحيحين، ولا تنقيط، والماء ينصرف بسرعة.'),
            L('Under the sink: run the water for a minute, then look for leaks with a torch.',
              'تحت الحوض: شغّل الماء دقيقة، ثم ابحث بالمصباح عن أي تسريب.'),
            L('Washing machine space: water and waste connections in place and not leaking.',
              'مكان الغسالة: توصيلات المياه والصرف موجودة ولا تسرّب.'),
        ]},
        {'id': 'bathrooms', 'h': L('Bathrooms, en suites and toilets', 'الحمامات ودورات المياه'), 'items': [
            L('Bath, shower tray and basin: no chips, cracks or scratches.',
              'حوض الاستحمام وقاعدة الدش والمغسلة: بلا كسور ولا شروخ ولا خدوش.'),
            L('Taps and showers: good pressure, hot water arrives, no drips or leaks.',
              'الصنابير والدش: ضغط جيد، ويصل الماء الساخن، بلا تنقيط ولا تسريب.'),
            L('Drains: water clears quickly, with no gurgling or smells.',
              'الصرف: ينصرف الماء بسرعة، بلا قرقرة ولا روائح.'),
            L('Toilets: flush fully and refill, and the seat is secure.',
              'المراحيض: يعمل السيفون جيداً ويمتلئ الخزان من جديد، والمقعد ثابت.'),
            L('Tiles: even, with full grout lines. Tap them gently: a hollow sound can mean a poorly fixed tile.',
              'البلاط: مستوٍ، وفواصله ممتلئة. انقر عليه برفق، فالصوت الأجوف قد يعني بلاطة غير مثبّتة جيداً.'),
            L('Fan and shower screen: the extractor fan runs, and the screen or door keeps the water in.',
              'الشفاط وحاجز الدش: شفاط الهواء يعمل، والحاجز أو الباب يمنع خروج الماء.'),
        ]},
        {'id': 'rooms', 'h': L('Bedrooms, living rooms and stairs', 'غرف النوم والمعيشة والدرج'), 'items': [
            L('Built-in wardrobes: doors aligned and running smoothly; shelves and rails fixed.',
              'الخزائن المدمجة: الأبواب متناسقة وتتحرك بسلاسة، والرفوف والقضبان مثبّتة.'),
            L('Stairs: no creaks; handrail and balustrade firm along their full length.',
              'الدرج: بلا صرير، والدرابزين ثابت على طوله كله.'),
            L('Sockets, TV and data points: the number and positions match your plans.',
              'المقابس ونقاط التلفاز والإنترنت: عددها ومواضعها مطابقة للمخططات.'),
            L('Finishes: everything matches your specification, from flooring to door handles.',
              'التشطيبات: كل شيء مطابق للمواصفات المتفق عليها، من الأرضيات إلى مقابض الأبواب.'),
        ]},
    ],
    'record_h2': L('How to record a snag so it gets fixed', 'كيف تسجّل الملاحظة لكي تُصلَح'),
    'record': [
        L('Say exactly where it is: the room, the wall or fitting, and the spot. For example: "Main bedroom, window '
          'wall, left of the window".',
          'حدّد مكانها بدقة: الغرفة، ثم الجدار أو القطعة، ثم الموضع. مثلاً: «غرفة النوم الرئيسية، جدار النافذة، '
          'يسار النافذة».'),
        L('Take two photos: a wide one that shows where, and a close one that shows the problem. Mark the problem '
          'on the photo.',
          'التقط صورتين: واحدة واسعة تُظهر المكان، وأخرى قريبة تُظهر العيب. ثم حدّد العيب على الصورة.'),
        L('Describe the problem, not the fix: "Paint missing on the skirting board, 20 cm", not "Repaint".',
          'صِف العيب لا طريقة إصلاحه: «دهان ناقص على الوزرة بطول 20 سم»، لا «أعِد الدهان».'),
        L('Number every snag and send the whole list in writing. Keep a copy and note the date you sent it.',
          'رقّم كل ملاحظة وأرسل القائمة كاملة كتابةً، واحتفظ بنسخة منها وبتاريخ إرسالها.'),
        L('When the builder says a snag is fixed, check it again and photograph the result.',
          'عندما يخبرك المطوّر أو المقاول بإصلاح ملاحظة، افحصها مجدداً وصوّر النتيجة.'),
    ],
    'app_kicker': L('Do it on your phone', 'افحص بهاتفك'),
    'app_h2': L('Keep your snag list in Keyday', 'سجّل ملاحظاتك في Keyday'),
    'app_p': L('Keyday is a snag list app for Android. Start a project from a house template and the rooms are '
               'ready, from the entrance to the exterior. You can add or rename any room.',
               'Keyday تطبيق أندرويد لتسجيل ملاحظات الفحص. ابدأ مشروعاً من قالب الفيلا فتجد الغرف جاهزة، من المدخل '
               'إلى الواجهات الخارجية، ويمكنك إضافة أي غرفة أو تغيير اسمها.'),
    'app_points': [
        L('Log a snag with a photo in under 30 seconds, in the right room.',
          'سجّل ملاحظة مع صورتها في أقل من 30 ثانية، في الغرفة الصحيحة.'),
        L('Point at the problem with arrows, circles and text. Your original photo is never changed.',
          'أشِر إلى العيب بسهم أو دائرة أو نص، ولا تتغير صورتك الأصلية أبداً.'),
        L('Share a PDF report in 3 taps, with the date and time each photo was taken.',
          'شارك تقرير PDF بثلاث نقرات، مع تاريخ التقاط كل صورة ووقته.'),
        L('After the fixes, mark each snag resolved with an After photo and send a re-inspection report.',
          'بعد الإصلاح، علِّم كل ملاحظة بأنها «مُعالَجة» مع صورة «بعد»، وأرسل تقرير إعادة الفحص.'),
        L('Works offline, with no account.', 'يعمل دون اتصال وبلا حساب.'),
    ],
    'price': L('US$9.99, one-time purchase. Everything in the app is included.',
               '9.99 دولار أمريكي تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
    'sample': L('See a sample report', 'اطّلع على نموذج تقرير'),
    'note': L('This checklist is general guidance, not a professional survey. For a full inspection, hire a '
              'qualified snagging inspector.',
              'هذه القائمة إرشادات عامة، وليست فحصاً مهنياً. وللفحص الكامل، استعن بمهندس فحص مؤهل.'),
    'see_also': L('Buying in the US or Australia? See the <a href="{url}">punch list for the final walkthrough</a>.',
                  'تشتري في الولايات المتحدة أو أستراليا؟ اطّلع على <a href="{url}">قائمة الجولة النهائية قبل '
                  'الاستلام</a>.'),
}

# /punch-list/: the same kind of free guide in US words ("punch list", "final walkthrough"), also naming the
# Australian practical completion inspection. General building advice in our own words, hedged where practice
# differs by builder or state; the app lines reuse claims already proven above.
PUNCH = {
    'eyebrow': L('Free checklist', 'قائمة مجانية'),
    'h1': L('New construction punch list: your final walkthrough checklist',
            'قائمة الجولة النهائية قبل استلام المنزل الجديد'),
    'lead': L('Use this punch list on the final walkthrough of a newly built home, before closing or handover. '
              'Check each area in turn, photograph every item, and give your builder one clear written list. In '
              'Australia, the same check is often called the practical completion inspection (PCI) or handover '
              'inspection.',
              'استخدم هذه القائمة في الجولة النهائية على منزل جديد البناء، قبل توقيع الاستلام. افحص كل جزء بدوره، '
              'وصوّر كل ملاحظة، ثم سلّم المقاول قائمة واحدة واضحة ومكتوبة. وفي أستراليا يُسمّى هذا الفحص غالباً '
              'فحص الإنجاز العملي (PCI) أو فحص التسليم.'),
    'before_h2': L('Before the walkthrough', 'قبل الجولة'),
    'before': [
        L('Ask for the walkthrough in daylight, with the power and water on, and allow at least two hours.',
          'اطلب أن تكون الجولة في وضح النهار، والكهرباء والماء موصولان، وخصّص لها ساعتين على الأقل.'),
        L('Bring a flashlight, a plug-in outlet tester, a phone charger and a roll of painter\'s tape. Ask your '
          'builder before you put tape on anything.',
          'أحضر مصباحاً يدوياً، وجهازاً صغيراً لاختبار المقابس، وشاحناً لهاتفك، وبكرة شريط لاصق للدهان. واستأذن '
          'المقاول قبل أن تلصق الشريط على أي شيء.'),
        L('Have your contract, plans and selections sheet with you, so you can check that what was built is what '
          'you chose.',
          'احمل معك العقد والمخططات وقائمة المواصفات التي اخترتها، لتتأكد أن ما بُني هو ما اخترته.'),
        L('Read the builder\'s warranty: it says what is covered, for how long, and how to report problems. Many '
          'builders also offer a walkthrough before the first year ends.',
          'اقرأ ضمان المقاول: فيه ما يشمله ومدته وطريقة الإبلاغ عن المشكلات. ويعرض كثير من المقاولين أيضاً '
          'جولة فحص قبل نهاية السنة الأولى.'),
    ],
    # Each item is "Label: what to look for"; build.py sets the label in bold.
    'sections': [
        {'id': 'exterior', 'h': L('Exterior, yard and garage', 'الواجهات والفناء والمرآب'), 'items': [
            L('Siding, brick and stucco: no cracks, gaps, dents or missing caulk around windows and doors.',
              'الواجهات والطوب والملاط الخارجي: لا شروخ ولا فراغات ولا انبعاجات، ولا مانع تسرّب ناقص حول '
              'النوافذ والأبواب.'),
            L('Roof and gutters: from the ground, no damaged or missing shingles; gutters fixed, joined and '
              'draining away from the house.',
              'السقف والمزاريب: من الأرض، لا ألواح سقف تالفة أو ناقصة، والمزاريب مثبّتة ومتصلة وتصرف الماء بعيداً '
              'عن المنزل.'),
            L('Grading and drainage: the ground slopes away from the foundation, with no low spots where water can '
              'pool.',
              'ميل الأرض والتصريف: تنحدر الأرض بعيداً عن الأساسات، ولا منخفضات يتجمّع فيها الماء.'),
            L('Driveway, walks and patio: no wide cracks, chips or uneven slabs.',
              'مدخل السيارات والممرات والفناء: لا شروخ واسعة ولا كسور ولا بلاطات غير مستوية.'),
            L('Garage door: opens and closes smoothly, and reverses when something breaks the sensor beam.',
              'باب المرآب: يُفتح ويُغلق بسلاسة، ويعود للارتفاع إذا قطع شيء شعاع الحساس.'),
            L('Outdoor faucets, lights and outlets: all fitted and working.',
              'الصنابير والإنارة والمقابس الخارجية: كلها مركّبة وتعمل.'),
        ]},
        {'id': 'interior', 'h': L('In every room', 'في كل غرفة'), 'items': [
            L('Drywall and paint: no nail pops, cracks, dents, visible seams or missed spots. Shine a flashlight '
              'along the wall to show them.',
              'الجدران الجبسية والدهان: لا رؤوس مسامير بارزة ولا شروخ ولا انبعاجات ولا فواصل ظاهرة ولا مواضع بلا '
              'دهان. سلّط المصباح موازياً للجدار لتظهر.'),
            L('Floors: no scratches, gaps, squeaks or lifting edges; carpet seams tight and tiles not cracked.',
              'الأرضيات: بلا خدوش ولا فراغات ولا صرير ولا أطراف مرتفعة، ووصلات السجاد محكمة والبلاط غير مشروخ.'),
            L('Doors and hardware: doors swing and latch without sticking, stops are fitted, and every lock has its '
              'key.',
              'الأبواب وملحقاتها: تُفتح وتنغلق دون احتكاك، ومصدّات الأبواب مركّبة، ولكل قفل مفتاحه.'),
            L('Windows and screens: open, close and lock; no scratched glass or torn screens.',
              'النوافذ وشبك الحشرات: تُفتح وتُغلق وتُقفل، والزجاج بلا خدوش، والشبك غير ممزّق.'),
            L('Baseboards and trim: tight to the wall and floor, with nail holes filled and joints caulked.',
              'الوزرات والحواف: ملاصقة للجدار والأرضية، وثقوب المسامير معبّأة، والوصلات معزولة.'),
            L('Outlets and switches: test each outlet with the tester, and check that every switch works its '
              'light or outlet.',
              'المقابس والمفاتيح: اختبر كل مقبس بجهاز الاختبار، وتأكد أن كل مفتاح يشغّل الإنارة أو المقبس الخاص به.'),
            L('Heating and cooling vents: air flows from every vent, and returns are not blocked.',
              'فتحات التدفئة والتكييف: يخرج الهواء من كل فتحة، وفتحات سحب الهواء غير مسدودة.'),
            L('Smoke and carbon monoxide alarms: fitted where your plans show them. Press each test button.',
              'أجهزة إنذار الدخان وأول أكسيد الكربون: مركّبة حيث تُظهرها المخططات. اضغط زر الاختبار في كل جهاز.'),
        ]},
        {'id': 'kitchen', 'h': L('Kitchen and laundry', 'المطبخ وغرفة الغسيل'), 'items': [
            L('Cabinets and drawers: aligned, open fully, soft-close where specified, and no chips or scratches.',
              'الخزائن والأدراج: متناسقة وتُفتح بالكامل، والإغلاق الهادئ يعمل حيث نصّت المواصفات، وبلا كسور ولا '
              'خدوش.'),
            L('Countertops: no chips or cracks, tight seams, and caulked along the backsplash.',
              'أسطح العمل: بلا كسور ولا شروخ، ووصلاتها محكمة، ومعزولة عند الجدار الخلفي.'),
            L('Appliances: run each one, including the dishwasher, disposal and range hood.',
              'الأجهزة: شغّل كل جهاز، ومنها غسالة الصحون وطاحونة الفضلات وشفاط المطبخ.'),
            L('Sink and faucet: hot and cold on the correct sides, good pressure, and no leaks under the sink after '
              'a minute of running water.',
              'الحوض والصنبور: الساخن والبارد في جهتيهما الصحيحتين، والضغط جيد، ولا تسريب تحت الحوض بعد تشغيل الماء '
              'دقيقة.'),
            L('GFCI outlets near water: press TEST and the power goes off, press RESET and it comes back.',
              'المقابس المحمية قرب الماء (GFCI): اضغط TEST فتنقطع الكهرباء، ثم RESET فتعود.'),
            L('Laundry: water and drain hookups in place, a dryer vent that leads outside, and no leaks.',
              'غرفة الغسيل: توصيلات المياه والصرف موجودة، وفتحة تهوية المجفف تخرج إلى الخارج، ولا تسريب.'),
        ]},
        {'id': 'bathrooms', 'h': L('Bathrooms', 'الحمامات'), 'items': [
            L('Tub, shower and vanity: no chips, cracks or scratches; caulk is neat and unbroken.',
              'حوض الاستحمام والدش والمغسلة: بلا كسور ولا شروخ ولا خدوش، ومانع التسرّب نظيف ومتصل.'),
            L('Faucets and shower: good pressure, hot water arrives, and nothing drips.',
              'الصنابير والدش: ضغط جيد، ويصل الماء الساخن، ولا تنقيط.'),
            L('Drains and toilets: water clears quickly, toilets flush fully and refill, and the toilet does not '
              'rock.',
              'الصرف والمراحيض: ينصرف الماء بسرعة، والسيفون يعمل جيداً ويمتلئ الخزان، والمرحاض ثابت لا يتأرجح.'),
            L('Tile and grout: even tiles, full grout lines, no cracked or hollow-sounding tiles.',
              'البلاط والفواصل: بلاط مستوٍ وفواصل ممتلئة، بلا بلاط مشروخ ولا بلاط يصدر صوتاً أجوف.'),
            L('Exhaust fan and mirrors: the fan runs and vents, and mirrors and towel bars are fixed firmly.',
              'شفاط الهواء والمرايا: الشفاط يعمل ويسحب الهواء، والمرايا وحوامل المناشف مثبّتة جيداً.'),
        ]},
        {'id': 'systems', 'h': L('Systems and utilities', 'الأنظمة والمرافق'), 'items': [
            L('Heating and air conditioning: both run from the thermostat, and the filter is clean.',
              'التدفئة والتكييف: يعملان من منظّم الحرارة، والفلتر نظيف.'),
            L('Water heater: installed, with hot water reaching the farthest faucet in a reasonable time.',
              'سخان الماء: مركّب، ويصل الماء الساخن إلى أبعد صنبور في وقت معقول.'),
            L('Electrical panel: every breaker is labeled.', 'لوحة الكهرباء: كل قاطع عليه اسم واضح.'),
            L('Attic and crawl space: from the hatch only, insulation is in place and there are no signs of water. '
              'Do not walk on the attic joists.',
              'العلية والفراغ تحت المنزل: من فتحة الدخول فقط، العزل في مكانه ولا آثار للماء. ولا تمشِ على عوارض '
              'العلية.'),
            L('Manuals and keys: you have the appliance manuals, warranty papers, garage remotes and every key.',
              'الأدلة والمفاتيح: استلمت أدلة الأجهزة وأوراق الضمان وأجهزة التحكم بباب المرآب وكل المفاتيح.'),
        ]},
    ],
    'record_h2': L('How to write a punch list your builder will act on',
                   'كيف تكتب قائمة يعمل بها المقاول'),
    'record': [
        L('Give each item one line, with the room and the exact spot. For example: "Primary bedroom, closet door, '
          'top hinge".',
          'اجعل لكل ملاحظة سطراً واحداً، مع الغرفة والموضع بدقة. مثلاً: «غرفة النوم الرئيسية، باب الخزانة، '
          'المفصّلة العليا».'),
        L('Take a wide photo that shows where, and a close photo that shows the problem. Mark the problem on the '
          'photo.',
          'التقط صورة واسعة تُظهر المكان، وأخرى قريبة تُظهر العيب، ثم حدّد العيب على الصورة.'),
        L('Describe what is wrong, not how to fix it: "Nail pop on ceiling above the stairs", not "Repair ceiling".',
          'صِف الخلل لا طريقة إصلاحه: «رأس مسمار بارز في السقف فوق الدرج»، لا «أصلِح السقف».'),
        L('Number the items and send the list to your builder in writing before closing. Keep a copy with the date.',
          'رقّم الملاحظات وأرسل القائمة إلى المقاول كتابةً قبل توقيع الاستلام، واحتفظ بنسخة مؤرّخة.'),
        L('Walk the list again when the builder says the work is done, and photograph each fix.',
          'راجع القائمة مرة أخرى عندما يخبرك المقاول بانتهاء العمل، وصوّر كل إصلاح.'),
    ],
    'app_kicker': L('Do it on your phone', 'افحص بهاتفك'),
    'app_h2': L('Keep your punch list in Keyday', 'سجّل قائمتك في Keyday'),
    'app_p': L('Keyday is a punch list app for Android. Start a project from a house template and the rooms are '
               'ready, from the entrance to the exterior. You can add or rename any room.',
               'Keyday تطبيق أندرويد لتسجيل ملاحظات الفحص. ابدأ مشروعاً من قالب الفيلا فتجد الغرف جاهزة، من المدخل '
               'إلى الواجهات الخارجية، ويمكنك إضافة أي غرفة أو تغيير اسمها.'),
    'app_points': [
        L('Log a punch item with a photo in under 30 seconds, in the right room.',
          'سجّل ملاحظة مع صورتها في أقل من 30 ثانية، في الغرفة الصحيحة.'),
        L('Point at the problem with arrows, circles and text. Your original photo is never changed.',
          'أشِر إلى العيب بسهم أو دائرة أو نص، ولا تتغير صورتك الأصلية أبداً.'),
        L('Share a PDF report in 3 taps, on Letter or A4, with the date and time each photo was taken.',
          'شارك تقرير PDF بثلاث نقرات، بمقاس Letter أو A4، مع تاريخ التقاط كل صورة ووقته.'),
        L('Call the items punch items, snags, defects or issues in the report.',
          'سمِّ البنود في التقرير ملاحظات أو عيوباً أو عيوب تشطيب.'),
        L('After the fixes, mark each item resolved with an After photo and send a re-inspection report.',
          'بعد الإصلاح، علِّم كل ملاحظة بأنها «مُعالَجة» مع صورة «بعد»، وأرسل تقرير إعادة الفحص.'),
        L('Works offline, with no account.', 'يعمل دون اتصال وبلا حساب.'),
    ],
    'price': L('US$9.99, one-time purchase. Everything in the app is included.',
               '9.99 دولار أمريكي تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
    'sample': L('See a sample report', 'اطّلع على نموذج تقرير'),
    'note': L('This checklist is general guidance, not a professional inspection, and builders\' warranties differ. '
              'For a full inspection, hire a licensed home inspector.',
              'هذه القائمة إرشادات عامة، وليست فحصاً مهنياً، وتختلف ضمانات المقاولين من واحد لآخر. وللفحص الكامل، '
              'استعن بمفتش عقارات مرخّص.'),
    'see_also': L('Buying a new build in the UK? See the <a href="{url}">snagging checklist</a>.',
                  'تشتري منزلاً جديداً في المملكة المتحدة؟ اطّلع على <a href="{url}">قائمة فحص المنزل الجديد</a>.'),
}

CONTACT = {
    'h1': L('Contact and support', 'التواصل والدعم'),
    'lead': L('Questions, problems, ideas or a report that looks wrong: email us. A person at Tadbir Labs, the '
              'maker of Keyday, reads every message.',
              'سؤال أو مشكلة أو فكرة، أو تقرير لا يظهر كما تتوقع: راسلنا. يقرأ كل رسالة شخص من فريق Tadbir Labs، '
              'مطوّر Keyday.'),
    'email_label': L('Email', 'البريد الإلكتروني'),
    'include_h2': L('Help us help you faster', 'لنساعدك بشكل أسرع'),
    'include': [
        L('What you were doing, what you expected and what happened instead.',
          'ما الذي كنت تفعله، وما الذي توقعته، وما الذي حدث بدلاً منه.'),
        L('Your phone model and Android version.', 'طراز هاتفك وإصدار أندرويد.'),
        L('The diagnostics file: in Keyday, open Settings, then Export diagnostics, and attach the file. It holds '
          'the app version, phone model, counts, settings and recent error types, and no project names, clients, '
          'addresses, notes or photos.',
          'ملف التشخيص: في Keyday افتح الإعدادات ثم «تصدير ملف التشخيص»، وأرفق الملف. يحتوي على إصدار التطبيق وطراز '
          'الهاتف والأعداد والإعدادات وأنواع الأخطاء الأخيرة، ولا يحتوي على أسماء المشاريع أو العملاء أو العناوين '
          'أو الملاحظات أو الصور.'),
        L('A screenshot, if it shows the problem. Please hide anything private about your clients first.',
          'لقطة شاشة إن كانت توضّح المشكلة. يُرجى إخفاء أي بيانات خاصة بعملائك قبل إرسالها.'),
    ],
    'more_h2': L('Refunds and privacy', 'الاسترداد والخصوصية'),
    'refund': L('You buy Keyday on Google Play, so refunds follow <a href="{refund_url}">Google Play\'s refund '
                'policy</a>.',
                'تشتري Keyday من Google Play، لذا يخضع استرداد المبلغ <a href="{refund_url}">لسياسة الاسترداد في '
                'Google Play</a>.'),
    'privacy': L('To ask about your data or to have something you sent us deleted, email us too. The '
                 '<a href="{privacy_url}">privacy policy</a> explains what Keyday keeps and where.',
                 'للسؤال عن بياناتك أو لحذف شيء أرسلته إلينا، راسلنا أيضاً. وتشرح <a href="{privacy_url}">سياسة '
                 'الخصوصية</a> ما يحفظه Keyday وأين يحفظه.'),
}

NOT_FOUND = {
    'title': L('Page not found | Keyday', 'الصفحة غير موجودة | Keyday'),
    'h1': L('This page does not exist.', 'هذه الصفحة غير موجودة.'),
    'p': L('The link may be old or mistyped.', 'ربما يكون الرابط قديماً أو مكتوباً بشكل خاطئ.'),
}

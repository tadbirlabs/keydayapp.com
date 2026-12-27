"""All words on keydayapp.com, English and Arabic side by side.

Rules (from the Keyday project):
- Only claims the shipped Keyday 1.0.0 app proves: real features, approved App Store & Google Play lines
  ("Pay once. Everything in the app is included." / "No account needed. Your projects stay on your phone."),
  and test-backed reliability lines.
- Never promise "no subscription ever", "no in-app purchases" or "never uses the internet": a paid cloud
  add-on may come later.
- English first (US, UK, Australia); Arabic is a full, natural translation using مسئول / مسئولة / المسئولية.
Every entry is {'en': ..., 'ar': ...}; build.py refuses to run if one side is missing.
"""

PRICE_USD = '11.99'
SUPPORT_EMAIL = 'support@keydayapp.com'
PLAY_ID = 'com.tadbirlabs.keyday'
APP_STORE_ID = '6842147290'
# Keyday is live on both stores (App Store since December 25, 2026). False would bring back the Google Play only
# site, with its "iPhone is coming soon" lines and email button.
APP_STORE_LIVE = True


def L(en, ar):
    return {'en': en, 'ar': ar}


def S(android_only, both):
    """Words that depend on the App Store: before Keyday is out on iPhone, and after."""
    return both if APP_STORE_LIVE else android_only


META = {
    'home_title': L('Keyday: Punch List & Snagging App with PDF Reports',
                    'Keyday | تطبيق فحص العقارات وتقارير الاستلام بصيغة PDF'),
    'home_desc': S(L('Punch list, snagging and handover inspection app for Android. Mark up photos, compare '
                     'Before & After, send branded PDFs offline. US$11.99. iPhone coming soon.',
                     'تطبيق فحص العقارات وقوائم الملاحظات لأندرويد. وضّح الصور، قارن قبل وبعد، وأرسل تقرير PDF '
                     'بشعار شركتك دون اتصال. 11.99 دولار. الآيفون قريباً.'),
                   L('Punch list, snagging and handover inspection app for iPhone and Android. Mark up photos, '
                     'compare Before & After, send branded PDFs offline. US$11.99.',
                     'تطبيق فحص العقارات وقوائم الملاحظات للآيفون وأندرويد. وضّح الصور، قارن قبل وبعد، '
                     'وأرسل تقرير PDF بشعار شركتك دون اتصال. 11.99 دولار.')),
    'privacy_title': L('Privacy policy | Keyday', 'سياسة الخصوصية | Keyday'),
    'privacy_desc': L('How Keyday for iPhone and Android handles your data: fully offline, no account, '
                      'no ads and no tracking.',
                      'كيف يتعامل Keyday للآيفون وأندرويد مع بياناتك: يعمل دون اتصال بالكامل، بلا حساب ولا إعلانات '
                      'ولا تتبع.'),
    'contact_title': L('Contact and support | Keyday', 'التواصل والدعم | Keyday'),
    'contact_desc': L('How to reach Keyday support by email, what to include so we can help quickly, and who '
                      'handles refunds.',
                      'كيف تتواصل مع دعم Keyday بالبريد الإلكتروني، وما الذي ترسله لنساعدك بسرعة، ومن يتولى '
                      'استرداد المبلغ.'),
    'compare_title': L('Site Audit Pro alternative: Keyday compared',
                       'بديل Site Audit Pro: مقارنة مع Keyday'),
    'compare_desc': L('Keyday and Site Audit Pro side by side: price, photos per issue, folders, due dates, '
                      'languages and sync, plus when Site Audit Pro is the better pick.',
                      'مقارنة بين Keyday وSite Audit Pro: السعر، وعدد الصور في كل ملاحظة، والمجلدات، ومواعيد الإصلاح، '
                      'واللغات، والمزامنة، ومتى يكون Site Audit Pro أنسب لك.'),
    'og_alt': L('Keyday: walk the site, send the report before you leave',
                'Keyday: افحص الموقع، وأرسل التقرير قبل أن تغادر'),
    'og_line': S(L('US$11.99 · one-time purchase · Android', '11.99 دولار · شراء لمرة واحدة · أندرويد'),
                 L('US$11.99 · one-time purchase · iPhone & Android',
                   '11.99 دولار · شراء لمرة واحدة · آيفون وأندرويد')),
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
    'header_cta': L('Get the app', 'حمّل التطبيق'),       # with both stores: leads to the price card
    'play_pre': L('Get it on ', 'احصل عليه من '),          # hidden in the header on small phones
    'play': L('Google Play', 'Google Play'),
    'app_store': L('Download on the App Store', 'حمّله من App Store'),
    # what the official badges say, for screen readers
    'app_store_badge': L('Download on the App Store', 'تنزيل من App Store'),
    'play_badge': L('Get it on Google Play', 'احصل عليه من Google Play'),
    'see_how': L('See how it works', 'تعرّف على طريقة العمل'),
    'footer_made': L('Keyday is made by Tadbir Labs.', 'Keyday من تطوير Tadbir Labs.'),
    'foot_guides': L('Free guides', 'أدلة مجانية'),
    'foot_company': L('Company', 'الشركة'),
    'footer_privacy': L('Privacy policy', 'سياسة الخصوصية'),
    'footer_support': L('Support', 'الدعم'),
    'footer_contact': L('Contact', 'تواصل معنا'),
    'footer_snagging': L('Snagging checklist', 'قائمة فحص المنزل الجديد'),
    'footer_punch': L('Punch list checklist', 'قائمة الجولة النهائية'),
    'footer_compare': L('Site Audit Pro alternative', 'بديل Site Audit Pro'),
    'footer_tm': L('Apple, the Apple logo, iPhone and App Store are trademarks of Apple Inc. Google Play and the Google Play logo '
                   'are trademarks of Google LLC.',
                   'Apple وشعار Apple وiPhone وApp Store علامات تجارية لشركة Apple Inc. وGoogle Play وشعار Google Play '
                   'علامتان تجاريتان لشركة Google LLC.'),
    'back_home': L('Back to the home page', 'العودة إلى الصفحة الرئيسية'),
}

HERO = {
    'eyebrow': S(L('Punch list & snagging app for Android',
                   'تطبيق فحص العقارات وقوائم الملاحظات لأندرويد'),
                 L('Punch list & snagging app for iPhone and Android',
                   'تطبيق فحص العقارات وقوائم الملاحظات للآيفون وأندرويد')),
    'h1': L('Walk the site. Send the report before you leave.',
            'افحص الموقع، وأرسل التقرير قبل أن تغادر.'),
    'lead': L('Keyday turns your walkthrough into an organized punch list and a clean, branded PDF report. '
              'Snap or import photos, mark up defects, compare Before & After repairs, and share right from site.',
              'يحوّل Keyday جولة الفحص إلى قائمة ملاحظات منظمة وتقرير PDF احترافي يحمل شعار شركتك. التقط الصور '
              'أو استوردها، وضّح العيوب، قارن قبل وبعد، وشارك التقرير مباشرة من الموقع.'),
    'price': L('US$11.99', '11.99 دولار أمريكي'),
    'price_rest': L(', one-time purchase. Everything in the app is included.',
                    ' تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
    'trust': [L('Works fully offline', 'يعمل دون اتصال بالكامل'),
              L('English & Arabic', 'بالعربية والإنجليزية'),
              L('No account or ads', 'بلا حساب وبلا إعلانات'),
              L('One-file backup & restore', 'نسخ احتياطي واستعادة بملف واحد')],
    'shot_alt': L('A Keyday project screen: a punch list with numbered issues, photos, assignees, priority '
                  'and completion status',
                  'شاشة مشروع في Keyday: قائمة ملاحظات مرقّمة مع الصور والجهة المسئولة والأولوية '
                  'وحالة المعالجة'),
    'page_alt': L('A Formal Keyday PDF report page showing Before and After shower grout photos side by side, '
                  'with status, priority, tags and timestamps',
                  'صفحة من تقرير Keyday الرسمي بصيغة PDF تعرض صورتَي «قبل» و«بعد» متجاورتين، مع الحالة والأولوية '
                  'والوسوم وتاريخ الالتقاط'),
}

HOW = {
    'kicker': L('How it works', 'طريقة العمل'),
    'h2': L('From site photos to a signed PDF report', 'من صور الموقع إلى تقرير PDF موقّع'),
    'steps': [
        {'t': L('Log', 'سجّل'),
         'p': L('Snap photos on site or add several from your photo library at once. Record the title, notes, '
                'assignee, due date, priority and tags for rooms, floors or trades.',
                'التقط الصور في الموقع أو أضف عدة صور من مكتبة الصور دفعة واحدة. سجّل العنوان والتفاصيل والجهة '
                'المسئولة وموعد الإصلاح والأولوية والوسوم للغرف والأدوار والتخصصات.'),
         'alt': L('The issue screen in Keyday: a sink drain leak with Before/After photo selector, title, notes, '
                  'assignee, due date, priority and room/trade tags',
                  'شاشة الملاحظة في Keyday: تسرب مياه مع خيار قبل وبعد والعنوان والتفاصيل والجهة المسئولة وموعد '
                  'الإصلاح والأولوية والوسوم')},
        {'t': L('Mark up', 'وضّح'),
         'p': L('Point straight at each defect with arrows, circles, boxes, freehand, text labels, blur to hide '
                'private details, and rotation. Your original photo is never changed.',
                'أشِر مباشرة إلى كل عيب بالأسهم والدوائر والمستطيلات والرسم الحر والكتابة والتمويه لإخفاء التفاصيل '
                'وتدوير الصور، ولا تتغير صورتك الأصلية أبداً.'),
         'alt': L('The mark-up editor in Keyday: a red arrow and "Crack" label on a drywall crack photo, with '
                  'arrow, shape, pen, text, blur and rotate tools',
                  'محرر العلامات في Keyday: سهم أحمر وكلمة «شرخ» على صورة شرخ في الجدار، مع أدوات السهم والأشكال '
                  'والقلم والكتابة والتمويه والتدوير')},
        {'t': L('Share', 'شارك'),
         'p': L('Pick Classic or Formal look, filter by status, assignee or tag, add handwritten sign-offs, and '
                'share a branded PDF or CSV + photos ZIP right from your phone.',
                'اختر المظهر الكلاسيكي أو الرسمي، وصفِّ حسب الحالة أو الجهة المسئولة أو الوسم، وأضف توقيعين بخط '
                'اليد، ثم شارك تقرير PDF بشعارك أو ملف CSV مع الصور مباشرة من هاتفك.'),
         'alt': L('The Formal PDF report preview on screen, showing the company header, property cover photo, '
                  'project details and Share button',
                  'معاينة تقرير PDF الرسمي على الشاشة، مع شعار الشركة وصورة غلاف العقار وتفاصيل المشروع وزر '
                  'المشاركة')},
    ],
    'proof': L('Works completely offline — generate and share your finished PDF before leaving site.',
               'يعمل دون اتصال بالكامل — أنشئ تقريرك بصيغة PDF وشاركه قبل مغادرة الموقع.'),
}

FEATURES = {
    'kicker': L('Features', 'الميزات'),
    'h2': L('Everything a real walkthrough needs', 'كل ما تحتاجه جولة الفحص الفعلية'),
    'items': [
        {'icon': 'camera', 't': L('Fast capture & folders', 'تسجيل سريع ومجلدات منظمة'),
         'p': L('Organize inspections into folders with fast search across every project. Log issues with several '
                'photos each, or add many photos from your photo library at once — one item per photo.',
                'نظّم مشاريع الفحص في مجلدات مع بحث سريع في كل المشاريع. سجّل الملاحظة بعدة صور، أو أضف عدة صور '
                'من مكتبة الصور دفعة واحدة بملاحظة لكل صورة.')},
        {'icon': 'markup', 't': L('Mark-up with blur & rotate', 'تعليم الصور بالتمويه والتدوير'),
         'p': L('Arrows, circles, rectangles, freehand, text labels, blur to hide faces or private details, and '
                'rotation. Shapes stay exactly where you drew them, and your originals stay untouched.',
                'أسهم ودوائر ومستطيلات ورسم حر وكتابة وتمويه لإخفاء التفاصيل وتدوير الصور. تبقى العلامات في مكانها '
                'تماماً، ولا تتغير صورك الأصلية أبداً.')},
        {'icon': 'report', 't': L('Classic & Formal PDF reports', 'تقارير PDF كلاسيكية ورسمية'),
         'p': L('Polished reports with your company logo, contact details and project cover photo. Choose Classic '
                'or Formal look, Standard (phone-friendly) or Compact layout, Letter or A4, and custom item wording '
                '(punch item, snag, defect, observation, or your own).',
                'تقرير احترافي بشعار شركتك وبيانات التواصل وصورة غلاف للمشروع. اختر المظهر الكلاسيكي أو الرسمي، '
                'وتخطيطاً قياسياً للهاتف أو مختصراً للطباعة، بمقاس Letter أو A4، وخصّص مصطلح البنود كما تشاء.')},
        {'icon': 'recheck', 't': L('Before & After re-inspections', 'إعادة الفحص وصور قبل وبعد'),
         'p': L('Tag photos Before and After to prove completed repairs side by side with timestamps. Filter to '
                'Open items only, or group by person to send a focused list to each contractor.',
                'ميّز صور «قبل» و«بعد» لعرض الإصلاحات المكتملة جنباً إلى جنب مع تاريخ الالتقاط. وصفِّ التقرير '
                'للملاحظات المفتوحة فقط، أو رتّبه حسب المسئول لإرسال قائمة مخصصة لكل مقاول.')},
        {'icon': 'check', 't': L('Handwritten sign-offs & contacts', 'توقيع بخط اليد وجهات مسئولة'),
         'p': L('Add an Introduction, Closing summary, Responsible parties contact directory, disclaimer, and up '
                'to two handwritten sign-offs (Prepared by & Received by) signed right on your screen.',
                'أضف مقدمة وخلاصة ختامية وصفحة بيانات الجهات المسئولة وإخلاء المسئولية، وحتى توقيعين بخط اليد '
                '(المُعِدّ والمُستلِم) مباشرة على الشاشة.')},
        {'icon': 'language', 't': L('English & Arabic (full RTL)', 'العربية والإنجليزية بالكامل'),
         'p': L('Complete English and Arabic right-to-left interface. The report follows the '
                'app\'s language: switch the app to English or Arabic before you share, and the headings and '
                'labels follow. What you type stays as you wrote it.',
                'واجهة عربية كاملة من اليمين إلى اليسار وإنجليزية كاملة. يصدر التقرير بلغة التطبيق: بدّل لغة '
                'التطبيق قبل المشاركة لتصدر العناوين والتسميات بالعربية أو الإنجليزية، ويبقى ما كتبته كما هو.')},
        {'icon': 'save', 't': L('Auto-save & 30-day recovery', 'حفظ تلقائي واستعادة خلال 30 يوماً'),
         'p': L('Projects and issues save automatically as you work and reopen where you left off, even if '
                'the phone closes the app. Deleted projects wait 30 days in Recently deleted.',
                'تُحفظ مشاريعك وملاحظاتك تلقائياً أثناء عملك ويعود التطبيق من حيث توقفت حتى لو أغلقه النظام. '
                'وتبقى المشاريع المحذوفة 30 يوماً في المحذوفة مؤخراً.')},
        {'icon': 'lock', 't': L('Private & offline by design', 'الخصوصية والعمل دون إنترنت'),
         'p': L('Works completely offline with no account, no ads and no tracking. Your projects stay on your '
                'device, and photo location metadata (EXIF) is removed from PDF reports and CSV photo ZIPs.',
                'يعمل دون اتصال بالكامل بلا حساب ولا إعلانات ولا تتبع. تبقى مشاريعك على جهازك، وتُحذف بيانات '
                'الموقع (EXIF) من الصور في تقارير PDF وملف ZIP لصور CSV.')},
        {'icon': 'archive', 't': L('One-file backup & CSV export', 'نسخ احتياطي بملف واحد وتصدير CSV'),
         'p': L('Back up one project or all projects (with photos, mark-up, signatures and branding) to a single '
                '.keyday file and restore it on your next phone — or export CSV + photos ZIP for Excel, Numbers or '
                'Google Sheets.',
                'انسخ مشروعاً واحداً أو كل مشاريعك (بالصور والعلامات والتواقيع وبيانات الشركة) في ملف ‎.keyday واحد '
                'واستعدها على هاتفك الجديد، أو صدّر ملف CSV مع ZIP للصور لبرامج الجداول.')},
    ],
}

REPORTS = {
    'kicker': L('Reports', 'التقارير'),
    'h2': L('Branded reports ready to hand over', 'تقارير احترافية جاهزة للتسليم'),
    'lead': L('Your company logo, contact details and property cover photo up front, followed by an introduction, '
              'every numbered item with marked-up and Before & After photos, a responsible parties page, '
              'disclaimer and dual handwritten sign-offs.',
              'شعار شركتك وبيانات التواصل وصورة غلاف العقار في المقدمة، يليها تمهيد وكل ملاحظة مرقّمة بصورها '
              'المعلَّمة وصور قبل وبعد، ثم صفحة الجهات المسئولة وإخلاء المسئولية وتوقيعان بخط اليد.'),
    'points': [
        L('Choose Classic or Formal look, Standard (phone-friendly) or Compact layout, and Letter or A4 paper',
          'اختر المظهر الكلاسيكي أو الرسمي، وتخطيطاً قياسياً للهاتف أو مختصراً للطباعة، ومقاس Letter أو A4'),
        L('Filter by All or Open only, by assignee or by tag, and group by person',
          'أصدِر التقرير لكل الملاحظات أو المفتوحة فقط، لجهة مسئولة واحدة أو لوسم واحد، مع الترتيب حسب المسئول'),
        L('Turn each section on or off: cover photo, introduction, closing summary, responsible parties, '
          'disclaimer and two handwritten sign-offs',
          'أظهر كل قسم أو أخفِه: صورة الغلاف والمقدمة والخلاصة الختامية والجهات المسئولة وإخلاء المسئولية '
          'وتوقيعين بخط اليد'),
        L('Photo date and time printed with each shot — with hidden GPS location (EXIF) stripped automatically',
          'تاريخ التقاط كل صورة ووقته مطبوعان معها، مع إزالة بيانات الموقع الجغرافي (EXIF) تلقائياً'),
    ],
    'download': L('Download the sample report', 'حمّل نموذج التقرير'),
    'note': L('Generated in Keyday 1.0 (Formal style) from a demo walkthrough. Address, client and company are '
              'fictional.',
              'أُنشئ في Keyday 1.0 (المظهر الرسمي) من جولة فحص تجريبية. العنوان والعميل والشركة أسماء افتراضية.'),
    'cover_alt': L('Formal Keyday PDF report cover showing company logo banner, property photo, report title, '
                   'item count and project metadata',
                   'غلاف تقرير Keyday الرسمي بصيغة PDF مع شعار الشركة وصورة العقار وعنوان المشروع وعدد الملاحظات '
                   'وبيانات التقرير'),
    'summary_alt': L('Keyday PDF report page showing the introduction and Issue 1 with priority, assignee, due date, '
                     'tags and marked-up crack photo',
                     'صفحة من تقرير Keyday بصيغة PDF تعرض المقدمة والملاحظة الأولى مع الأولوية والجهة المسئولة '
                     'وموعد الإصلاح والوسوم وصورة الشرخ المعلَّمة'),
}

RELIABLE = {
    'kicker': L('Reliability', 'الموثوقية'),
    'h2': L('Built so your site work survives', 'مصمَّم ليحفظ عملك في الموقع'),
    'items': [
        L('Your work saves automatically, even if the phone closes the app.',
          'يُحفظ عملك تلقائياً حتى لو أغلق الهاتف التطبيق فجأة.'),
        L('Your mark-up stays exactly where you drew it, while originals stay unchanged.',
          'تبقى العلامات على الصورة حيث رسمتها تماماً، وتبقى صورك الأصلية دون تغيير.'),
        L('One-file backups preserve every photo, mark-up, signature and brand setting.',
          'تحفظ ملفات النسخ الاحتياطي كل صورة وعلامة وتوقيع وإعداد لشركتك في ملف واحد.'),
    ],
}

WHO = {
    'h2': L('Made for the people who walk the site', 'صُمّم لمن يعمل على أرض الموقع'),
    'p': L('Home and building inspectors, snagging surveyors, site superintendents, engineers, property and strata '
           'managers, builders, contractors and new-home buyers: anyone doing final walkthroughs, punch lists, '
           'handovers, warranty checks or re-inspections.',
           'مفتشو المباني، ومهندسو الاستلام والفحص، ومشرفو المواقع، ومديرو العقارات والمجمعات، وشركات البناء '
           'والمقاولون، وملاك الشقق والفلل الجديدة: كل من يفحص عيوب التشطيب أو يسلّم عقاراً أو يعيد فحصه.'),
}

PRICING = {
    'kicker': L('Pricing', 'السعر'),
    'h2': L('One price. Everything included.', 'سعر واحد. كل شيء مشمول.'),
    'name': S(L('Keyday for Android', 'Keyday لأندرويد'),
              L('Keyday for iPhone & Android', 'Keyday للآيفون وأندرويد')),
    'price': L('US$11.99', '11.99 دولار أمريكي'),
    'unit': L('one-time purchase', 'شراء لمرة واحدة'),
    'local': S(L('Google Play shows the price in your local currency.',
                 'يعرض Google Play السعر بعملتك المحلية.'),
               L('The App Store and Google Play show the price in your local currency.',
                 'يعرض App Store وGoogle Play السعر بعملتك المحلية.')),
    'list': [L('Every feature in the app', 'كل ميزات التطبيق'),
             L('No account and no ads', 'بلا حساب وبلا إعلانات'),
             L('Works fully offline', 'يعمل دون اتصال بالكامل'),
             L('Branded PDFs with your logo & cover photo', 'تقارير PDF بشعار شركتك وصورة الغلاف')],
    'line': L('Pay once. Everything in the app is included.', 'ادفع مرة واحدة. كل ما في التطبيق مشمول.'),
}

FAQ = {
    'kicker': L('FAQ', 'الأسئلة الشائعة'),
    'h2': L('Questions, answered', 'أسئلة وإجابات'),
    'items': [
        (L('How much does Keyday cost?', 'كم سعر Keyday؟'),
         S(L('US$11.99, paid once on Google Play, which shows the price in your local currency. That one purchase '
             'includes every feature in the app.',
             '11.99 دولار أمريكي تدفعها مرة واحدة على Google Play، الذي يعرض السعر بعملتك المحلية. وهذا الشراء '
             'الواحد يشمل كل ميزات التطبيق.'),
           L('US$11.99, paid once on the App Store (iPhone) or Google Play (Android), which shows the price in your '
             'local currency. That one purchase includes every feature in the app.',
             '11.99 دولار أمريكي تدفعها مرة واحدة على App Store (آيفون) أو Google Play (أندرويد)، ويعرض المتجر '
             'السعر بعملتك المحلية. وهذا الشراء الواحد يشمل كل ميزات التطبيق.'))),
        (L('Is Keyday available on both iPhone and Android?', 'هل يتوفر Keyday على آيفون وأندرويد؟'),
         S(L('Keyday is available now for Android on Google Play. The iPhone version is coming soon. Email '
             '<a href="mailto:{email}">{email}</a> and we will tell you when it is on the App Store.',
             'Keyday متاح الآن لأندرويد على Google Play، ونسخة الآيفون قادمة قريباً. راسلنا على '
             '<a href="mailto:{email}">{email}</a> لنخبرك عند صدورها على App Store.'),
           L('Yes. Keyday is on the App Store for iPhone (iOS 16 or later) and on Google Play for Android, with the '
             'same features and the same branded PDF reports.',
             'نعم. Keyday متاح على App Store للآيفون (iOS 16 أو أحدث) وعلى Google Play لأندرويد، بالميزات نفسها '
             'وتقارير PDF الاحترافية نفسها.'))),
        (L('Does it work without internet?', 'هل يعمل دون إنترنت؟'),
         L('Yes. Keyday needs no connection at all: capture, mark-up, PDF reports, CSV exports and backups all '
           'work offline. To email or message a report, your email or messaging app uses its usual connection.',
           'نعم. لا يحتاج Keyday إلى أي اتصال: التسجيل وتوضيح الصور وتقارير PDF وتصدير CSV والنسخ الاحتياطي كلها '
           'تعمل دون إنترنت. ولإرسال التقرير، يستخدم تطبيق البريد أو المراسلة اتصاله المعتاد.')),
        (L('Do I need an account?', 'هل أحتاج إلى حساب؟'),
         L('No. There is no sign-up and no login. You never give us your name or email to use Keyday.',
           'لا. لا يوجد تسجيل ولا تسجيل دخول، ولا تعطينا اسمك أو بريدك لكي تستخدم Keyday.')),
        (L('Where are my projects stored?', 'أين تُحفظ مشاريعي؟'),
         L('Only on your device. Keyday has no cloud server, so keep a backup: Settings > Backup saves one project '
           'or all projects to a single .keyday file you can keep in iCloud Drive, Google Drive, email or on a '
           'computer.',
           'على جهازك فقط. لا يستخدم Keyday أي خادم سحابي، لذا احتفظ بنسخة احتياطية: من الإعدادات > النسخ '
           'الاحتياطي تحفظ مشروعاً أو كل المشاريع في ملف ‎.keyday واحد يمكنك حفظه في iCloud Drive أو Google Drive '
           'أو إرساله إلى بريدك أو نسخه إلى حاسوب.')),
        (L('How do I move to a new phone?', 'كيف أنتقل إلى هاتف جديد؟'),
         S(L('Back up all projects to one .keyday file on your old phone, install Keyday on the new phone, and '
             'restore from Settings > Backup. With the same Google account you do not pay again.',
             'احفظ كل المشاريع في ملف ‎.keyday واحد على هاتفك القديم، ثم ثبّت Keyday على الهاتف الجديد واستعد '
             'الملف من الإعدادات > النسخ الاحتياطي. ومع حساب Google نفسه لا تدفع مرة أخرى.'),
           L('Back up all projects to one .keyday file on your old phone, install Keyday on the new phone, and '
             'restore from Settings > Backup. With the same Apple Account on iPhone, or the same Google account on '
             'Android, you do not pay again. The App Store and Google Play are separate stores, so changing from one '
             'to the other means a new purchase.',
             'احفظ كل المشاريع في ملف ‎.keyday واحد على هاتفك القديم، ثم ثبّت Keyday على الهاتف الجديد واستعد '
             'الملف من الإعدادات > النسخ الاحتياطي. ومع حساب Apple نفسه على آيفون أو حساب Google نفسه على أندرويد '
             'لا تدفع مرة أخرى. وApp Store وGoogle Play متجران منفصلان، فالانتقال من أحدهما إلى الآخر يحتاج إلى '
             'شراء جديد.'))),
        (L('Can I add my company logo and sign-offs?', 'هل يمكنني إضافة شعار شركتي والتواقيع؟'),
         L('Yes. Add your company name, logo and contact details once in Settings, pick Classic or Formal report '
           'style, add a cover photo per project, and capture up to two handwritten sign-offs on screen.',
           'نعم. أضف اسم شركتك وشعارها وبيانات التواصل مرة واحدة في الإعدادات، واختر المظهر الكلاسيكي أو الرسمي، '
           'وأضف صورة غلاف لكل مشروع، وسجّل حتى توقيعين بخط اليد مباشرة على الشاشة.')),
        (L('Which paper sizes can I use?', 'ما مقاسات الورق المتاحة؟'),
         L('Letter and A4. Keyday picks the one your region uses, and you can change it in Settings.',
           'Letter وA4. يختار Keyday المقاس المعتمد في منطقتك، ويمكنك تغييره من الإعدادات.')),
        (L('Can I open my data in Excel or Numbers?', 'هل يمكنني فتح بياناتي في Excel أو Numbers؟'),
         L('Yes. Export a CSV file with a ZIP of the photos (with EXIF location stripped), ready for Excel, '
           'Numbers or Google Sheets.',
           'نعم. صدّر ملف CSV مع ملف ZIP للصور (بعد إزالة بيانات الموقع EXIF)، جاهزاً لبرامج Excel وNumbers '
           'وGoogle Sheets.')),
        (L('Which languages does Keyday support?', 'ما اللغات المتاحة؟'),
         L('The app is in English and Arabic, with a full right-to-left layout. Reports come out in '
           'the app\'s language, so switch the app\'s language in Settings to deliver a report in the other one.',
           'التطبيق بالعربية والإنجليزية بواجهة كاملة من اليمين إلى اليسار. ويصدر التقرير بلغة التطبيق، فإذا أردت '
           'تسليمه باللغة الأخرى فبدّل لغة التطبيق من الإعدادات.')),
        (L('Who handles refunds?', 'من يتولى استرداد المبلغ؟'),
         S(L('Google Play handles every payment and refund under '
             '<a href="{refund_url}">Google Play\'s refund policy</a>.',
             'يتولى Google Play كل المدفوعات وطلبات الاسترداد وفق '
             '<a href="{refund_url}">سياسة الاسترداد في Google Play</a>.'),
           L('On iPhone, Apple handles every payment and refund under '
             '<a href="{apple_refund_url}">Apple\'s refund policy</a>. On Android, Google Play handles payments and '
             'refunds under <a href="{refund_url}">Google Play\'s refund policy</a>.',
             'على آيفون، تتولى Apple كل المدفوعات وطلبات الاسترداد وفق '
             '<a href="{apple_refund_url}">سياسة الاسترداد في Apple</a>. وعلى أندرويد، يتولى Google Play '
             'المدفوعات والاسترداد وفق <a href="{refund_url}">سياسة الاسترداد في Google Play</a>.'))),
        (L('How do I contact support?', 'كيف أتواصل مع الدعم؟'),
         L('Email <a href="mailto:{email}">{email}</a>.', 'راسلنا على <a href="mailto:{email}">{email}</a>.')),
    ],
}

FINAL = {
    'h2': L('Your next walkthrough, finished on site.', 'جولة الفحص القادمة، تنتهي في الموقع.'),
    'p': L('Pay once. Everything in the app is included. No account needed. Your projects stay on your phone.',
           'ادفع مرة واحدة. كل ما في التطبيق مشمول. بلا حساب، وتبقى مشاريعك على هاتفك.'),
}

# Shown only until Keyday is on the App Store: one email, for iPhone users.
IPHONE = {
    'note': L('iPhone: coming soon.', 'نسخة الآيفون قريباً.'),
    'note_link': L('Email me when it is out', 'أخبروني عند صدورها'),
    'kicker': L('iPhone', 'آيفون'),
    'h2': L('On iPhone? Keyday is coming soon.', 'تستخدم آيفون؟ Keyday قادم قريباً.'),
    'p': L('Email us and we will tell you when Keyday is on the App Store.',
           'راسلنا لنخبرك عند صدور Keyday على App Store.'),
    'cta': L('Email me when it is out', 'أخبروني عند صدوره'),
    'direct': L('Or write to', 'أو اكتب إلى'),
    'fine': L('We send that one email and no newsletter.', 'نرسل هذه الرسالة وحدها، ولا نرسل نشرة بريدية.'),
    'privacy': L('How we use your email', 'كيف نستخدم بريدك'),
    'subject': L('Tell me when Keyday for iPhone is out', 'أخبروني عند صدور Keyday للآيفون'),
    'body': L('Hi Keyday team,\n\nPlease tell me when Keyday is on the App Store.\n',
              'مرحباً فريق Keyday،\n\nأرجو إخباري عند صدور Keyday على App Store.\n'),
}

# /snagging-checklist/: a free guide for new-home buyers and inspectors (UK "snagging", US "punch list").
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
    'app_p': S(L('Keyday is a snagging and punch list app for Android. Organize properties in folders, '
                 'tag snags by room or trade, assign contractors and due dates, and turn your walkthrough into a '
                 'branded PDF report.',
                 'Keyday تطبيق لأندرويد لتسجيل ملاحظات الفحص. نظّم مشاريعك في مجلدات، ووسم الملاحظات حسب '
                 'الغرفة أو التخصص، وحدّد الجهة المسئولة وموعد الإصلاح، ثم حوّل جولتك إلى تقرير PDF احترافي.'),
                 L('Keyday is a snagging and punch list app for iPhone and Android. Organize properties in folders, '
                 'tag snags by room or trade, assign contractors and due dates, and turn your walkthrough into a '
                 'branded PDF report.',
                 'Keyday تطبيق للآيفون وأندرويد لتسجيل ملاحظات الفحص. نظّم مشاريعك في مجلدات، ووسم الملاحظات حسب '
                 'الغرفة أو التخصص، وحدّد الجهة المسئولة وموعد الإصلاح، ثم حوّل جولتك إلى تقرير PDF احترافي.')),
    'app_points': [
        L('Log snags with several photos each, or import many photos from your photo library at once.',
          'سجّل الملاحظات بعدة صور لكل منها، أو أضف عدة صور من مكتبة الصور دفعة واحدة.'),
        L('Mark up defects with arrows, shapes, text, blur and rotation — your originals never change.',
          'وضّح العيوب بالأسهم والأشكال والكتابة والتمويه والتدوير، ولا تتغير صورك الأصلية أبداً.'),
        L('Share a Classic or Formal PDF report with your cover photo, timestamps and handwritten sign-offs.',
          'شارك تقرير PDF بالمظهر الكلاسيكي أو الرسمي مع صورة الغلاف وتوقيت الصور وتوقيعين بخط اليد.'),
        L('After repairs, tag Before & After photos side by side and send a clean re-inspection report.',
          'بعد الإصلاح، اعرض صور قبل وبعد متجاورة وأرسل تقرير إعادة فحص واضح.'),
        L('Works completely offline, with no account.', 'يعمل دون اتصال بالكامل، وبلا حساب.'),
    ],
    'price': L('US$11.99, one-time purchase. Everything in the app is included.',
               '11.99 دولار أمريكي تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
    'sample': L('See a sample report', 'اطّلع على نموذج تقرير'),
    'note': L('This checklist is general guidance, not a professional survey. For a full inspection, hire a '
              'qualified snagging inspector.',
              'هذه القائمة إرشادات عامة، وليست فحصاً مهنياً. وللفحص الكامل، استعن بمهندس فحص مؤهل.'),
    'see_also': L('Buying in the US or Australia? See the <a href="{url}">punch list for the final walkthrough</a>.',
                  'تشتري في الولايات المتحدة أو أستراليا؟ اطّلع على <a href="{url}">قائمة الجولة النهائية قبل '
                  'الاستلام</a>.'),
}

# /punch-list/: free guide in US/AU terminology ("punch list", "final walkthrough", "PCI").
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
    'app_p': S(L('Keyday is a punch list and defect inspection app for Android. Organize properties in '
                 'folders, tag items by room or trade, assign who fixes each issue, and share a branded PDF report '
                 'right from site.',
                 'Keyday تطبيق لأندرويد لقوائم الملاحظات وفحص العيوب. نظّم مشاريعك في مجلدات، ووسم '
                 'الملاحظات حسب الغرفة أو التخصص، وحدّد الجهة المسئولة، وشارك تقرير PDF احترافي مباشرة من الموقع.'),
                 L('Keyday is a punch list and defect inspection app for iPhone and Android. Organize properties in '
                 'folders, tag items by room or trade, assign who fixes each issue, and share a branded PDF report '
                 'right from site.',
                 'Keyday تطبيق للآيفون وأندرويد لقوائم الملاحظات وفحص العيوب. نظّم مشاريعك في مجلدات، ووسم '
                 'الملاحظات حسب الغرفة أو التخصص، وحدّد الجهة المسئولة، وشارك تقرير PDF احترافي مباشرة من الموقع.')),
    'app_points': [
        L('Log punch items with several photos each, or import many photos from your photo library at once.',
          'سجّل الملاحظات بعدة صور لكل منها، أو أضف عدة صور من مكتبة الصور دفعة واحدة.'),
        L('Point at defects with arrows, shapes, text, blur and rotation — your originals never change.',
          'وضّح العيوب بالأسهم والأشكال والكتابة والتمويه والتدوير، ولا تتغير صورك الأصلية أبداً.'),
        L('Share a Classic or Formal PDF report on Letter or A4, with cover photo, timestamps and sign-offs.',
          'شارك تقرير PDF بالمظهر الكلاسيكي أو الرسمي بمقاس Letter أو A4، مع صورة الغلاف وتوقيت الصور والتواقيع.'),
        L('Customize report wording: punch item, snag, defect, observation, or your own.',
          'خصّص مصطلح البنود في التقرير: ملاحظة، عيب، بند، أو مصطلحك الخاص.'),
        L('Tag Before & After photos side by side to document completed repairs.',
          'ميّز صور قبل وبعد لعرض الإصلاحات المكتملة جنباً إلى جنب.'),
        L('Works completely offline, with no account.', 'يعمل دون اتصال بالكامل، وبلا حساب.'),
    ],
    'price': L('US$11.99, one-time purchase. Everything in the app is included.',
               '11.99 دولار أمريكي تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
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
        L('Your phone model and iOS or Android version.',
          'طراز هاتفك وإصدار iOS أو أندرويد.'),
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
    'refund': S(L('Google Play handles payments and refunds under '
                  '<a href="{refund_url}">Google Play\'s refund policy</a>.',
                  'يتولى Google Play المدفوعات والاسترداد وفق '
                  '<a href="{refund_url}">سياسة الاسترداد في Google Play</a>.'),
                L('On iPhone, Apple handles payments and refunds under '
                  '<a href="{apple_refund_url}">Apple\'s refund policy</a>. On Android, Google Play handles payments '
                  'and refunds under <a href="{refund_url}">Google Play\'s refund policy</a>.',
                  'على آيفون، تتولى Apple المدفوعات والاسترداد وفق '
                  '<a href="{apple_refund_url}">سياسة الاسترداد في Apple</a>. وعلى أندرويد، يتولى Google Play '
                  'المدفوعات والاسترداد وفق <a href="{refund_url}">سياسة الاسترداد في Google Play</a>.')),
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

# /site-audit-pro-alternative/: an honest comparison with the best-known app in the field. Every Site Audit Pro fact
# comes from its own pricing page and App Store listing (COMPARE['sources']). Read both again, and change 'checked',
# whenever this page is edited; never add a claim about what Site Audit Pro lacks that those pages do not show.
COMPARE = {
    'eyebrow': L('App comparison', 'مقارنة بين تطبيقين'),
    'h1': L('Looking for a Site Audit Pro alternative?', 'تبحث عن بديل لتطبيق Site Audit Pro؟'),
    'lead': L('Both apps turn site photos into a PDF report. The main difference is what the one-time price covers: '
              'Keyday includes several photos per issue, folders, due dates and marking issues as completed. '
              'Site Audit Pro puts those four in its Cloud subscription.',
              'كلا التطبيقين يحوّل صور الموقع إلى تقرير PDF. والفرق الأساسي هو ما يشمله السعر المدفوع مرة واحدة: '
              'يشمل Keyday عدة صور لكل ملاحظة والمجلدات ومواعيد الإصلاح وتحديد الملاحظات المكتملة، أما Site Audit Pro '
              'فيضع هذه الأربعة في خدمته السحابية المدفوعة شهرياً أو سنوياً.'),
    'maker': L('We make Keyday, so check our comparison against the sources below.',
               'نحن من طوّر Keyday، لذا راجع مقارنتنا على المصادر المذكورة أدناه.'),
    'table_h2': L('Side by side', 'المقارنة بنداً بنداً'),
    'col': L('What you get', 'البند'),
    'rows': [
        (L('Price', 'السعر'),
         L('US$11.99, paid once', '11.99 دولار تدفعها مرة واحدة'),
         L('US$12.90, paid once. Cloud is optional: US$7.49 a month or US$64.99 a year',
           '12.90 دولار تدفعها مرة واحدة. والخدمة السحابية اختيارية: 7.49 دولار شهرياً أو 64.99 دولار سنوياً')),
        (L('Several photos on one issue', 'عدة صور في الملاحظة الواحدة'), L('Included', 'مشمول'),
         L('With Cloud', 'مع الخدمة السحابية')),
        (L('Folders for projects', 'مجلدات للمشاريع'), L('Included', 'مشمول'),
         L('With Cloud', 'مع الخدمة السحابية')),
        (L('Due dates on issues', 'موعد إصلاح لكل ملاحظة'), L('Included', 'مشمول'),
         L('With Cloud', 'مع الخدمة السحابية')),
        (L('Mark issues as completed', 'تحديد الملاحظات المكتملة'), L('Included', 'مشمول'),
         L('With Cloud', 'مع الخدمة السحابية')),
        (L('Photo mark-up and signatures', 'توضيح الصور والتوقيعات'), L('Included', 'مشمول'),
         L('Included', 'مشمول')),
        (L('Work offline', 'العمل دون اتصال'), L('Included', 'مشمول'), L('Included', 'مشمول')),
        (L('Sync between devices and a web version', 'المزامنة بين الأجهزة ونسخة الويب'),
         L('Not available. You move projects with a backup file', 'غير متاحة، وتنقل مشاريعك بملف نسخ احتياطي'),
         L('With Cloud', 'مع الخدمة السحابية')),
        (L('App languages', 'لغات التطبيق'),
         L('English and Arabic (right to left)', 'العربية (من اليمين إلى اليسار) والإنجليزية'),
         L('English', 'الإنجليزية')),
        (L('Devices', 'الأجهزة'), L('iPhone and Android phones', 'آيفون وهواتف أندرويد'),
         L('iPhone, iPad and Android', 'آيفون وآيباد وأندرويد')),
    ],
    'keyday_h2': L('Keyday is a good fit if', 'يناسبك Keyday إذا كنت'),
    'keyday': [
        L('You work alone or send your reports as PDFs, and one phone holds your inspections.',
          'تعمل وحدك أو ترسل تقاريرك بصيغة PDF، ويكفيك هاتف واحد لكل جولات الفحص.'),
        L('You want folders, due dates and several photos per issue in the one-time price.',
          'تريد المجلدات ومواعيد الإصلاح وعدة صور لكل ملاحظة ضمن السعر المدفوع مرة واحدة.'),
        L('You go back to check repairs: Before & After photos sit side by side in the report.',
          'تعود للتأكد من الإصلاحات: تظهر صور «قبل» و«بعد» متجاورة في التقرير.'),
        L('You or your clients work in Arabic.', 'تعمل أنت أو عملاؤك باللغة العربية.'),
    ],
    'sap_h2': L('Site Audit Pro is the better pick if', 'يناسبك Site Audit Pro أكثر إذا كنت'),
    'sap': [
        L('You need projects synced between devices, or a web version to work from your computer.',
          'تحتاج إلى مزامنة المشاريع بين أجهزتك، أو إلى نسخة ويب تعمل عليها من الحاسوب.'),
        L('You inspect on an iPad. Keyday is made for phones.', 'تفحص باستخدام آيباد، فتطبيق Keyday مصمّم للهواتف.'),
        L('You want an app with a long record and thousands of ratings. Keyday came out in December 2026.',
          'تريد تطبيقاً له تاريخ طويل وآلاف التقييمات، فقد صدر Keyday في ديسمبر 2026.'),
    ],
    'switch_h2': L('Moving from Site Audit Pro', 'الانتقال من Site Audit Pro'),
    'switch': [
        L('Keyday does not import Site Audit Pro projects. Finish the open ones where they are, and keep their PDF '
          'reports.',
          'لا يستورد Keyday مشاريع Site Audit Pro. أكمل المشاريع المفتوحة في مكانها، واحتفظ بتقاريرها بصيغة PDF.'),
        L('Read the sample report first, to see whether this is the report you want to send.',
          'اطّلع على نموذج التقرير أولاً، لترى هل هو التقرير الذي تريد إرساله.'),
        L('Start your next inspection in Keyday. Add your logo and contact details once, and every report uses them.',
          'ابدأ جولة الفحص التالية في Keyday. أضف شعارك وبيانات التواصل مرة واحدة، فتظهر في كل تقاريرك.'),
    ],
    'app_kicker': L('Get Keyday', 'حمّل Keyday'),
    'app_h2': L('See the report before you buy', 'شاهد التقرير قبل أن تشتري'),
    'app_p': L('The sample is a real PDF made in Keyday: cover, marked-up photos, Before & After, and sign-offs.',
               'النموذج ملف PDF حقيقي أُنشئ في Keyday: غلاف وصور موضّحة وصور قبل وبعد وتوقيعات.'),
    'price': L('US$11.99, one-time purchase. Everything in the app is included.',
               '11.99 دولار أمريكي تدفعها مرة واحدة، وكل ما في التطبيق مشمول.'),
    'sample': L('See a sample report', 'اطّلع على نموذج تقرير'),
    'sources_h2': L('Sources', 'المصادر'),
    'checked': L('Checked in December 2026. Prices are for the United States, and features and prices can change:',
                 'رُوجعت في ديسمبر 2026. الأسعار للولايات المتحدة، وقد تتغير الميزات والأسعار:'),
    'sources': [
        (L('Site Audit Pro pricing and plans', 'أسعار Site Audit Pro وخططه'), 'https://siteauditpro.com/pricing'),
        (L('Site Audit Pro on the App Store', 'Site Audit Pro على App Store'),
         'https://apps.apple.com/us/app/site-audit-pro/id430234732'),
    ],
    'tm': L('Site Audit Pro is a product of Veam Studios Ltd. Its name is used here only to compare the two apps. '
            'Keyday is not connected with or endorsed by Veam Studios. See something out of date? Write to us and we '
            'will correct it:',
            'Site Audit Pro من منتجات Veam Studios Ltd، ويُذكر اسمه هنا للمقارنة بين التطبيقين فقط. ولا صلة بين Keyday '
            'وVeam Studios، ولم تعتمد هذه المقارنة. وجدت معلومة قديمة؟ راسلنا لنصحّحها:'),
}

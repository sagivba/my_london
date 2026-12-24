---
draft: true
title: "לונדון | דוח השלמת ראיות Q1"
collected: "2026-12-24"
---

> דוח חיצוני שהתקבל לבדיקה בלבד. 51 מזהים; שבע הצעות supported ו-44 partial. רק שלושה מזהים נבדקו מחדש מול ארבעה עמודים. אין אישור Q1; הדוחות הקודמים נשמרו.

# Q1-LONDON-EVIDENCE-REVIEW

- תאריך בדיקה: 2026-12-24 (Asia/Jerusalem)
- קלט: London-Q1-Evidence-Pack.md (קובץ Markdown מאוחד), SHA256 של הקובץ: `6c35b91d5bda476313fcb5088578e3ee1015117846e6060687f71067356f59d7`
- מניפסט: repo sagivba/my_london, source_commit `3933f0f6965dc4f5a7740622e02bd5bd75c75cc4`; sha256 של 04_CANDIDATES.json: `be4be6311b6ba5d3256b30490f5197338e8d7df3d66b824019183dbdefcf7d53`
- ספירה: 51 מזהים (0001–0052 ללא 0027), כל מזהה פעם אחת; מזהים 0019/0020, 0005/0006, 0016/0017, 0049/0051, 0040/0052 נשארו נפרדים.

## תקציר ושיטה
- כל 51 הרשומות נקראו מתוך חבילת הראיות ונשמרו כפי שדווחו בעשרת דוחות Q1-VISIT-LONDON-01..10 ובדוח ההמשך של 0048. הטקסט הארוך קוצר ל-900 תווים לשדה; המלא נמצא בדוחות.
- **נפתחו בפועל בבדיקה זו (24.12.2026) רק ארבעה עמודים:** Historic England 1002036 (מצפה גריניץ'), Historic England 1426345 (הספרייה הבריטית), Historic England 1217742 (הול אלברט המלכותי) ועמוד הסגירות של RMG. כל מקור אחר מסומן "נפתח: לא" ונשען על דיווח הדוח בלבד, ללא אימות עצמאי.
- המרות חדשות (EPSG:27700→EPSG:4326, pyproj 3.7.1, פעולה "OSGB36 to WGS 84" דיוק מוצהר 2 מ', ללא גריד OSTN15): 0023, 0033, 0048. בבדיקת שפיות, ההמרה שלי שחזרה בדיוק את ששת הערכים שבדוח 01 (0001–0005) ל-6 ספרות.
- לא נעשה חיפוש חוזר של שעות, מחירים והזמנות; הם נשמרו מהדוחות. הנתונים התפעוליים הם מצב ל-24.12.2026 ולא התחייבות לעתיד.
- אין כאן אישור Q1 רשמי; הסטטוסים הם הצעה בלבד.


## PLACE-0001 | מגדל לונדון | Tower of London
- שם בעברית ובאנגלית: מגדל לונדון | Tower of London
- זהות/סיווג: Tower of London — אתר מורשת עולמית של UNESCO המתואר על ידי המפעיל כ"castle", ומנוהל על ידי Historic Royal Palaces (עמותה רשומה, מס' 1068852). רשומת Historic England מזהה אותו כאנדרטה מתוזמנת (Scheduled Monument) מס' 1002061, "טירת מגדל ומאוחר יותר טירת מתחם". ([HRP – Visit us](https://www.hrp.org.uk/tower-of-london/visit/), תאריך גישה 2026-12-24, סעיף "Visit essentials"; [Historic England 1002061](https://historicengland.org.uk/listing/the-list/list-entry/1002061), תאריך גישה 2026-12-24, סעיף "Overview")
- שמות חלופיים: null — לא נמצא שם חלופי רשמי במקורות שנפתחו. השם הרשמי ברשומת התכנון הוא "Tower of London" בלבד.
- אזור: London Borough of Tower Hamlets, Greater London. מקור: Historic England מפרט `District: Tower Hamlets (London Borough)`, `Parish: Non Civil Parish`. שימו לב: זה **אינו** רובע הסיטי של לונדון, למרות המיקוד EC3N. ([Historic England 1002061](https://historicengland.org.uk/listing/the-list/list-entry/1002061), תאריך גישה 2026-12-24, סעיף "Location")
- כתובת: Tower of London, London, EC3N 4AB — כפי שמפרסם המפעיל בעמוד הביקור. זו הכתובת שהמפעיל נותן לקהל; לא צוין בה שער כניסה מסוים. ([HRP – Visit us](https://www.hrp.org.uk/tower-of-london/visit/), תאריך גישה 2026-12-24, סעיף "Getting here")
- אתר רשמי: https://www.hrp.org.uk/tower-of-london/visit/
- lat: 51.508278
- lon: -0.076516
- point_type: location
- דיוק/מגבלה: נקודת מבנה/אתר. הנקודה היא המרה של ה-NGR הרשמי של האנדרטה המתוזמנת, TQ 33585 80570, לדיוק מוצהר ±2 מ' (פעולת EPSG ללא גריד OSTN15). זו **אינה** נקודת כניסה: גבולות האנדרטה כוללים את כל המתחם, והנקודה מייצגת את האתר ולא שער. כניסת קהל: **לא מאומתת**.
- מקור נקודתי: Historic England, רשומת אנדרטה מתוזמנת 1002061, שדה National Grid Reference TQ 33585 80570; המרה ל-WGS84 כמפורט בהערה מתודולוגית 2. ([Historic England 1002061](https://historicengland.org.uk/listing/the-list/list-entry/1002061), תאריך גישה 2026-12-24, סעיף "Location")
- מצב ביקור: פתוח לקהל, בכפוף ללוח השעות המשתנה ולתעריף. המפעיל מפרסם "Explore London's iconic castle" ומכירת כרטיסים. עם זאת, בעמוד שעות הפתיחה מופיעים ימי סגירה מלאים סביב חג המולד (24–26 בדצמבר 2026). ([HRP – Visit us](https://www.hrp.org.uk/tower-of-london/visit/), תאריך גישה 2026-12-24; [HRP – Opening and closing times](https://www.hrp.org.uk/tower-of-london/visit/opening-times/), תאריך גישה 2026-12-24, סעיף "Week commencing – 21 December")
- שעות: שעות משתנות לפי יום; דוגמה משבוע 21 בדצמבר 2026 כפי שמפורסם: יום שני 21 בחודש 10:00–16:30; שלישי 22 09:00–16:30; רביעי 23 09:00–16:30; חמישי 24 סגור; שישי 25 סגור; שבת 26 סגור; ראשון 27 09:00–16:30. שעת הכניסה האחרונה המוצהרת בבלוק התאריכים: 15:30; סיור אחרון של Yeoman Warder (כלול בכרטיס): 14:30. ([HRP – Opening and closing times](https://www.hrp.org.uk/tower-of-london/visit/opening-times/), תאריך גישה 2026-12-24, סעיף "Week commencing – 21 December")
- חריגים: (א) סגירה ב-24, 25 ו-26 בדצמבר 2026. (ב) פתיחה מאוחרת בימי שני (10:00) לעומת 09:00 בשאר הימים — לפי אותה טבלה. (ג) ה-Wharf פתוח 07:00–19:00 אלא אם צוין אחרת, וביום 31 בדצמבר 2026 ייסגר ב-17:00. (ד) מטחי ירי תותחים (gun salutes) ב-13:00 מחייבים סגירת Wharf שעה לפני, וסיור Yeoman Warder בשעה 13:00 מבוטל; הסיורים מתחדשים ב-13:30. (ה) Chapel Royal of St Peter ad Vincula עשוי להיסגר בספונטניות כיוון שהוא קפלה קהילתית פעילה. ([HRP – Opening and closing times](https://www.hrp.org.uk/tower-of-london/visit/opening-times/), תאריך גישה 2026-12-24, סעיפים "Chapel Royal", "Wharf opening times", "Gun salutes", "Closures") - **price_GBP:** מחיר קבוע (לא תעריף תערוכה): מבוגר £38.00, ילד 5–15 £19.00 — "Ticket prices (excluding donation)". בעמוד הכרטיסים המפורט: מבוגר 18–64 £38.00; ילד 5–15 £19.00; ילד 0–4 חינם; צעיר 16–17 £19.00; סניור 65+ £30.30; סטודנט מלא-זמן 18+ £30.30; הנחת נכה £30.30; מלווה/נכה-car […קוצר; המלא בדוח המקור]
- מחיר: מחיר קבוע (לא תעריף תערוכה): מבוגר £38.00, ילד 5–15 £19.00 — "Ticket prices (excluding donation)". בעמוד הכרטיסים המפורט: מבוגר 18–64 £38.00; ילד 5–15 £19.00; ילד 0–4 חינם; צעיר 16–17 £19.00; סניור 65+ £30.30; סטודנט מלא-זמן 18+ £30.30; הנחת נכה £30.30; מלווה/נכה-carer £0; קבוצה 15+ £35.00; כרטיס £1 לזכאי Universal Credit ועוד. תוספת אופציונלית: מדריך אודיו מ-£4.00 (ילד/הנחה) ו-£5.00 (מבוגר). מחירים ללא תרומה; תרומה אופציונלית 10% מוסיפה למחיר. ([HRP – Tickets and prices](https://www.hrp.org.uk/tower-of-london/tickets/), תאריך גישה 2026-12-24, טבלת "Tower of London tickets"; [HRP – Visit us](https://www.hrp.org.uk/tower-of-london/visit/), תאריך גישה 2026-12-24, סעיף "Tickets and prices")
- הזמנה: אין חובת הזמנה מראש. המפעיל כותב: "Book a ticket in advance online or purchase tickets on the day at the ticket office". לחברי Members: "No pre-booking is required for general admission". ([HRP – Tickets and prices](https://www.hrp.org.uk/tower-of-london/tickets/), תאריך גישה 2026-12-24, פסקת הפתיחה ו"Member booking")
- נגישות: קיימים מתקנים ייעודיים, מדריך BSL דיגיטלי, סיורים והשכרת כיסא גלגלים; כרטיסי הנחה ומלווה זמינים. האתר היסטורי עם משטחים לא אחידים, שחוקים ולעיתים חלקים. אין מתקני אחסון כבודה ואין להיכנס עם מזוודות/תיקים גדולים. שירותים נגישים בבריק טאואר, סולט טאואר וקרדל טאואר; שירותי Changing Places בלובי קומת הקרקע של בניין New Armouries ליד הקפה (נדרש מפתח Radar). אין חניה באתר; חניות Blue Badge ב-Tower Hill Coach and Car Park. ([HRP – Visit us](https://www.hrp.org.uk/tower-of-london/visit/), תאריך גישה 2026-12-24, סעיפים "Accessibility" ו-"Full FAQ")
- recheck_before_visit: כן — חובה. יש לבדוק מחדש: לוח השעות ליום הביקוע המדויק, סגירות מסלול זמניות ("Check for temporary route closures before your visit"), סגירות Chapel Royal, מועדי מטחי תותחים, ומחירים (המחירים בעמוד הכרטיסים כוללים גם "from £37.00" בתיאור המטא-דאטה של הדף, בעוד הטבלה מציגה £38.00 — פער שלא הוכרע). קישור המפעיל לבדיקה: https://www.hrp.org.uk/tower-of-london/visit/opening-times/ ו-https://www.hrp.org.uk/tower-of-london/tickets/
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.hrp.org.uk/tower-of-london/visit/ — סעיפים "Visit essentials", "Tickets and prices", "Opening times" (בלוק ימים 21–27 בדצמבר 2026), "Getting here" (כתובת EC3N 4AB), "How do I get to the Tower of London?", "Accessibility", "What to see on your visit" (המלצת שעתיים), "How long should I allow for my visit" (המלצת שלוש שעות). תומך בזהות, כתובת, מחיר בסיס, תחבורה, נגישות והמלצת זמן. תאריך גישה 2026-12-24.   - https://www.hrp.org.uk/tower-of-london/visit/opening-times/ — בלוק "Week commencing – 21 December" (שעות לפי יום, סגירה 24–26.12.2026, כניסה אחרונה 15:30, סיור אחרון 14:30), "Quieter times" (כניסה אחרונה 16:30, סגירה 17:30 — סותר), "Wharf opening times", "Gun salutes", "Chapel Royal". תומך בשעות, חריגים וסתירה. תאריך גישה 2026-12-24.   - https://www.hrp.org.uk/tower-of-london/tickets/ — טבלת מחירים מפורטת לכל סוג כרטיס, משפט "Book a ticket in advance online or purchase tick […קוצר; המלא בדוח המקור]
- פערים: - **סתירה לא מוכרעת בשעות:** בלוק התאריכים בעמוד שעות הפתיחה מציג סגירה 16:30 וכניסה אחרונה 15:30, ואילו פסקת "Quieter times" באותו עמוד מציגה כניסה אחרונה 16:30 וסגירה 17:30. לא ניתן לקבוע מהמקור מהי השעה הנכונה; יש לאמת לפני ביקור.   - **סתירה לא מוכרעת במחיר:** תיאור הדף בעמוד הכרטיסים כולל "Adult price from £37.00" בעוד הטבלה באותו עמוד מציגה £38.00.   - **סתירה בהמלצת משך ביקור:** שעתיים מול שלוש שעות באותו עמוד מפעיל.   - **כניסה:** לא אותרה הוכחה רשמית לקואורדינטות של שער הכניסה. עמוד הביקור מזכיר "Tower map ... including entrance and exit" אך המפה עצמה לא נפתחה, ולכן הכניסה מסומנת כלא מאומתת.   - **מקור מפה חי:** לא נפתח — כל שירותי המפה שנוסו חסמו גישה.
- סטטוס בדוח המקור: supported
- **proposed_status: supported**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0002 | קתדרלת סנט פול | St Paul's Cathedral
- שם בעברית ובאנגלית: קתדרלת סנט פול | St Paul's Cathedral
- זהות/סיווג: St Paul's Cathedral — קתדרלה פעילה ומוקד פולחן, וגם אתר ביקור בתשלום. רשומת Historic England: "Cathedral Church of St Paul", Grade I, מס' 1079157, נבנתה 1675–1710 בתכנון Sir Christopher Wren על אתר הקתדרלה מימי הביניים שנשרפה בשרפה הגדולה. ([Historic England 1079157](https://historicengland.org.uk/listing/the-list/list-entry/1079157), תאריך גישה 2026-12-24, סעיפים "Overview" ו-"Details"; [St Paul's – Planning your visit](https://www.stpauls.co.uk/planning-your-visit), תאריך גישה 2026-12-24)
- שמות חלופיים: "Cathedral Church of St Paul" — השם הסטטוטורי ברשומת Historic England; "St Paul's Cathedral" — השם שבו משתמש המפעיל. ([Historic England 1079157](https://historicengland.org.uk/listing/the-list/list-entry/1079157), תאריך גישה 2026-12-24, שדה "Statutory Address")
- אזור: City and County of the City of London (London Borough), Greater London. מקור: Historic England, `District: City and County of the City of London (London Borough)`. ([Historic England 1079157](https://historicengland.org.uk/listing/the-list/list-entry/1079157), תאריך גישה 2026-12-24, סעיף "Location")
- כתובת: St Paul's Cathedral, St Paul's Churchyard, London, EC4M 8AD — הכתובת שמפרסם המפעיל בשני עמודים נפרדים. ([St Paul's – Planning your visit](https://www.stpauls.co.uk/planning-your-visit), תאריך גישה 2026-12-24, סעיף "How to find us"; [St Paul's – Ticket types and prices](https://www.stpauls.co.uk/visit/opening-times), תאריך גישה 2026-12-24, סעיף "Our address")
- אתר רשמי: https://www.stpauls.co.uk/planning-your-visit
- lat: 51.513771
- lon: -0.098523
- point_type: location
- דיוק/מגבלה: נקודת מבנה. המרה של ה-NGR הרשמי TQ 32042 81141 (Listing NGR: TQ3204281141), דיוק מוצהר ±2 מ' (פעולת EPSG ללא גריד OSTN15). הנקודה מייצגת את המבנה הרשום, ולא שער כניסה. כניסת קהל: **לא מאומתת** בקואורדינטות.
- מקור נקודתי: Historic England, רשומה 1079157, שדות "National Grid Reference: TQ 32042 81141" ו-"Listing NGR: TQ3204281141"; המרה ל-WGS84 כמפורט בהערה מתודולוגית 2. ([Historic England 1079157](https://historicengland.org.uk/listing/the-list/list-entry/1079157), תאריך גישה 2026-12-24, סעיף "Location")
- מצב ביקור: פתוח לקהל בימים שני–שבת לצורכי sightseeing; תפילה/מיסות חינם, אך כניסה לסיור מבנה מחייבת כרטיס sightseeing. בימי ראשון: הקתדרלה אינה פתוחה ל-sightseeing בדרך כלל, אך galleries הכיפה היו פתוחות בימי ראשון בין 15 במרץ ל-25 באוקטובר 2026 (כלומר העונה הסתיימה נכון לתאריך הבדיקה). ([St Paul's – Planning your visit](https://www.stpauls.co.uk/planning-your-visit), תאריך גישה 2026-12-24, סעיף "Opening times")
- שעות: שני–שבת. הדלתות נפתחות בדרך כלל ב-8:30. כניסה אחרונה ל-sightseeing בדרך כלל ב-16:00, וה-sightseeing מסתיים 30 דקות לאחר שעת הכניסה האחרונה. המפעיל מדגיש ששעות הפתיחה והסגירה יכולות להשתנות ומפנה ללוח השנה לבדיקת היום המדויק. ([St Paul's – Planning your visit](https://www.stpauls.co.uk/planning-your-visit), תאריך גישה 2026-12-24, סעיף "Opening times")
- חריגים: ליום הבדיקה עצמו, 24 בדצמבר 2026, מפורסמת סגירה מוקדמת חריגה: פתיחת דלתות 8:30, **כניסה אחרונה ב-13:15**, ולאחר מכן Christmas Carol Service ב-16:00 ו-Midnight Eucharist ב-23:00. זהו חריג חג מובהק ואינו משקף יום רגיל. ([St Paul's – Ticket types and prices](https://www.stpauls.co.uk/visit/opening-times), תאריך גישה 2026-12-24, בלוק "Today at the Cathedral – December 24, 2026") - **price_GBP:** תעריף משתנה לפי תאריך — **זהו שינוי מתועד ולא אי-ודאות**. עבור ביקורים **לפני 4 בינואר 2027**: מבוגר £27, סניור 65+/סטודנט £24, ילד 6–17 £10.50, תינוק 0–5 חינם, כרטיס משפחה (2+2/3) £64.50, כרטיס משפחה (1+2/3) £37.50. עבור ביקורים **מ-4 בינואר 2027**: מבוגר £28, סניור/סטודנט £25, ילד 6–17 £11, משפחה (2+2/3) £67, משפחה (1+2/3) £39. המחיר כולל כניסה לרצפת הקתדרלה, לקריפטה ול-Dome Galleries, וכן מדריכים מולטימדיה. קיים גם "£1 sightseeing ticket" בתנאים מגבילים. ([St Paul's – Ticket types and prices](http […קוצר; המלא בדוח המקור]
- מחיר: תעריף משתנה לפי תאריך — **זהו שינוי מתועד ולא אי-ודאות**. עבור ביקורים **לפני 4 בינואר 2027**: מבוגר £27, סניור 65+/סטודנט £24, ילד 6–17 £10.50, תינוק 0–5 חינם, כרטיס משפחה (2+2/3) £64.50, כרטיס משפחה (1+2/3) £37.50. עבור ביקורים **מ-4 בינואר 2027**: מבוגר £28, סניור/סטודנט £25, ילד 6–17 £11, משפחה (2+2/3) £67, משפחה (1+2/3) £39. המחיר כולל כניסה לרצפת הקתדרלה, לקריפטה ול-Dome Galleries, וכן מדריכים מולטימדיה. קיים גם "£1 sightseeing ticket" בתנאים מגבילים. ([St Paul's – Ticket types and prices](https://www.stpauls.co.uk/visit/opening-times), תאריך גישה 2026-12-24, סעיף "Ticket types and prices", שתי הטבלאות לפי טווח תאריכים)
- הזמנה: נדרש כרטיס sightseeing כדי לחקור את המבנה ("if you want to explore the building, you will need a sightseeing ticket"). המפעיל מציע רכישה מקוונת ("Booking sightseeing tickets" / "Book Tickets"), אך **לא נמצא במקורות שנפתחו ניסוח שלפיו הזמנה מראש היא חובה**. לכן: כרטיס חובה — מאומת; חובת הזמנה מראש — לא מאומתת. ([St Paul's – Planning your visit](https://www.stpauls.co.uk/planning-your-visit), תאריך גישה 2026-12-24, סעיף "Booking tickets")
- נגישות: קיימים אמצעי תמיכה — רמפות ומעליות, ומדריכים לבעלי לקויות שמיעה וראייה. **מגבלה מהותית:** ל-Dome Galleries אפשר להגיע רק במדרגות — 257 מדרגות ל-Whispering Gallery, 376 ל-Stone Gallery ו-528 (סה"כ) ל-Golden Gallery; המפעיל ממליץ למי עם מצב רפואי קיים, קשיי ניידות או חשש מגבהים ומחללים סגורים שלא לנסות. קיים סרטון fly-through במדריכי המולטימדיה. כניסה חינם לנכה ומלווה ניתנת להזמנה מראש או לבקשה בהגעה. תיקים מעל 45×30×25 ס"מ (כולל ידיות, גלגלים וכיסים) אסורים, ואין cloakroom. ([St Paul's – Planning your visit](https://www.stpauls.co.uk/planning-your-visit), תאריך גישה 2026-12-24, סעיפים "Accessibility" ו-"Safety and security"; [St Paul's – Ticket types and prices](https://www.stpauls.co.uk/visit/opening-times), תאריך גישה 2026-12-24, הערת "Complimentary entry")
- recheck_before_visit: כן — חובה. יש לבדוק מחדש: שעות ליום הביקור המדויק דרך לוח השנה של המפעיל (המפעיל עצמו מפנה לשם), חריגי חג וליטורגיה, והמחיר לפי התוקף (המחירים עולים ב-4 בינואר 2027). קישור המפעיל לבדיקה: https://www.stpauls.co.uk/planning-your-visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.stpauls.co.uk/planning-your-visit — סעיפים "Opening times" (שני–שבת, פתיחה 8:30, כניסה אחרונה 16:00, סיום 30 דק' לאחר מכן, גלריות כיפה בימי ראשון 15.3–25.10.2026), "Booking tickets" (£27 מבוגר, £10.50 ילד, כרטיס חינם לנכה), "How to find us" (כתובת EC4M 8AD, תחנת St Paul's), "Accessibility" (רמפות, מעליות, 257/376/528 מדרגות), "Safety and security" (מידות תיקים, אין cloakroom). תומך בשעות, מחיר בסיס, כתובת, תחבורה ונגישות. תאריך גישה 2026-12-24.   - https://www.stpauls.co.uk/visit/opening-times — בלוק "Today at the Cathedral – December 24, 2026" (כניסה אחרונה 13:15, Carol Service 16:00), וסעיף "Ticket types and prices" עם שתי טבלאות מחירים לפי 4 בינואר 2027, וציון שהמחיר כולל רצפה, קריפטה, Dome Galleries ומדריכים. תומך בחריג החג ובשינוי המחיר המתועד. תאריך גישה 2026-12-24.   - https://historicengland.org.uk/listing/the-list/list-entry/1079157 — "Heritage Category: Listed Bui […קוצר; המלא בדוח המקור]
- פערים: - **כניסה:** לא אותרה הוכחה רשמית לקואורדינטות שער הכניסה; הנקודה היא נקודת מבנה.   - **חובת הזמנה מראש:** לא הוכחה ולא הופרכה — המקור רק מציע רכישה מקוונת.   - **משך ביקור מומלץ:** לא מפורסם על ידי המפעיל; הערך מסומן כאומדן בלבד.   - **קווי רכבת תחתית:** המפעיל מציין את שם התחנה בלבד, ללא פירוט קווים.   - **מקור מפה חי:** לא נפתח (חסימת רובוטים).
- סטטוס בדוח המקור: supported
- **proposed_status: supported**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0003 | בנק אנגליה והמוזיאון שלו | Bank of England Museum
- שם בעברית ובאנגלית: בנק אנגליה והמוזיאון שלו | Bank of England Museum
- זהות/סיווג: Bank of England Museum — מוזיאון חינמי של בנק אנגליה, השוכן **באותו בניין** של הבנק, עם כניסה נפרדת משלו. הבניין עצמו רשום Grade I, מס' 1079134, "Bank of England", שנבנה מחדש ברובו על ידי Sir Herbert Baker בשנים 1921–1937. ([Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24, פסקת הפתיחה; [Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיף "Getting here"; [Historic England 1079134](https://historicengland.org.uk/listing/the-list/list-entry/1079134), תאריך גישה 2026-12-24, סעיף "Details")
- שמות חלופיים: "Bank of England" (הבניין הרשום); "Bank of England Museum" (המוזיאון). שני השמות מופיעים במקורות רשמיים ומתייחסים לישויות שונות באותו מתחם — ראו "הפרדה בין מבנה למוזיאון" ב-gaps. ([Historic England 1079134](https://historicengland.org.uk/listing/the-list/list-entry/1079134), תאריך גישה 2026-12-24, שדה "List Entry Name"; [Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24, כותרת)
- אזור: City and County of the City of London (London Borough), Greater London. מקור: Historic England, `District: City and County of the City of London (London Borough)`. ([Historic England 1079134](https://historicengland.org.uk/listing/the-list/list-entry/1079134), תאריך גישה 2026-12-24, סעיף "Location")
- כתובת: **כניסת המוזיאון לקהל נמצאת ב-Bartholomew Lane, London EC2R 8AH** — ולא בכניסה הראשית ב-Threadneedle Street. המפעיל מפרט: "Our museum entrance is on Bartholomew Lane, London EC2R 8AH. If you are facing the Bank of England's main entrance on Threadneedle Street, we are around the corner on the right." זו הבחנה מאומתת בין כתובת כניסת קהל לכתובת הראשית. ([Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיף "Getting here")
- אתר רשמי: https://www.bankofengland.co.uk/museum
- lat: 51.514239
- lon: -0.088588
- point_type: location
- דיוק/מגבלה: נקודת מבנה. המרה של ה-NGR הרשמי TQ 32730 81211 (Listing NGR: TQ3273081211), דיוק מוצהר ±2 מ' (פעולת EPSG ללא גריד OSTN15). **הנקודה מייצגת את הבניין הרשום ולא את כניסת המוזיאון ב-Bartholomew Lane**, שידועה טקסטואלית אך קואורדינטותיה לא אומתו. לכן: כניסת קהל — מזוהה לפי המקור, אך **לא מאומתת בקואורדינטה**.
- מקור נקודתי: Historic England, רשומה 1079134, "National Grid Reference: TQ 32730 81211" ו-"Listing NGR: TQ3273081211"; המרה ל-WGS84 כמפורט בהערה מתודולוגית 2. ([Historic England 1079134](https://historicengland.org.uk/listing/the-list/list-entry/1079134), תאריך גישה 2026-12-24, סעיף "Location")
- מצב ביקור: **סגור לתקופה ממושכת נכון לתאריך הבדיקה.** עמוד המוזיאון מפרסם: "Upcoming Museum closure dates: Monday 21 December 2026 to Friday 15 January 2027". בעת פתיחה: פתוח בימי חול בלבד, חינם, ללא צורך בהזמנה. ([Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24, סעיף "Upcoming Museum closure dates"; [Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיף "Opening hours and tickets")
- שעות: שני–שישי, 10:00–17:00, כניסה אחרונה 16:30. פתיחה מאוחרת בכל יום חמישי שלישי בחודש עד 20:00, כניסה אחרונה 19:30 (הזמנה מומלצת). סגור בסופי שבוע ובחגי בנק. ([Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24, פסקת הפתיחה; [Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיפים "Opening hours and tickets" ו-"What are your opening hours?")
- חריגים: (א) סגירה מלאה 21 בדצמבר 2026 – 15 בינואר 2027 — חריגה חריפה הרלוונטית לכל ביקור בחורף 2026/27. (ב) סגור בחגי בנק ובסופי שבוע. (ג) קיים גם ניסוח על סגירות חד-פעמיות ("all day Friday 2 October, from 3pm Friday 27 November") בעמוד "Plan your visit" — ראו סתירה ב-gaps. (ד) החנות נסגרת ב-16:40, מוקדם מהמוזיאון. ([Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24; [Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיף "Is there a shop or cafe?") - **price_GBP:** חינם — "Free to visit" ו-"Free, no booking needed". אין תעריף קבוע ואין תעריף תערוכה; התערוכה "Building the Bank – 100 years on" מתוארת כחינמית. ([Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24, פסקת הפתיחה וסעיף "Building the Bank – 100 years on"; [Bank of England – Plan your visit](https: […קוצר; המלא בדוח המקור]
- מחיר: חינם — "Free to visit" ו-"Free, no booking needed". אין תעריף קבוע ואין תעריף תערוכה; התערוכה "Building the Bank – 100 years on" מתוארת כחינמית. ([Bank of England – Museum](https://www.bankofengland.co.uk/museum), תאריך גישה 2026-12-24, פסקת הפתיחה וסעיף "Building the Bank – 100 years on"; [Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיף "What does it cost and how do I book?")
- הזמנה: אין צורך בהזמנה או בכרטיס — "Our museum is free to visit, with no booking or tickets required". חריג: קבוצה גדולה מ-15 מתבקשת להודיע מראש ולקבוע סלוט לסיור עצמאי. ([Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיפים "What does it cost and how do I book?" ו-"Can I bring a group?")
- נגישות: המפעיל מפנה לעמוד נגישות ייעודי ("Accessibility at the museum") אך העמוד עצמו **לא נפתח** בבדיקה זו, ולכן פרטי הנגישות אינם מאומתים. מאומת מהמקור: יש Wi-Fi חינם; **אין לוקרים או מקום אחסון** לחפצים, תיקים, מזוודות או עגלות, ויש לשאת חפצים תמיד; אסור לאכול ולשתות במוזיאון; צילום ללא פלאש לשימוש אישי בלבד ואסור לצלם אנשים ללא הסכמה או להקליט וידאו. ([Bank of England – Plan your visit](https://www.bankofengland.co.uk/museum/plan-your-visit), תאריך גישה 2026-12-24, סעיפים "How accessible is the museum?", "Do you have anywhere to store belongings?", "Can I take photos or videos?", "Is there Wifi?")
- recheck_before_visit: כן — חובה, ובמיוחד בגלל הסגירה הממושכת. יש לבדוק מחדש את תאריך סיום הסגירה (15 בינואר 2027) לפני כל ביקור, ואת מועדי ה-Lates (חמישי שלישי בחודש). קישור המפעיל לבדיקה: https://www.bankofengland.co.uk/museum
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.bankofengland.co.uk/museum — פסקת הפתיחה (שעות, חינם, Museum Lates, סגור חגים וסופ"ש), "Upcoming Museum closure dates: Monday 21 December 2026 to Friday 15 January 2027", "Building the Bank – 100 years on" (תערוכה חינם), "This page was last updated 08 December 2026". תומך בשעות, בסגירה ובמחיר. תאריך גישה 2026-12-24.   - https://www.bankofengland.co.uk/museum/plan-your-visit — "Opening hours and tickets", "What does it cost and how do I book?" (ללא הזמנה, קבוצה 15+ להודיע מראש), "How long does it take to look around?" (כשעה), "Getting here" (**כניסת המוזיאון ב-Bartholomew Lane EC2R 8AH**), "By tube"/"By train", "How accessible is the museum?" (הפניה בלבד), "Do you have anywhere to store belongings?", "Is there a shop or cafe?" (החנות נסגרת 16:40), "This page was last updated 21 September 2026". תומך בכתובת הכניסה, בתחבורה, במדיניות ההזמנה ובמשך הביקור. תאריך גישה 2026-12-24. […קוצר; המלא בדוח המקור]
- פערים: - **סתירה בין שני עמודי מפעיל על מועדי סגירה:** עמוד המוזיאון (עודכן 8 בדצמבר 2026) מפרסם סגירה 21.12.2026–15.1.2027; עמוד "Plan your visit" (עודכן 21 בספטמבר 2026) מפרסם "all day Friday 2 October, from 3pm Friday 27 November". שני העמודים רשמיים של אותו מפעיל ואינם מתיישבים. **לא הוכרע ביניהם**; העמוד העדכני יותר הוא זה של המוזיאון, אך זו הכרעה עובדתית שלא בוצעה — יש לאמת טלפונית או מול העמוד לפני נסיעה.   - **קואורדינטת כניסה:** הכניסה ב-Bartholomew Lane מאומתת טקסטואלית אך ללא קואורדינטה; הסיכה היא נקודת הבניין.   - **נגישות:** עמוד הנגישות הייעודי לא נפתח — פרטי נגישות פנימיים (רמפות, מעליות, שירותים נגישים) אינם מאומתים.   - **מקור מפה חי:** לא נפתח (חסימת רובוטים).
- סטטוס בדוח המקור: supported
- **proposed_status: supported**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0004 | בית המשפט המלכותי | Royal Courts of Justice
- שם בעברית ובאנגלית: בית המשפט המלכותי | Royal Courts of Justice
- זהות/סיווג: Royal Courts of Justice — בניין בית משפט פעיל של HMCTS, לא מוזיאון. רשומת Historic England: "Royal Courts of Justice: The Law Courts, Screen Walls, Gates, Railings and Lamps", Grade I, מס' 1264258, נבנה 1874–1883 בתכנון George Edmund Street והושלם על ידי Arthur E Street ו-Sir Arthur Blomfield. ([Historic England 1264258](https://historicengland.org.uk/listing/the-list/list-entry/1264258), תאריך גישה 2026-12-24, סעיפים "Overview" ו-"Summary"; [Find a Court or Tribunal – Royal Courts of Justice](https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice), תאריך גישה 2026-12-24)
- שמות חלופיים: "The Law Courts" — כלול בשם הרשום הרשמי ב-Historic England; "RCJ" — ראשי תיבות בשימוש בהודעות הרשמיות של HMCTS. ([Historic England 1264258](https://historicengland.org.uk/listing/the-list/list-entry/1264258), תאריך גישה 2026-12-24, שדה "List Entry Name"; [HMCTS accessibility leaflet RCJ](https://assets.publishing.service.gov.uk/media/6a16c1df0026f30a6d421d94/HMCTS973_RCJ_Leaflets_-_accessibility_trifold_PRINT_MAY_2026.pdf), תאריך גישה 2026-12-24, כותרת)
- אזור: City of Westminster (London Borough), Greater London. מקור: Historic England, `District: City of Westminster (London Borough)`. שימו לב: **אינו** בסיטי של לונדון, אף שהוא סמוך ל-Inns of Court. ([Historic England 1264258](https://historicengland.org.uk/listing/the-list/list-entry/1264258), תאריך גישה 2026-12-24, סעיף "Location")
- כתובת: Royal Courts Of Justice, Strand, London, WC2A 2LL — הכתובת הרשמית ש-HMCTS מפרסם כ"Visit and send documents to". הכניסה הראשית היא מהסטרנד (מסומנת "Main entrance Strand" במפת הבניין במדריך King's Bench). ([Find a Court or Tribunal – Royal Courts of Justice](https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice), תאריך גישה 2026-12-24, סעיף "Address"; [The King's Bench Guide 2025](https://www.judiciary.uk/wp-content/uploads/2025/04/35.16_JO_Kings_Bench_Division_Guide_2025_WEB4.pdf), תאריך גישה 2026-12-24, תרשים "West Green entrance / Main entrance Strand")
- אתר רשמי: https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice
- lat: 51.514157
- lon: -0.113482
- point_type: location
- דיוק/מגבלה: נקודת מבנה. המרה של ה-NGR הרשמי TQ 31003 81157, דיוק מוצהר ±2 מ' (פעולת EPSG ללא גריד OSTN15). הנקודה מייצגת את המבנה הרשום; הכניסה הראשית ידועה ככניסה מהסטרנד אך קואורדינטותיה לא אומתו. כניסת קהל: **מזוהה טקסטואלית, לא מאומתת בקואורדינטה**.
- מקור נקודתי: Historic England, רשומה 1264258, "National Grid Reference: TQ 31003 81157"; המרה ל-WGS84 כמפורט בהערה מתודולוגית 2. ([Historic England 1264258](https://historicengland.org.uk/listing/the-list/list-entry/1264258), תאריך גישה 2026-12-24, סעיף "Location")
- מצב ביקור: פתוח לקהל כבית משפט פעיל — הציבור רשאי להיכנס, לעבור בדיקות ביטחון, לצפות בדיונים באולמות ובגלריות לציבור, ולבקר בחללי התצוגה. **אין מדובר באטרקציה מתוקנת בכרטיס**: לא נמצא במקורות שנפתחו עמוד "ביקור לתיירים" נפרד עם שעות אטרקציה ומחיר. קיומו של מרחב תצוגה לציבור מאומת: גלריית התלבושות (Costume Gallery) בקומה הראשונה מעל Great Hall, וחלל Great Hall משמש לתערוכות — למשל תערוכת Fine Cell Work שנפתחה, שבה "members of the public" מוזמנים לצפות. ([The Judicial System of England and Wales: A Visitor's Guide](https://www.judiciary.uk/wp-content/uploads/2021/03/International-Visitors-Guide-2021-updated-March-2021.pdf), תאריך גישה 2026-12-24, סעיף "The Royal Courts of Justice"; [Fine Cell exhibition opens at the Royal Courts of Justice](https://www.judiciary.uk/fine-cell-exhibition-opens-at-the-royal-courts-of-justice/), תאריך גישה 2026-12-24; [HMCTS – How you can attend or access courts or tribu […קוצר; המלא בדוח המקור]
- שעות: "Court open: Monday to Friday 9:00am to 4:00pm" לפי עמוד HMCTS. שעת השירות בדלפק: שני–שישי 10:00–16:30, ללא צורך בפגישה. טלפון: שני–שישי 9:00–17:00. ([Find a Court or Tribunal – Royal Courts of Justice](https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice), תאריך גישה 2026-12-24, סעיף "Opening hours")
- חריגים: לפי עלון הנגישות הרשמי של HMCTS: פתיחה 9:00–16:30, שני–שישי, **למעט חגי בנק**. כמו כן יש להקדים הגעה ב-30 דקות לפחות בגלל בדיקות ביטחון. יש לציין סתירה בשעת הסגירה בין המקורות — ראו gaps. ([HMCTS accessibility leaflet RCJ](https://assets.publishing.service.gov.uk/media/6a16c1df0026f30a6d421d94/HMCTS973_RCJ_Leaflets_-_accessibility_trifold_PRINT_MAY_2026.pdf), תאריך גישה 2026-12-24, סעיף "Key Information") - **price_GBP:** null — לא נמצא מחיר כניסה מפורסם באף מקור רשמי שנפתח. הכניסה כקהל לדיונים מוצגת כזכות במסגרת עקרון "open justice", ולא כאטרקציה בתשלום; עם זאת **לא נמצא ניסוח מפורש "הכניסה חינם"**, ולכן השדה נשאר null ולא "0". ([HMCTS – How you can attend or access courts or tribunals](https://assets.publishing.service.gov.uk/media/662a6c3ae8c75df17da7e595/HMCTS891_Attending_hearings_and_accessing_information_in_courts_and_tribunals_A4P_v12.pdf), תאריך גישה 2026-12-24, פסקת "For centur […קוצר; המלא בדוח המקור]
- מחיר: null — לא נמצא מחיר כניסה מפורסם באף מקור רשמי שנפתח. הכניסה כקהל לדיונים מוצגת כזכות במסגרת עקרון "open justice", ולא כאטרקציה בתשלום; עם זאת **לא נמצא ניסוח מפורש "הכניסה חינם"**, ולכן השדה נשאר null ולא "0". ([HMCTS – How you can attend or access courts or tribunals](https://assets.publishing.service.gov.uk/media/662a6c3ae8c75df17da7e595/HMCTS891_Attending_hearings_and_accessing_information_in_courts_and_tribunals_A4P_v12.pdf), תאריך גישה 2026-12-24, פסקת "For centuries open justice..."; [The King's Bench Guide 2025](https://www.judiciary.uk/wp-content/uploads/2025/04/35.16_JO_Kings_Bench_Division_Guide_2025_WEB4.pdf), תאריך גישה 2026-12-24, סעיף 9.2)
- הזמנה: null — לא נדרשת הזמנה לצפייה בדיונים או לכניסה כקהל, אך לא נמצא מקור שמנסח זאת כמדיניות "אין צורך בהזמנה" לביקור תיירותי. מאומת בלבד: הדלפק פתוח ללא צורך בפגישה ("You do not need an appointment"). ([Find a Court or Tribunal – Royal Courts of Justice](https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice), תאריך גישה 2026-12-24, סעיף "Counter service")
- נגישות: מאומת ומפורט: כניסות ללא מדרגות ב-**West Green (Strand)** וב-**Bell Yard North**; לפי מסמך HMCTS נוסף גם Quadrangle. שעות הכניסות הנגישות: West Green ו-Quadrangle 9:00–16:30, Bell Yard North 9:30–16:30. אולמות נגישים במעלית (דלתות ברוחב 80 ס"מ, מגבלת משקל 650 ק"ג). שירותים נגישים ברחבי הבניין. לולאות שמע, עזרה לכלבים, סרטי Sunflower ללקויות נסתרות. חניה נגישה קיימת וניתנת להזמנה בטלפון 020 7947 6260. חדר שקט זמין. **מגבלה:** הכניסה כרוכה בבדיקות ביטחון ברמת שדה תעופה (מגלאי קשת, סריקה ידנית). אין לצלם, לשדר בשידור חי או לצלם וידאו בבניין בית המשפט. ([Find a Court or Tribunal – Royal Courts of Justice](https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice), תאריך גישה 2026-12-24, סעיף "Accessibility" ו-"Security"; [HMCTS accessibility leaflet RCJ](https://assets.publishing.service.gov.uk/media/6a16c1df0026f30a6d421d94/HMCTS973_RCJ_Leaflets_-_accessibility_trifold_P […קוצר; המלא בדוח המקור]
- recheck_before_visit: כן — חובה, ובמיוחד בגלל סתירת שעות הסגירה וחסר מידע על מיקום הכניסה לתיירים. יש לבדוק מחדש: שעות הפתיחה ליום הביקור, חגי בנק, סטטוס תערוכות ב-Great Hall, ואפשרות כניסה לקהל שאינו צד להליך. קישור המפעיל לבדיקה: https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.find-court-tribunal.service.gov.uk/courts/royal-courts-of-justice — "Address: Royal Courts Of Justice Strand London WC2A 2LL", "Court open: Monday to Friday 9:00am to 4:00pm", "Counter open Monday to Friday 10:00am to 4:30pm ... You do not need an appointment", וסעיף "Accessibility" המלא (כניסה ללא מדרגות, מעליות 80 ס"מ/650 ק"ג, לולאות שמע, חניה נגישה, חדר שקט), "Security" (בדיקות בשדה תעופה), "Page last reviewed: 3 December 2026". תומך בכתובת, בשעות ובנגישות. תאריך גישה 2026-12-24.   - https://historicengland.org.uk/listing/the-list/list-entry/1264258 — "Grade: I", "List Entry Number: 1264258", "Statutory Address: The Strand, Westminster, London, WC2A 2LL", "District: City of Westminster (London Borough)", "National Grid Reference: TQ 31003 81157", ותיאור 1874–1883 מאת G. E. Street. תומך בזהות הרשמית, בשם החלופי, ברובע ובקואורדינטה. תאריך גישה 2026-12-24.   - https://asset […קוצר; המלא בדוח המקור]
- פערים: - **סתירה לא מוכרעת בשעות:** עמוד HMCTS המרכזי מפרסם "Court open Monday to Friday 9:00am to 4:00pm"; עלון הנגישות הרשמי של HMCTS (מאי 2026) מפרסם "9:00 – 16:30, Monday to Friday". פער של חצי שעה בין שני מסמכים רשמיים של אותו גוף. לא הוכרע.   - **מעמד כיעד ביקור:** לא נמצא מקור רשמי שמגדיר את RCJ כאטרקציה לתיירים עם שעות ביקור ומחיר. מה שאומת הוא גישה כקהל לבית משפט פעיל + חללי תצוגה. זהו פער מהותי להגדרת הישות.   - **מחיר:** אין מחיר מפורסם; השדה null ולא "חינם", כי לא נמצא ניסוח מפורש.   - **תחבורה:** אין מידע רשמי על רכבת תחתית/אוטובוס בקרב המקורות שנפתחו — רק דירוגי מוניות.   - **קואורדינטת כניסה:** הכניסה הראשית מהסטרנד מזוהה טקסטואלית, ללא קואורדינטה מאומתת.   - **מקור מפה חי:** לא נפתח (חסימת רובוטים).
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0005 | גילדהול והגלריה לאמנות | Guildhall
- שם בעברית ובאנגלית: גילדהול והגלריה לאמנות | Guildhall
- זהות/סיווג: **יש להפריד בין שתי ישויות באותו מתחם, וההפרדה היא ממצא מרכזי:**   (א) **Guildhall** — בניין ציבורי היסטורי ופעיל של City of London Corporation, רשום Grade I, מס' 1064675, כתובת סטטוטורית "GUILDHALL, GUILDHALL YARD EC2". זהו **מקום עבודה ואירועים**, לא אטרקציה פתוחה: המפעיל מציג את Great Hall כחלל להשכרה ("available for daytime, evening and all-day hire"), ואתר Guildhall מפרט חללים בהקשר אירועים. ([Historic England 1064675](https://historicengland.org.uk/listing/the-list/list-entry/1064675), תאריך גישה 2026-12-24; [Guildhall – Great Hall](https://www.guildhall.cityoflondon.gov.uk/spaces/great-hall), תאריך גישה 2026-12-24, פסקת הפתיחה)   (ב) **Guildhall Art Gallery** — גלריה לאמנות חינמית של City of London Corporation, הכוללת גם את London's Roman Amphitheatre, בכתובת Guildhall Yard, London EC2V 5AE. ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-mu […קוצר; המלא בדוח המקור]
- שמות חלופיים: "Guildhall" (השם הרשום הרשמי); "Guildhall Art Gallery" ו-"London's Roman Amphitheatre" (שמות הגלריה והמתקן הכלול בה); "Great Hall" (החלל המרכזי בבניין, נמכר לאירועים). ([Historic England 1064675](https://historicengland.org.uk/listing/the-list/list-entry/1064675), תאריך גישה 2026-12-24, שדה "List Entry Name"; [Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24)
- אזור: City and County of the City of London (London Borough), Greater London. מקור: Historic England, `District: City and County of the City of London (London Borough)`. ([Historic England 1064675](https://historicengland.org.uk/listing/the-list/list-entry/1064675), תאריך גישה 2026-12-24, סעיף "Location")
- כתובת: Guildhall Yard, London, EC2V 5AE — הכתובת שמפרסם ה-Authority עבור Guildhall Art Gallery. עבור בניין Guildhall, הכתובת הסטטוטורית היא "GUILDHALL, GUILDHALL YARD EC2". **נקודת המפגש המדויקת לסיור ב-Guildhall לא אומתה** (המקור מציין רק "WHERE: Guildhall"). ([City of London newsroom](https://news.cityoflondon.gov.uk/multi-award-winning-wood-engraver-guides-art-lovers-through-space-and-time-at-city-of-londons-guildhall-art-gallery/), תאריך גישה 2026-12-24, בלוק "About Guildhall Art Gallery"; [Historic England 1064675](https://historicengland.org.uk/listing/the-list/list-entry/1064675), תאריך גישה 2026-12-24; [City of London Guides – Guildhall: Monthly Tours](https://www.cityoflondonguides.com/tours/guildhall), תאריך גישה 2026-12-24, שדה "WHERE")
- אתר רשמי: https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery
- lat: 51.515852
- lon: -0.092052
- point_type: location
- דיוק/מגבלה: נקודת מבנה. המרה של ה-NGR הרשמי TQ 32485 81384. **הערה:** באותו עמוד מופיע גם "Listing NGR: TQ3249081386", שמתרגם ל-51.515868, -0.091979 — פער של כ-5 מטר בין שני הערכים באותו מסמך רשמי. הערך הנבחר הוא ה-NGR בסעיף "Location" (TQ 32485 81384). דיוק מוצהר ±2 מ' (פעולת EPSG ללא גריד OSTN15), בתוספת אי-הוודאות הפנימית של ~5 מ' בין שני הערכים. הנקודה מייצגת את בניין Guildhall; **כניסת הקהל לגלריה או לסיור לא אומתה בקואורדינטה**.
- מקור נקודתי: Historic England, רשומה 1064675, "National Grid Reference: TQ 32485 81384" ו-"Listing NGR: TQ3249081386"; המרה ל-WGS84 כמפורט בהערה מתודולוגית 2. ([Historic England 1064675](https://historicengland.org.uk/listing/the-list/list-entry/1064675), תאריך גישה 2026-12-24, סעיף "Location")
- מצב ביקור: מפוצל, ואין לאחד אותו:   **(א) Guildhall Art Gallery + London's Roman Amphitheatre — פתוח לקהל, כניסה חינם.** המפעיל: "Admission to Guildhall Art Gallery and London's Roman Amphitheatre is free", עם עידוד להזמין כרטיס כניסה כללי, או כניסה ללא הזמנה ביום הביקור ("just walk-in on the day"). ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24, סעיף "Admission free")   **(ב) Guildhall / Great Hall — לא פתוח לקהל באופן שוטף.** המפעיל מתאר את החלל כזמין להשכרה לאירועים, ולא כחלל ביקור. הגישה הציבורית היחידה שנמצאה היא **סיור חודשי בתשלום**: "We offer regular tours of the City's historic Guildhall... Tours start promptly at 11.00 am and last about an hour. They take place on the day of the Common Council meeting which is monthly except for August and November." המפ […קוצר; המלא בדוח המקור]
- שעות: **לא מאומת בביטחון — ראו gaps.** הראיה היחידה בעמוד הרשמי של הרשות היא עקיפה: בהודעת חג המולד נכתב "Sunday 27 to Wednesday 30 December – regular opening hours (10am-5pm)", שממנה משתמעת פתיחה רגילה 10:00–17:00. הודעות חדר החדשות של אותה רשות אינן עקביות ומפרסמות 10:00–17:00, 10:30–16:30 ו-"Monday - Saturday, 10am - 5pm / Sunday, 12pm - 4pm". ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24, סעיף "Christmas 2026 Opening Hours"; [City of London newsroom – wood engraver](https://news.cityoflondon.gov.uk/multi-award-winning-wood-engraver-guides-art-lovers-through-space-and-time-at-city-of-londons-guildhall-art-gallery/), תאריך גישה 2026-12-24, בלוק "About Guildhall Art Gallery")
- חריגים: מאומת מהעמוד הרשמי: סגירה כל היום ב-24, 25 ו-26 בדצמבר 2026; 27–30 בדצמבר שעות רגילות (10:00–17:00); 31 בדצמבר פתיחה 10:00–16:00; 1 בינואר 2027 סגור כל היום. כמו כן סגירות מיוחדות שפורסמו: 1 בדצמבר 2026, 7 בדצמבר 2026, 16 בינואר 2027 ו-17 בינואר 2027 — סגירה כל היום. הסיורים החינמיים בגלריה אינם מתקיימים ב-28 באוקטובר וב-17 בפברואר בגלל תכנית משפחות מוגברת. ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24, סעיפים "Special Closures", "Christmas 2026 Opening Hours", "Free guided tours") - **price_GBP:** שני מחירים נפרדים, ואין לערבבם:   **גלריה: חינם** — "Admission free" ל-Guildhall Art Gallery ול-London's Roman Amphitheatre; גם בתקשורת הרשמית: "Free admission to the permanent collection". לא נמצא תעריף נפרד לתערוכות מתחלפות, ולכן מחיר לתערוכה = null.   **ס […קוצר; המלא בדוח המקור]
- מחיר: שני מחירים נפרדים, ואין לערבבם:   **גלריה: חינם** — "Admission free" ל-Guildhall Art Gallery ול-London's Roman Amphitheatre; גם בתקשורת הרשמית: "Free admission to the permanent collection". לא נמצא תעריף נפרד לתערוכות מתחלפות, ולכן מחיר לתערוכה = null.   **סיור Guildhall: £15 לאדם** — "The tour costs £15 per person and you need to book in advance". ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24, סעיף "Admission free"; [City of London newsroom](https://news.cityoflondon.gov.uk/multi-award-winning-wood-engraver-guides-art-lovers-through-space-and-time-at-city-of-londons-guildhall-art-gallery/), תאריך גישה 2026-12-24, בלוק "About Guildhall Art Gallery"; [City of London Guides – Guildhall: Monthly Tours](https://www.cityoflondonguides.com/tours/guildhall),  […קוצר; המלא בדוח המקור]
- הזמנה: **גלריה: אין חובת הזמנה** — "visitors are encouraged to book a general admission ticket... or just walk-in on the day". הסיורים החינמיים בגלריה (שניים ביום, 12:15 ו-13:15, באורך 30–45 דק') אינם דורשים הזמנה: "No booking is required", והם ליחידים ולא לקבוצות.   **סיור Guildhall: חובת הזמנה מראש** — "you need to book in advance", ויש להביא אישור הזמנה ותעודה מזהה ביום הסיור. ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24, סעיפים "Admission free" ו-"Free guided tours"; [City of London Guides – Guildhall: Monthly Tours](https://www.cityoflondonguides.com/tours/guildhall), תאריך גישה 2026-12-24)
- נגישות: חלקי. העמוד הרשמי מציין שהגלריה שואפת לנגישות רחבה, ומפנה למסמכים להורדה: "Guildhall Art Gallery Floor Plan PDF", "Guildhall Art Gallery Access Guide PDF" ו-"Guildhall Art Gallery Visual Map PDF", וכן קישור "Find out more about accessibility at Guildhall". **המסמכים והעמוד הייעודי לא נפתחו**, ולכן פרטי נגישות קונקרטיים (רמפות, מעליות, שירותים נגישים) אינם מאומתים. מאומת: לוקרים בשעות הפתיחה תמורת פיקדון £1 מוחזר (מקסימום 32×53×42 ס"מ); ה-cloakroom אינו מאויש למעט באירועים מיוחדים והאחריות אינה של הרשות. ([Visit Guildhall Art Gallery](https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery), תאריך גישה 2026-12-24, סעיפים "Accessibility" ו-"Lockers")
- recheck_before_visit: כן — חובה, בעדיפות גבוהה בגלל אי-הוודאות בשעות. יש לבדוק מחדש: שעות הפתיחה הרגילות ליום הביקור (המקורות הרשמיים סותרים), הסגירות המיוחדות, מועד הסיור החודשי של Guildhall (רק בימי ישיבת Common Council, לא באוגוסט ובנובמבר — כלומר **זמינות הסיור אינה ניתנת להסקה** לכל תאריך), והאם חלקי המתחם (קריפטות) סגורים. קישורי המפעיל לבדיקה: https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery ו-https://www.cityoflondonguides.com/tours/guildhall
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.cityoflondon.gov.uk/things-to-do/attractions-museums-entertainment/guildhall-art-gallery/visit-guildhall-art-gallery — "Admission free" (חינם לגלריה ולאמפיתיאטרון הרומי, עידוד הזמנה או walk-in), "Special Closures" (1.12.2026, 7.12.2026, 16–17.1.2027), "Christmas 2026 Opening Hours" (סגור 24–26.12, 27–30.12 שעות רגילות 10:00–17:00, 31.12 10:00–16:00, 1.1.2027 סגור), "Free guided tours" (12:15 ו-13:15, Tuesday–Sunday, ללא הזמנה, לא ב-28.10 ו-17.2), "Accessibility" (מסמכי PDF, לא נפתחו), "Lockers" (£1 פיקדון). תומך בכניסה חינם, בסגירות, בסיורים ובנגישות חלקית. תאריך גישה 2026-12-24.   - https://www.guildhall.cityoflondon.gov.uk/spaces/great-hall — "Guildhall's largest space is meant to impress", "available for daytime, evening and all-day hire", "Max Capacities", "Our other spaces". תומך בכך ש-Great Hall מוצג כחלל להשכרה ולא כאטרקציה פתוחה. תאריך גישה 2026-12-24.   - https://w […קוצר; המלא בדוח המקור]
- פערים: - **סתירה לא מוכרעת בשעות הפתיחה של הגלריה.** ארבעה נוסחים רשמיים של City of London: (1) "regular opening hours (10am-5pm)" בעמוד הביקור; (2) "Monday to Sunday, 10am to 5pm (last admission 4.45pm)" בהודעה אחת; (3) "Monday to Sunday, 10:30am to 4:30pm" בהודעות אחרות; (4) "Monday - Saturday, 10am - 5pm; Sunday, 12pm - 4pm" בהודעה נוספת. ייתכנו הבדלי תוקף בין ההודעות, אך **לא ניתן לקבוע מהמקורות מהי השעה התקפה**, ולא הוכרע.   - **שעות סותרות גם לגבי ימי ראשון:** "Monday to Sunday" מול "Sunday 12pm - 4pm" — פער מהותי.   - **ישות מעורבת:** הזהות "גילדהול והגלריה לאמנות" מאחדת בניין שאינו פתוח לקהל באופן שוטף עם גלריה חינמית פתוחה. יש להתייחס אליהן בנפרד בכל תוכן מדריך; איחודן כשדה ביקור אחד ייצור מידע מטעה.   - **קואורדינטה:** שני ערכי NGR שונים באותו עמוד רשמי, בפער ~5 מ'. כמו כן אין קואורדינטת כניסה מאומתת.   - **תחבורה:** רק "חמש דקות הליכה מבנק אנגליה" — ללא מידע על רכבת תחתית או אוטובוסי […קוצר; המלא בדוח המקור]
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0006 | האמפיתיאטרון הרומי בגילדהול | London's Roman Amphitheatre
- שם בעברית ובאנגלית: האמפיתיאטרון הרומי בגילדהול | London's Roman Amphitheatre
- זהות/סיווג: שרידי האמפיתיאטרון הרומי של לונדון, משומרים וממוקמים בקומת המרתף של גלריית גילדהול (Guildhall Art Gallery); אתר בניהול קורפוריישן אוף לונדון. אינו אתר עצמאי נפרד מבחינת כניסה — הוא חלק ממתחם גלריית גילדהול.
- שמות חלופיים: London's Roman Amphitheatre; Roman Amphitheatre & Undercroft Gallery; האמפיתיאטרון הרומי בגילדהול
- אזור: Guildhall Yard, City of London (ה-Square Mile); borough: City of London
- כתובת: Guildhall Yard, London EC2V 5AE (כניסת הקהל דרך גלריית גילדהול)
- אתר רשמי: 
- lat: 51.5155115
- lon: -0.0914071
- point_type: location (מרכז מבנה — לא כניסה)
- דיוק/מגבלה: מרכז הפוליגון של מבנה הגלריה ב-OSM (way 156172966, tourism=gallery). דיוק מוערך כ-10–30 מ'. קואורדינטת כניסה אינה מאומתת.
- מקור נקודתי: OpenStreetMap / Nominatim — https://nominatim.openstreetmap.org/search?q=Guildhall+Art+Gallery+London&format=jsonv2&addressdetails=1&limit=3 (נפתח בדפדפן; display_name: "Guildhall Art Gallery, Guildhall Yard, Bank, City of London ... EC2V 5AE")
- מצב ביקור: פתוח לקהל; הכניסה חינם וכוללת את האמפיתיאטרון. המקור הרשמי: "Admission to Guildhall Art Gallery and London's Roman Amphitheatre is free".
- שעות: 10:00–17:00, יום ראשון עד שבת (Mon–Sun). שעות אלו מופיעות כ"regular opening hours (10am-5pm)" בעמוד הביקור הרשמי, ובאופן מפורש "Monday to Sunday, 10am to 5pm" בהודעת העיתונות הרשמית של הקורפוריישן.
- חריגים: סגירות מיוחדות לפי העמוד הרשמי: 1 בדצמבר 2026, 7 בדצמבר 2026, 16 בינואר 2027, 17 בינואר 2027 — סגור כל היום. חגים 2026/27: 24–26 בדצמבר סגור; 27–30 בדצמבר שעות רגילות; 31 בדצמבר 10:00–16:00; 1 בינואר 2027 סגור. סיורים מודרכים חינם לא יתקיימו ב-28 באוקטובר וב-17 בפברואר (לפי העמוד הרשמי). price_GBP: 0 (כניסה חינם; כלולה בכרטיס הכניסה לגלריית גילדהול). אין תערוכה בתשלום נפרדת לאמפיתיאטרון במקורות שנבדקו.
- מחיר: 0 (כניסה חינם; כלולה בכרטיס הכניסה לגלריית גילדהול). אין תערוכה בתשלום נפרדת לאמפיתיאטרון במקורות שנבדקו.
- הזמנה: לא חובה — "visitors are encouraged to book a general admission ticket ... or just walk-in on the day". סיורים מודרכים חינם (12:15 ו-13:15, שלישי–ראשון) ללא הזמנה, למבקרים בודדים.
- נגישות: "There is one step-free entrance to the Gallery and Amphitheatre. The doors are automatic"; מעליות לכל קומה; דלפק נגיש; מדריך נגישות רשמי ב-PDF (Guildhall Art Gallery and London's Roman Amphitheatre Accessibility Guide).
- recheck_before_visit: לבדוק שעות, סגירות חריגות והזמנת כרטיס בעמוד הרשמי סמוך לביקור —
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): 
- פערים: (1) סתירה לגבי שעת הכניסה האחרונה: 16:30 ("last admission, 4.30pm", הודעת עיתונות רשמית מ-2026-01-05) מול 16:45 ("Last entry 4:45pm", עמוד ההכוונה העירוני onecitylondon, עדכון 2023). לא הכרעתי. (2) קואורדינטת כניסה מדויקת לאמפיתיאטרון/גלריה לא אומתה — הקואורדינטה היא מרכז מבנה. (3) אישור ימי הפתיחה (Mon–Sun) מגיע מהודעת עיתונות ולא מעמוד הביקור עצמו, שאינו מפרט ימים. (4) לא נמצא מקור רשמי לשעות נפרדות לאמפיתיאטרון לעומת הגלריה.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0007 | מוזיאון לונדון / מרכז המורשת העירונית | London Museum
- שם בעברית ובאנגלית: מוזיאון לונדון / מרכז המורשת העירונית | London Museum
- זהות/סיווג: London Museum — המוזיאון העירוני של לונדון בביתו החדש בשוק General Market בסמית'פילד. האתר פתוח לקהל (העמוד הרשמי מסומן "Now open"); מועד הפתיחה 28 בנובמבר 2026 פורסם רשמית מראש. זהו אתר נפרד מ-London Museum Docklands (כתובת ושעות שונות).
- שמות חלופיים: London Museum; London Museum Smithfield; Museum of London (השם הקודם, לפני המעבר)
- אזור: Smithfield, City of London; borough: City of London
- כתובת: Smithfield, London EC1A 9AG. הכניסות הראשיות לפי המקור הרשמי: West Smithfield ו-Charterhouse Street.
- אתר רשמי: 
- lat: 51.5186844
- lon: -0.1032715
- point_type: location (מרכז שטח/מבנה — לא כניסה)
- דיוק/מגבלה: מרכז הפוליגון של רשומת OSM בשם "London Museum Smithfield" (way 1546132387, landuse=construction). דיוק מוערך כ-±50–100 מ'; קואורדינטות הכניסות (West Smithfield / Charterhouse Street) אינן מאומתות.
- מקור נקודתי: OpenStreetMap / Nominatim — https://nominatim.openstreetmap.org/search?q=London+Museum+Smithfield&format=jsonv2&addressdetails=1&limit=4 (נפתח בדפדפן)
- מצב ביקור: פתוח לקהל; הגלריות הקבועות חינם. הכניסה הראשית נגישה ונטולת מדרגות.
- שעות: יום ראשון–חמישי 10:00–18:00; שישי ושבת 10:00–23:00 (late nights). כך בעמוד הביקור ובעמוד הבית של האתר.
- חריגים: סגור ב-24, 25 ו-26 בדצמבר 2026. ביום שישי 1 בינואר 2027 ובשבת 2 בינואר 2027 ייסגר ב-18:00, והלילות המאוחרים חוזרים ביום שישי 8 בינואר 2027. (לפי עמודי הביקור הרשמיים.) price_GBP: 0 לגלריות הקבועות ("General admission to London Museum is free"). תערוכות מתחלפות ואירועים בתשלום — מחיר לא פורט במקורות שנבדקו, לכן null.
- מחיר: 0 לגלריות הקבועות ("General admission to London Museum is free"). תערוכות מתחלפות ואירועים בתשלום — מחיר לא פורט במקורות שנבדקו, לכן null.
- הזמנה: הזמנת כרטיס כניסה חינם מומלצת מראש ("we strongly recommend booking an admission ticket in advance"), אך יש גם כרטיסים בכניסה ("Walk-up tickets are also available").
- נגישות: שתי הכניסות הראשיות (West Smithfield ו-Charterhouse Street) נטולות מדרגות עם דלתות אוטומטיות בחיישן; תאי שירותים לכל המגדרים, שירותים נגישים וחליפת תינוקות בשתי הקומות; מתקן Changing Places בקומת הקרקע ליד כניסת West Smithfield עם מעלון תקרה ומתקן החתלה מתכוונן.
- recheck_before_visit: לבדוק שעות, סגירות חגים והזמנת כרטיס בעמוד הרשמי סמוך לביקור —
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): 
- פערים: (1) סתירה/פער במיקום: מקור מפה חלופי (אינדקס מקומות מקומי, לא מפה שנפתחה) מצביע על 51.5187514 / -0.1042488 — כ-70 מ' מערבית לרשומת OSM. לא הכרעתי; יש לאמת כניסה מול מפה סופית. (2) פער מיקוד: OSM מחזיר EC1A 9LH, האתר הרשמי מפרט EC1A 9AG. המקור הרשמי עדיף, אך הפער לא מיושב. (3) הרשומה ב-OSM מתויגת landuse=construction, מה שמחליש את אמינותה כנקודת מבנה. (4) מחיר תערוכות מתחלפות לא נמצא. (5) קואורדינטות הכניסות לא אומתו.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0008 | מוזיאון המיתרידאום של לונדון | London Mithraeum
- שם בעברית ובאנגלית: מוזיאון המיתרידאום של לונדון | London Mithraeum
- זהות/סיווג: London Mithraeum Bloomberg SPACE — מקדש מיתרס הרומי ושרידיו, מוצג לציבור בשטח מטה בלומברג באירופה; מתחם תרבות הכולל את המקדש, ממצאים רומיים והזמנות אמנות עכשווית.
- שמות חלופיים: London Mithraeum; London Mithraeum Bloomberg SPACE; Temple of Mithras
- אזור: 12 Walbrook, City of London (סמוך ל-Bloomberg Arcade ולשוק Leadenhall); borough: City of London
- כתובת: 12 Walbrook, London EC4N 8AA
- אתר רשמי: 
- lat: 51.5123791
- lon: -0.0906755
- point_type: location (מרכז פוליגון השרידים — לא כניסה)
- דיוק/מגבלה: מרכז הפוליגון של רשומת OSM (way 512846335, historic=ruins) בשם London Mithraeum, כתובת 12 Walbrook EC4N 8AA. דיוק מוערך כ-10–30 מ'. קואורדינטת הכניסה ב-12 Walbrook אינה מאומתת בנפרד.
- מקור נקודתי: OpenStreetMap / Nominatim — https://nominatim.openstreetmap.org/search?q=London+Mithraeum&format=jsonv2&addressdetails=1&limit=3 (נפתח בדפדפן)
- מצב ביקור: פתוח לקהל, כניסה חינם. "Pre-booked tickets are not required but ... we encourage visitors to book a free ticket".
- שעות: שלישי–שבת 10:00–18:00; ראשון 12:00–17:00; יום רביעי בתקופת הלימודים 12:30–18:00; יום חמישי הראשון של החודש 10:00–20:00. סגור בימי שני.
- חריגים: סגור בחג המולד ובחגי הבנק של השנה החדשה ("Closed Mondays, Christmas & New Year bank holidays"). תאריכים מדויקים לעונת 2026/27 לא פורטו במקור. price_GBP: 0 (כרטיס חינם; "book a free ticket")
- מחיר: 0 (כרטיס חינם; "book a free ticket")
- הזמנה: לא חובה אך מומלץ להזמין כרטיס חינם מראש. כניסה לחוויית המקדש מתקיימת כל 20 דקות — בשעה עגולה, ב-20 דקות ובשעה פחות 20. הביקור עצמאי (self-guided).
- נגישות: כניסה נטולת מדרגות ומעלית לכל הקומות; כל הקומות מתאימות לכיסא גלגלים; שירותים נגישים בקומת הקרקע; בעלי חיים מסייעים מתקבלים; מקומות ישיבה; חוברת בכתב גדול וכתב ברייל; סיור מתואר בקול; תמלילים מודפסים. הכניסה למקדש בתאורה נמוכה עם ערפל וקול.
- recheck_before_visit: לבדוק שעות, סגירות חג והזמנת כרטיס חינם בעמוד הרשמי סמוך לביקור —
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): 
- פערים: (1) "יום רביעי בתקופת הלימודים" — לא נמצא מקור המפרט את תאריכי תקופת הלימודים שבהם חלות השעות החריגות. (2) תאריכי סגירת חגי חג המולד/השנה החדשה לעונת 2026/27 לא פורטו. (3) קואורדינטת הכניסה המדויקת לא אומתה — הקואורדינטה היא מרכז פוליגון השרידים.
- סטטוס בדוח המקור: supported
- **proposed_status: supported**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0009 | גשר המילניום | Millennium Bridge
- שם בעברית ובאנגלית: גשר המילניום | Millennium Bridge
- זהות/סיווג: גשר הולכי רגל מעל התמזה, בבעלות ובניהול City Bridge Foundation (אחד מחמשת הגשרים שבאחזקתה). מחבר בין הסיטי של לונדון ליד קתדרלת סנט פול לבין Tate Modern בבנקסייד. אינו אטרקציה עם כרטיס או כניסה נפרדת — מעבר ציבורי.
- שמות חלופיים: Millennium Bridge; Millennium Footbridge; גשר המילניום
- אזור: חוצה את התמזה; בצפון City of London (Peter's Hill / St Paul's), בדרום Bankside, London Borough of Southwark
- כתובת: null — אין כתובת רשמית לגשר. גישה מצפון מרציף Peter's Hill ליד קתדרלת סנט פול, ומדרום מרציף Bankside ליד Tate Modern (לפי תיאור הקישור בדף הרשמי של City Bridge Foundation).
- אתר רשמי: 
- lat: 51.5098883
- lon: -0.0985076
- point_type: waypoint (אמצע הגשר — לא כניסה)
- דיוק/מגבלה: מרכז הגיאומטריה של רשומת OSM (way 659424463, man_made=bridge) בשם Millennium Bridge. זוהי נקודת אמצע המעבר מעל הנהר; נקודות הקצה/הכניסה בשני הגדות אינן מאומתות בקואורדינטה.
- מקור נקודתי: OpenStreetMap / Nominatim — https://nominatim.openstreetmap.org/search?q=Millennium+Bridge+London&format=jsonv2&addressdetails=1&limit=3 (נפתח בדפדפן)
- מצב ביקור: פתוח לקהל, ללא תשלום, מעבר הולכי רגל. לפי עמוד העבודות הרשמי של City Bridge Foundation, נכון לתאריך הבדיקה: "Millennium Bridge — No major works or closures."
- שעות: null — לא נמצא מקור רשמי שמפרט שעות פתיחה או פעילות 24 שעות. טענות על "open 24 hours" נמצאו רק בדפי צד שלישי, ולכן אינן מאומתות.
- חריגים: אין עבודות או סגירות מתוכננות ל-Millennium Bridge לפי עמוד "Bridge works and closures" הרשמי בתאריך הבדיקה (באותו עמוד מופיעות עבודות מתוכננות ל-Tower Bridge ול-Blackfriars Bridge, לא למילניום). price_GBP: 0 (מעבר חופשי; אין כרטיס)
- מחיר: 0 (מעבר חופשי; אין כרטיס)
- הזמנה: null — אין הזמנה ואין כרטיס; לא נמצא מקור רשמי שמתייחס לכך במפורש.
- נגישות: null — לא נמצא מקור רשמי שמאמת נגישות (נטול מדרגות / רמפות) לגשר.
- recheck_before_visit: לבדוק עבודות וסגירות בעמוד הרשמי סמוך לביקור —
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): 
- פערים: (1) שעות פעילות/24 שעות — לא אומתו ממקור רשמי; כל הטענות הן מדפי צד שלישי. (2) נגישות הגשר לא אומתה ממקור רשמי. (3) תחבורה ציבורית סמוכה לא אומתה ממקור רשמי. (4) קואורדינטות נקודות הקצה/כניסה בשני הגדות לא אומתו — הקואורדינטה היא אמצע הגשר. (5) אין כתובת רשמית.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0010 | תיאטרון הגלוב של שייקספיר | Shakespeare's Globe
- שם בעברית ובאנגלית: תיאטרון הגלוב של שייקספיר | Shakespeare's Globe
- זהות/סיווג: Shakespeare's Globe — מתחם תיאטרון בגדה הדרומית של התמזה הכולל שני תיאטראות: Globe Theatre (באוויר הפתוח) ו-Sam Wanamaker Playhouse (מקורה), וכן תערוכה, חנות, בית קפה ומסעדה. מנוהל בידי The Shakespeare Globe Trust.
- שמות חלופיים: Shakespeare's Globe; The Globe; Globe Theatre; תיאטרון הגלוב
- אזור: Bankside, London Borough of Southwark (רובע סאת'רק)
- כתובת: 21 New Globe Walk, Bankside, London SE1 9DT
- אתר רשמי: 
- lat: 51.5081214
- lon: -0.0971864
- point_type: location (מרכז מבנה — לא כניסה)
- דיוק/מגבלה: מרכז היחס (relation 1239793, amenity=theatre) של Shakespeare's Globe ב-OSM, כתובת 21 New Globe Walk SE1 9DT. דיוק מוערך כ-10–30 מ'. קואורדינטת הכניסה מ-New Globe Walk לא אומתה בנפרד.
- מקור נקודתי: OpenStreetMap / Nominatim — https://nominatim.openstreetmap.org/search?q=Shakespeare%27s+Globe+London&format=jsonv2&addressdetails=1&limit=3 (נפתח בדפדפן)
- מצב ביקור: פתוח לקהל, אך הכניסה ל-Globe Theatre היא רק במסגרת סיור מודרך או הצגה: "Globe Theatre — Open at specific times for tours and performances. Pre-booking essential." החנות פתוחה לקהל ללא כרטיס.
- שעות: אין שעות פתיחה אחידות לאתר. לפי העמוד הרשמי: Globe Theatre נפתח בשעות משתנות לפי סיורים והצגות, עם חובת הזמנה מראש; החנות ב-New Globe Walk פתוחה ראשון–שבת 10:00–17:00; קופות: שני–שישי 11:00–18:00, שבת 10:00–18:00, ראשון 10:00–17:00. סיורי Globe Theatre Guided Tour מוצעים "Daily".
- חריגים: null — לא נמצאו בעמודים שנבדקו חריגי חגים או סגירות עונתיות לסיורים. price_GBP: כניסה בתשלום, אין כניסה חינם כללית. סיור מודרך כולל תערוכה: מבוגר £31 (כולל עמלת הזמנה של £3 להזמנה), מתחת ל-16 £14; הטווח המוצג בדף האירוע הוא £26–£31. זהו מחיר כרטיס סיור/תערוכה, לא מחיר כניסה חופשית.
- מחיר: כניסה בתשלום, אין כניסה חינם כללית. סיור מודרך כולל תערוכה: מבוגר £31 (כולל עמלת הזמנה של £3 להזמנה), מתחת ל-16 £14; הטווח המוצג בדף האירוע הוא £26–£31. זהו מחיר כרטיס סיור/תערוכה, לא מחיר כניסה חופשית.
- הזמנה: חובה להזמין מראש עבור התיאטרון ("Pre-booking essential"); הסיור הוא באירוע עם תאריכים ושעות לבחירה.
- נגישות: שני התיאטראות והסיורים המודרכים נגישים לכיסא גלגלים ("Both of our theatres and our guided tours are wheelchair accessible"); מעלית לתיאטראות מימין לדלפק הקבלה; שני מקומות לכיסא גלגלים ב-Globe Theatre — פלטפורמה ב-Yard ותאי Boxes ב-Middle Gallery; תוכנית Access Scheme, הצגות מותאמות (BSL, מתואר בקול, Relaxed, Captioned). עם זאת, מסלול הסיור כולל מדרגות ומתקיים בחוץ, ויש ארבע או שמונה קומות מדרגות בין מפלסים (עם מעלית בכפוף לתפעול).
- recheck_before_visit: לבדוק שעות סיורים, זמינות כרטיסים ומחירים בעמודים הרשמיים סמוך לביקור —
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): 
- פערים: (1) אין לוח שעות יומי מפורש לסיורים — רק "Daily" ו"שעות משתנות", ולכן לא ניתן לקבוע שעות לפי ימים. (2) לא נמצאו חריגי חגים או סגירות עונתיות בעמודים שנבדקו — ייתכן שהם מפורסמים רק בעמוד ההזמנה הדינמי. (3) מחיר כרטיס תערוכה בלבד (ללא סיור) לא אומת. (4) קואורדינטת הכניסה מ-New Globe Walk לא אומתה — הקואורדינטה היא מרכז המבנה.
- סטטוס בדוח המקור: partial סיכום מזהים שנבדקו (5 מתוך 5 שהוקצו): PLACE-0006 — האמפיתיאטרון הרומי בגילדהול — partial PLACE-0007 — London Museum — partial PLACE-0008 — London Mithraeum — supported PLACE-0009 — Millennium Bridge — partial PLACE-0010 — Shakespeare's Globe — partial מזהים חסרים: אין. כל חמשת המזהים במשימה A02 נבדקו. חסמים עיקריים שנתקלתי בהם (ליתר דיוק ולא לניחוש): שירותי גיאוקודינג ציבוריים (Nominatim API, Photon, Overpass API, אתר OpenStreetMap) חסמו גישה ישירה בגלל robots או עומס שרת. לכן קואורדינטות OSM נשלפו דרך דפדפן אמיתי שפתח את שירות Nominatim, ולא בהנחה. לא ניתן היה לשלוף צמתי entrance מתוך OSM (Overpass החזיר 406/overloaded), ולכן באף אחד מהמזהים אין קואורדינטת כניסה מאומתת; כל הקואורדינטות הן נקודות מבנה/אמצע גשר, וסומנו בהתאם ב-point_type ובשדה accuracy. שלושה מעמודי המקור שניסיתי (עמוד האמפיתיאטרון ב-cityoflondon.gov.uk, עמוד הנגישות של London Museum, עמוד "Plan your visit" של גלר […קוצר; המלא בדוח המקור]
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0011 | ארמון ווסטמינסטר – הביג בן והפרלמנט
- שם בעברית ובאנגלית: ארמון ווסטמינסטר – הביג בן והפרלמנט
- זהות/סיווג: Palace of Westminster (UK Parliament). The Parliament page names it as the Palace of Westminster.
- שמות חלופיים: Houses of Parliament; Big Ben/Elizabeth Tower (a tower within the complex, not a separate venue).
- אזור: Westminster. Borough: not verified (null).
- כתובת: Ticket office at Portcullis House, Victoria Embankment, London SW1A 2LW. This is the ticket office, not a verified visitor entrance. Visitor entrance: null.
- אתר רשמי: https://www.parliament.uk/visiting/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open to the public via tours, debates and committees. Tower interior: null (the page offers only a virtual tour).
- שעות: null (not on the opened page).
- חריגים: A Family Day is listed for Sat 13 Feb 2027, 9:30–18:00. Holiday closures: null. - price_GBP: null (the page says "read our information on pricing").
- מחיר: null (the page says "read our information on pricing").
- הזמנה: Most tours can be booked online or at the ticket office. Advance booking is recommended. Photo ID may be requested on entry if you have no Parliamentary pass. Debates and committees are open to visitors.
- נגישות: A disability-access page exists but was not opened. Details: null.
- recheck_before_visit: tours, prices, hours, ID rules, sitting-day closures. https://www.parliament.uk/visiting/
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.parliament.uk/visiting/ — supports visit options, ticket office address, ID, booking and the Family Day date.   - https://www.parliament.uk/about/living-heritage/building/palace/architecture/key-dates-fire1834-to-present/ — historical key dates only. No visitor data.   - https://www.parliament.uk/about/living-heritage/building/palace/big-ben/facts-figures/ — tower facts only. No visitor data.
- פערים: hours, price, entrance location, coordinates, borough, transport, accessibility details, tower-climb access. Six other starting links were not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0012 | מנזר ווסטמינסטר
- שם בעברית ובאנגלית: מנזר ווסטמינסטר
- זהות/סיווג: Westminster Abbey. The official page shows the address as "Dean's Yard, London SW1P 3PA".
- שמות חלופיים: null
- אזור: Westminster. Borough: null.
- כתובת: Visitor entry is the North Entrance on Parliament Square (the page states this). A street address for that door: null. The shop is at Broad Sanctuary, SW1P 3JS, which is not an entrance.
- אתר רשמי: https://www.westminster-abbey.org/visit-us
- lat: null
- lon: null
- point_type: null (the entrance is named, but no coordinates were verified).
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open. Sunday is for services only.
- שעות: Daily 9:30–16:30 (last entry 15:30). Saturday 9:00–16:00 (last entry 15:00). Sunday: services. The page is internally ambiguous ("Daily" and "Saturday" overlap), and no per-weekday table was seen.
- חריגים: Seasonal and bank-holiday hours are on a separate page that was not opened (null). Today's status: null. - price_GBP: null. Free for members and for registered disabled visitors plus one companion.
- מחיר: null. Free for members and for registered disabled visitors plus one companion.
- הזמנה: Advance booking is highly recommended for busy periods.
- נגישות: Step-free via the North Door, the Great West Door and the Dean's Yard cloister entrance. The Lady Chapel and the tombs of Elizabeth I, Mary I and Mary Queen of Scots have 12 steps. The Shrine of St Edward is not open to the general public except for worship and some guided tours (10 steps). Wheelchairs can be borrowed free. Phone +44 (0)20 7222 5152.
- recheck_before_visit: hours, bank-holiday hours, prices, services, closures. https://www.westminster-abbey.org/visit-us
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.westminster-abbey.org/visit-us — supports all fields above.
- פערים: coordinates, borough, price, holiday hours, visit duration. The six history pages were not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0013 | חדרי המלחמה של צ'רצ'יל
- שם בעברית ובאנגלית: חדרי המלחמה של צ'רצ'יל
- זהות/סיווג: Churchill War Rooms, run by IWM.
- שמות חלופיים: Cabinet War Rooms (named on the page as the historic part). The site includes the Churchill Museum.
- אזור: Westminster. Borough: null.
- כתובת: Clive Steps, King Charles Street, London SW1A 2AQ. The page also recommends the front entrance via Birdcage Walk (by St James's Park) for visitors with mobility issues. Coordinates: null.
- אתר רשמי: https://www.iwm.org.uk/visits/churchill-war-rooms/whats-here
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open.
- שעות: Daily 9:30–18:00 (last entry 17:00).
- חריגים: Closed 24–26 December, so closed today. Other closures: null. - price_GBP: Adults £34. Members and under-fives free. Other tiers: null. This is the page price on 2026-12-24.
- מחיר: Adults £34. Members and under-fives free. Other tiers: null. This is the page price on 2026-12-24.
- הזמנה: A booking link is present. Whether it is mandatory: null.
- נגישות: Wheelchair accessible throughout once inside. Some areas have low lighting. Audio guide included.
- recheck_before_visit: price, hours, holiday closures. https://www.iwm.org.uk/visits/churchill-war-rooms/whats-here
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.iwm.org.uk/visits/churchill-war-rooms/whats-here — supports all fields above.
- פערים: coordinates, transport, borough, whether booking is mandatory, step-free route detail. Five history pages were not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0014 | הגלריה הלאומית לפורטרטים
- שם בעברית ובאנגלית: הגלריה הלאומית לפורטרטים
- זהות/סיווג: National Portrait Gallery.
- שמות חלופיים: NPG
- אזור: St Martin's Place, near Leicester Square. Borough: null.
- כתובת: St Martin's Place, London WC2H 0HE. The main entrance is at Ross Place (street number: null).
- אתר רשמי: https://www.npg.org.uk/visit/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open. A separate adjoining building: not stated.
- שעות: Sun–Thu 10:30–18:00 (last entry 17:30). Fri and Sat 10:30–21:00. The page text on Friday and Saturday is fragmentary.
- חריגים: Holiday closures: null. Today's status: null. - price_GBP: Free. Some exhibitions are charged (amounts: null).
- מחיר: Free. Some exhibitions are charged (amounts: null).
- הזמנה: Free advance booking is recommended, not mandatory.
- נגישות: All entrances are step-free. For wheelchair users, taxis should drop off at Orange Street and Charing Cross Road, then use the Ross Place entrance. Prams and buggies are accessible.
- recheck_before_visit: hours, holiday closures, exhibition prices. https://www.npg.org.uk/visit/
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.npg.org.uk/visit/ — supports all fields above.
- פערים: coordinates, borough, holiday hours, visit duration, renovation or seasonal notes. The Shakespeare, about, Purcell and RIBA links were not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0015 | הגלריה הלאומית
- שם בעברית ובאנגלית: הגלריה הלאומית
- זהות/סיווג: National Gallery, Trafalgar Square.
- שמות חלופיים: null
- אזור: Trafalgar Square. Borough: null.
- כתובת: Entrance via the Sainsbury Wing, Trafalgar Square, London WC2N 5DN (the page says the main entrance for everyone is the Sainsbury Wing).
- אתר רשמי: https://www.nationalgallery.org.uk/visiting/plan-your-visit
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open, but closed today.
- שעות: Daily 10:00–18:00. Fridays until 21:00.
- חריגים: Closed 24–26 December and 1 January. Closed today (24 Dec 2026). - price_GBP: General admission free (donations welcome). Some exhibitions are charged (amounts: null).
- מחיר: General admission free (donations welcome). Some exhibitions are charged (amounts: null).
- הזמנה: A free ticket gives fast-track entry. Walk-up entry is available. Groups of more than 7 must book. Accessibility visits: phone 020 7747 2885.
- נגישות: Accessible and ambulant toilets near all entrances. Other details were on a separate page that was not opened (null).
- recheck_before_visit: hours, holiday closures, exhibition prices. https://www.nationalgallery.org.uk/visiting/plan-your-visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.nationalgallery.org.uk/visiting/plan-your-visit — supports all fields above.
- פערים: coordinates, borough, transport, accessibility details, visit duration. The Arnolfini and building-history links were not opened.
- סטטוס בדוח המקור: partial ## Summary - Checked, partial (5): PLACE-0011, 0012, 0013, 0014, 0015. - Blocked: none. - Missing for all five: coordinates and point_type, borough, and map-source verification. - Unopened starting links: all history, architecture, collection and third-party pages. - Contradiction or uncertainty: PLACE-0012 hours wording is ambiguous.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0016 | קורטולד גלרי | The Courtauld Gallery
- שם בעברית ובאנגלית: קורטולד גלרי | The Courtauld Gallery
- זהות/סיווג: The Courtauld Gallery, גלריית הציבור של Courtauld Institute of Art, בתוך Somerset House (https://courtauld.ac.uk/gallery/). זהו מקום נפרד עם כרטיס וקופה משלו, בתוך מתחם משותף (PLACE-0017). ה-Institute נכנס ל-North Wing ב-1989 (somersethouse.org.uk/about-us/history).
- שמות חלופיים: "The Courtauld"; "Courtauld Gallery". המקור משתמש גם ב"Courtauld Institute of Art" למוסד האקדמי.
- אזור: Strand, מרכז לונדון. ה-borough לא נקבע (null); לא נפתח מקור רשמי שמציין אותו.
- כתובת: The Courtauld Institute of Art, Somerset House, Strand, London WC2R 0RN. הגלריה והקפה נגישים ישירות דרך כניסת Strand של Somerset House (courtauld.ac.uk/gallery/plan-your-visit/). זו כתובת קהל, לא כתובת הנהלה.
- אתר רשמי: https://courtauld.ac.uk/gallery/
- lat: null
- lon: null
- point_type: null (נקודת כניסה לא נקבעה)
- דיוק/מגבלה: null
- מקור נקודתי: null. אין מקור מפה פתוח. כניסת קהל: Strand entrance (טקסטואלית), קואורדינטה לא מאומתת.
- מצב ביקור: פתוח לציבור, בכרטיס (plan-your-visit).
- שעות: ימים א'–ש' 10:00–18:00, כניסה אחרונה 17:15 (plan-your-visit). Somerset House מציג 10:00–18:00 לגלריה (somersethouse.org.uk/visit-us).
- חריגים: 24.12.2026 פתוח 10:00–15:00, כניסה אחרונה 14:00. 25–26.12 סגור. 31.12 10:00–15:00, כניסה אחרונה 14:00. 1.1.2027 12:00–18:00, כניסה אחרונה 17:15. עונתיות או שיפוצים: לא נמצא מידע (null). בקומה 3 יש LVMH Great Room (עמוד Manet). תצוגות Ella Walker בכניסה ובאולם הכרטוס פטורות מכרטיס (courtauld.ac.uk/gallery/). - price_GBP: אוסף קבוע, מבוגר 19+ £16 או £14. הטבלה בעמוד מציגה שתי שורות "Adult (19+)" בלי הסבר להבדל, ולכן זו אי-ודאות. בני 18 ומטה, סטודנטים, Universal/Pension Credit ובעלי חברות: חינם. תערוכת Salman Toor + אוסף: £18 עם תרומה, £16 בלי. התערוכה בין 2.10.2026 ל-10.1.2027.
- מחיר: אוסף קבוע, מבוגר 19+ £16 או £14. הטבלה בעמוד מציגה שתי שורות "Adult (19+)" בלי הסבר להבדל, ולכן זו אי-ודאות. בני 18 ומטה, סטודנטים, Universal/Pension Credit ובעלי חברות: חינם. תערוכת Salman Toor + אוסף: £18 עם תרומה, £16 בלי. התערוכה בין 2.10.2026 ל-10.1.2027.
- הזמנה: כרטיסים מקוונים; כרטיסי אוסף קבוע זמינים גם בקופה מדי יום. הגלריה, החנות והקפה ללא מזומן. חובת סיור: אין.
- נגישות: קיים עמוד "Gallery Accessibility", אך תוכנו לא נפתח (null). כרטיס Disabled Companion חינם. מייל: galleryinfo@courtauld.ac.uk.
- recheck_before_visit: שעות, חריגי חג, מחירים ותערוכות. קישור: https://courtauld.ac.uk/gallery/plan-your-visit/
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://courtauld.ac.uk/gallery/plan-your-visit/ (Opening times, Tickets, Transport): שעות, חריגי חג, מחירים, כתובת.   - https://courtauld.ac.uk/gallery/ ("What's On"): תערוכות ותצוגות.   - https://courtauld.ac.uk/highlights/a-bar-at-the-folies-bergere/: היצירה מוצגת ב-LVMH Great Room, Level 3 (מיקום בתוך הגלריה בלבד).   - https://www.somersethouse.org.uk/about-us/history: Courtauld Institute ב-North Wing מ-1989.
- פערים: קואורדינטות; borough; מקור מפה; זמן ביקור; סעיף הנגישות; Historic England 1237041 לא נפתח; עמודי collection, explore-impressionism ו-virtual-tours לא נפתחו. סתירה פוטנציאלית: שתי שורות מחיר Adult (19+) שונות.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0017 | סומרסט האוס | Somerset House
- שם בעברית ובאנגלית: סומרסט האוס | Somerset House
- זהות/סיווג: Somerset House, מתחם תרבות משותף עם גלריה אחת (Courtauld) ואולמות נוספים. ב-1997 הוקם Somerset House Trust לשימור ולשימוש ציבורי (about-us/history). הבניין הנוכחי נבנה על ידי William Chambers אחרי 1775. הצהרה היסטורית זו נלקחה מעמוד ההיסטוריה ואינה חלק מהבדיקה.
- שמות חלופיים: בעבר "Denmark House" (1603 ואילך, לפי עמוד ההיסטוריה).
- אזור: Strand, מרכז לונדון. borough: null (לא אומת).
- כתובת: Somerset House, Strand, London WC2R 1LA. הכתובת ידועה בהיקף כללי אך לא הופיעה בעמודים שנפתחו (null מאומת). כניסה: Strand entrance. כתובת Courtauld היא WC2R 0RN (plan-your-visit).
- אתר רשמי: https://www.somersethouse.org.uk/visit-us
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור 7 ימים בשבוע, 08:00–23:00 (visit-us). חלקים בתשלום (Courtauld) וחלקים חינם.
- שעות: כניסת Strand 08:00–23:00; New Wing 08:00–23:00; Courtauld Gallery 10:00–18:00 (visit-us).
- חריגים: מזרקות Edmond J. Safra Fountain Court כבויות כרגע (visit-us, 24.12.2026). חריגי חג של המתחם: null (לא נמצאו). חריגי חג של Courtauld מפורטים ב-PLACE-0016. - price_GBP: כניסה למתחם: null (המקור אומר "open to everyone" ולא מציין מחיר). Courtauld בתשלום (ראו PLACE-0016).
- מחיר: כניסה למתחם: null (המקור אומר "open to everyone" ולא מציין מחיר). Courtauld בתשלום (ראו PLACE-0016).
- הזמנה: null למתחם. חובת סיור: אין. קיים "Historical Highlights Tour" (about-us/history), עם מחיר ותנאים לא ידועים.
- נגישות: ב-visit-us מצוין "Accessibility" אך הפירוט נחתך (null).
- recheck_before_visit: שעות, מזרקות, אירועים, שלג/חצר קרח עונתית. קישור: https://www.somersethouse.org.uk/visit-us
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.somersethouse.org.uk/visit-us: שעות ומזרקות.   - https://www.somersethouse.org.uk/about-us/history: Trust 1997, פתיחת River Terrace בשנת 2000, North Wing ו-Courtauld 1989.   - https://courtauld.ac.uk/gallery/plan-your-visit/: כתובת Courtauld.
- פערים: קואורדינטות, borough, כתובת רשמית מלאה, מחירים, כניסות נוספות (Embankment/Lancaster Place), נגישות מפורטת, Historic England לא נפתח.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0018 | ארמון בקינגהאם | Buckingham Palace
- שם בעברית ובאנגלית: ארמון בקינגהאם | Buckingham Palace
- זהות/סיווג: Buckingham Palace, מעון רשמי של המלך ארמון עובד (rct.uk/visit/buckingham-palace). מקום נפרד.
- שמות חלופיים: null (לא אומת).
- אזור: borough וקואורדינטות: null.
- כתובת: null. הכתובת לא הופיעה בעמוד שנפתח. coach pickup ב-Grosvenor Place אחרי היציאה (אין לראות בכך כניסה).
- אתר רשמי: https://www.rct.uk/visit/buckingham-palace
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: חדרי המדינה פתוחים בקיץ בלבד: 8.7.2027–26.9.2027. בשאר השנה אפשרי ביקור רק בסיורים מודרכים בימים נבחרים (rct.uk). East Wing Exclusive Guided Tour: 6.11.2026–31.5.2027.
- שעות: null (עמוד OPENING TIMES לא נפתח).
- חריגים: סגור לציבור הרגיל בחורף. ימי סיור לא נבדקו. - price_GBP: East Wing Exclusive Guided Tour £100 לאדם. כניסה רגילה קיץ 2027: מבוגר £35 מראש / £39 ביום; 18–24 £23/£26; ילד 5–17 £17.50/£19.50; נכה £17.50/£19.50; מלווה חינם; מתחת לגיל 5 חינם. £1 לנמצאי Universal Credit ובעלי הטבות קבועות.
- מחיר: East Wing Exclusive Guided Tour £100 לאדם. כניסה רגילה קיץ 2027: מבוגר £35 מראש / £39 ביום; 18–24 £23/£26; ילד 5–17 £17.50/£19.50; נכה £17.50/£19.50; מלווה חינם; מתחת לגיל 5 חינם. £1 לנמצאי Universal Credit ובעלי הטבות קבועות.
- הזמנה: סיור חורף: חובה להזמין ולשלם מראש. קבוצות 15+: הזמנה מראש חובה. מדריך אישי לא מותר; יש מדריך מולטימדיה חינם ב-9 שפות.
- נגישות: מסלול הכניסה הרגיל אינו step-free; גישה step-free דורשת הזמנה מראש בטלפון +44 (0)303 123 7324. חניית נכים מראש לפחות 3 ימי עבודה. שירותי נכים, ישיבה מוגבלת, כלבי נחייה, BSL ותיאור קולי.
- recheck_before_visit: תאריכי סיור, מחיר, שעות. קישור: https://www.rct.uk/visit/buckingham-palace
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.rct.uk/visit/buckingham-palace: עונתיות, מחירים, הזמנה, נגישות.
- פערים: כתובת קהל, כניסת סיור, קואורדינטות, שעות, תחבורה, borough; royal.uk ושני מאמרי ההיסטוריה לא נפתחו.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0019 | המכון המלכותי של בריטניה | Royal Institution
- שם בעברית ובאנגלית: המכון המלכותי של בריטניה | Royal Institution
- זהות/סיווג: The Royal Institution of Great Britain, 21 Albemarle Street (rigb.org/visit). מקום נפרד, ובו Faraday Museum (PLACE-0020) בקומת המרתף.
- שמות חלופיים: "Ri" (המקור עצמו).
- אזור: Mayfair. הערה: borough לא אומת (null).
- כתובת: 21 Albemarle Street, London W1S 4BS. כניסת קהל: Albemarle Street, דלתות ידניות כפולות, step-free (rigb.org/visit).
- אתר רשמי: https://www.rigb.org/visit
- lat: null
- lon: null
- point_type: null (כניסה טקסטואלית בלבד)
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור, אך סגור כעת. סגור לציבור 25.12.2026–31.1.2027 (rigb.org/visit, Planned closures). חזרה לשעות רגילות מ-1.2.2027 לא אומתה, שכן המקור לא מציין זאת במפורש; אין להסיק.
- שעות: שני–שישי 9:00–17:00.
- חריגים: סגור בכל חגי הבנק. אירועים פרטיים עלולים להגביל גישה; מומלץ להתקשר: +44 (0)20 7409 2992. היום (24.12.2026) הוא יום חול רגיל לפי הטקסט, אך השעה האחרונה והסגירה ב-24.12 לא פורטו (null). - price_GBP: כניסה חינם. Welcome tour של 45 דקות: £10 + עמלת Eventbrite ללא-חברים (חינם לחברים).
- מחיר: כניסה חינם. Welcome tour של 45 דקות: £10 + עמלת Eventbrite ללא-חברים (חינם לחברים).
- הזמנה: ביקור חופשי ללא הזמנה לפי המקור; סיור Welcome מוזמן מראש.
- נגישות: כניסה step-free, מעלית אחת באטריום, שירותי נכים בקומת הקרקע, כל השטחים הציבוריים נגישים בכיסא גלגלים, כלבי נחייה מותרים.
- recheck_before_visit: תאריכי הסגירה והפתיחה מחדש. קישור: https://www.rigb.org/visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.rigb.org/visit (Opening times, Planned closures, Accessibility): כל הפרטים לעיל.
- פערים: קואורדינטות, borough, זמן ביקור, מאמרי היסטוריה לא נפתחו.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0020 | מוזיאון פאראדיי | Faraday Museum
- שם בעברית ובאנגלית: מוזיאון פאראדיי | Faraday Museum
- זהות/סיווג: Faraday Museum בתוך ה-Ri; אינו בניין נפרד אלא חלק מאותו מתחם, ממוקם במרתף של 21 Albemarle Street (rigb.org/visit/faraday-museum).
- שמות חלופיים: null
- אזור: Mayfair (כמו PLACE-0019); borough: null.
- כתובת: 21 Albemarle Street, London W1S 4BS (אותה כניסה כמו PLACE-0019).
- אתר רשמי: https://www.rigb.org/visit/faraday-museum
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: הכניסה חינם, אך המוזיאון תלוי בשעות ה-Ri; סגור לציבור 25.12.2026–31.1.2027.
- שעות: כשעות Ri: שני–שישי 9:00–17:00, סגור בחגי בנק (rigb.org/visit). שעות ייעודיות למוזיאון: לא נמצאו.
- חריגים: ראו PLACE-0019. - price_GBP: 0 (חינם).
- מחיר: 0 (חינם).
- הזמנה: null
- נגישות: ראו PLACE-0019. נגישות המרתף עצמו לא פורטה (null).
- recheck_before_visit: שעות וסגירה. קישור: https://www.rigb.org/visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.rigb.org/visit/faraday-museum: כניסה חינם, מיקום במרתף.   - https://www.rigb.org/visit: שעות וסגירות.
- פערים: קואורדינטות, שעות ייעודיות, נגישות למרתף, כל עמודי האוסף/בלוג לא נפתחו.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0021 | המוזיאון הבריטי | British Museum
- שם בעברית ובאנגלית: המוזיאון הבריטי | British Museum
- זהות/סיווג: The British Museum, מקום נפרד (britishmuseum.org/visit).
- שמות חלופיים: null
- אזור: Bloomsbury. borough: null (לא אומת).
- כתובת: Great Russell Street, London WC1B 3DG (כניסה ראשית). כניסה שנייה: Montague Place, London WC1E 7JW (britishmuseum.org/visit).
- אתר רשמי: https://www.britishmuseum.org/visit
- lat: 51.519413
- lon: -0.126957
- point_type: location
- דיוק/מגבלה: לא מאומת. הערכים הם כותרת "Getting here" באתר המוזיאון, ללא מקור מפה פתוח, ואינם כניסה מאומתת. הערך המקורי: 51.519413319978, -0.12695659999997.
- מקור נקודתי: https://www.britishmuseum.org/visit (כותרת קטע Getting here). אין אימות מול OSM/מפה.
- מצב ביקור: פתוח לציבור; כניסה חינם לאוסף הקבוע.
- שעות: מדי יום 10:00–17:00, יום ו' עד 20:30. כניסה אחרונה 16:45 (יום ו' 20:15). תערוכות באותן שעות.
- חריגים: סגור 24–26.12 (לכן סגור היום, 24.12.2026). חדרים סגורים: 7–8 Assyria: Nimrud 8–19.2.2027; חדר 24 חלקית 22.2–5.3.2027; חדר 26 North America 22.2–5.3.2027. סגירות קצרות-מועד אפשריות. עבודות Masterplan: מתקני אופניים לא זמינים. - price_GBP: אוסף קבוע 0. תערוכה Korea (1.10.2026–31.1.2027): מחיר null. Cloakroom: £3–£6 לפריט.
- מחיר: אוסף קבוע 0. תערוכה Korea (1.10.2026–31.1.2027): מחיר null. Cloakroom: £3–£6 לפריט.
- הזמנה: מומלץ כרטיס חינם בהזמנה מראש; walk-up אפשרי ביום. עד 9 אנשים להזמנה. חובת סיור: אין.
- נגישות: מסלול כניסה קל לנכים, לבעלי עגלות ולילדים מתחת לגיל 5. פירוט נוסף בעמוד Accessibility, שלא נפתח.
- recheck_before_visit: סגירות חגים, גלריות סגורות, שעות. קישור: https://www.britishmuseum.org/visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.britishmuseum.org/visit (Opening times, Full opening hours, Getting here, Planned closures): כל הפרטים לעיל.
- פערים: אימות קואורדינטות מול מפה; כניסה מאומתת; borough; זמן ביקור; מחיר Korea; Londonist, BHO, Britannica ו-WorldHistory לא נפתחו.
- סטטוס בדוח המקור: partial ## סיכום - נבדקו: PLACE-0016, 0017, 0018, 0019, 0020, 0021 (כולם partial). - חסר בכל המזהים: קואורדינטות מאומתות בנקודת כניסה, borough, זמן ביקור מומלץ. חריג: PLACE-0021 כולל קואורדינטה לא מאומתת. - בסיכום זה אין חסימות (blocked); נחסמה רק יכולת אימות מפה. - סתירה/אי-ודאות: שתי שורות מחיר Adult (19+) שונות ב-Courtauld; אי-ודאות לגבי חזרת ה-Ri ב-1.2.2027.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0022 | אוסף סר ג'ון סואן | Sir John Soane's Museum
- שם בעברית ובאנגלית: אוסף סר ג'ון סואן | Sir John Soane's Museum
- זהות/סיווג: Sir John Soane's Museum, בית-מוזיאון לאומי של האדריכל Sir John Soane (1753–1837). המוזיאון תופס שלושה מבנים נפרדים, Nos 12, 13 ו-14 Lincoln's Inn Fields. זה מתחם אחד ולא מקומות נפרדים. מקור: our-history, סעיף "The buildings".
- שמות חלופיים: "Soane Museum" (ניסוח הכתוב באתר). שמות נוספים: null.
- אזור: Lincoln's Inn Fields, WC2A. borough: null (לא נבדק במקור שנפתח; אין לנחש).
- כתובת: 13 Lincoln's Inn Fields, London WC2A 3BP. הכניסה היא דרך הדלת הקדמית המקורית של No. 13 (your-visit, "Visitor Guidelines").
- אתר רשמי: https://www.soane.org/your-visit
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null. לא נפתח מקור מפה.
- מצב ביקור: פתוח לציבור. כניסה חופשית. עד 4 בינואר 2027 פתוח לפי שעות רגילות, למעט ימי הסגירה בחגים. אחרי כן סגור לשימור 4–12 בינואר 2027 (your-visit).
- שעות: רגיל: רביעי–ראשון 10:00–17:00. שני ושלישי סגור. כניסה אחרונה בדרך כלל 16:30, ובעומס ייתכנה סגירת כניסה מוקדמת. פאנלים בחדר התמונות: 14:00 "A Rake's Progress"; 11:00, 15:00 ו-16:00 Picture Room Recess. סיורים חינמיים: Private Apartments ברביעי, שישי וראשון ב-14:00 (כ-30 דקות, עד 8 אנשים); Drawing Office בחמישי ושבת ב-14:30 (כ-20 דקות, עד 6 אנשים). הסיורים תלויים בזמינות צוות.
- חריגים: ה-24–26 בדצמבר 2026 סגור. ה-27 בדצמבר פתוח כרגיל. ה-28–29 בדצמבר סגור. 30 בדצמבר–3 בינואר פתוח כרגיל. 4–12 בינואר 2027 סגור לעבודות שימור. עונתיות אחרת: null. לפי our-history פתוח גם בחגי בנק (bank holidays), אך לא נבדק אם יש חריגים. - price_GBP: 0 (כניסה חופשית, your-visit). תערוכה בתשלום: null, לא נמצא.
- מחיר: 0 (כניסה חופשית, your-visit). תערוכה בתשלום: null, לא נמצא.
- הזמנה: לא נדרשת הזמנה לכניסה כללית. ייתכן המתנה בתור. קבוצות של 8 ומעלה חייבות ליצור קשר. קבוצות של 8–15 חייבות הזמנה מראש ובימים מסוימים בלבד. Highlights Tour בהזמנה ("Book now"), אך מחיר ושעות לא נבדקו (null).
- נגישות: המבנה היסטורי וייתכנו אתגרים. יש ליצור קשר מראש, טלפון 020 7405 2107. נא לא להביא מזוודות או תיקים גדולים. יש מלתחה מוגבלת בחינם. פרטי נגישות מלאים (מעלית, חדרים נגישים): null, דף הנגישות הייעודי לא נפתח.
- recheck_before_visit: שעות, סגירות חג, סגירת 4–12 בינואר 2027, זמני פאנלים וסיורים, תנאי כניסה והמתנה. קישור: https://www.soane.org/your-visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.soane.org/your-visit (נגישה 2026-12-24). סעיפים: Opening Times, Christmas and New Year, Ways to explore, Visitor Guidelines, Getting here, Accessibility. תומך בשעות, חריגים, מחיר 0, הזמנה, כניסה דרך No. 13, תחבורה ונגישות.   - https://www.soane.org/about/our-history (נגישה 2026-12-24). סעיף "The buildings" ו-"Find us". תומך בזהות, בשלושת המבנים ובכתובת.   - https://www.soane.org/collections (נגישה 2026-12-24). תומך בכך שזה מוזיאון לאומי ובמחקר בתיאום מראש בספריית המחקר. הדף לא מוכיח מיקום או כניסה.   - https://www.soane.org/sarcophagus-seti-i: לא נפתח.
- פערים: קואורדינטות; borough; מקור מפה; האם 12 ו-14 נפתחים לקהל בכניסות נפרדות (לא נקבע); דף הנגישות המלא; מחיר Highlights Tour; זמן ביקור מומלץ; דף sarcophagus.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0023 | הספרייה הבריטית | British Library
- שם בעברית ובאנגלית: הספרייה הבריטית | British Library
- **נקודת מבנה (חדש, נבדק מחדש):** lat=51.530032, lon=-0.127719, datum=WGS84, point_type=complex; מקור: Historic England 1426345 (פתוח בפועל 24.12.2026), NGR TQ2997082897; רשומה מורכבת (בניין, פיאצה, חומה, גדרות) — מרכז מתחם; שיטה: המרה דטרמיניסטית EPSG:27700→4326; דיוק ±2 מ' מוצהר (ללא OSTN15) ולכן מסומן כמקורב; לא כניסה. מקור נפתח: כן. [https://historicengland.org.uk/listing/the-list/list-entry/1426345](https://historicengland.org.uk/listing/the-list/list-entry/1426345)
- נקודת כניסה: lat=null, lon=null; לא אומתה, אין מקור נקודתי.
- זהות/סיווג: British Library, St Pancras. הבניין רשום Grade I, List Entry 1426345, בתכנון Sir Colin St John Wilson עם M.J. Long, ונפתח ב-1997. הרשימה כוללת גם את הפיאצה, חומת הגבול והמעקות לאורך Ossulston Street, Euston Road ו-Midland Road (Historic England, Overview). זהו מתחם אחד באתר London. יש גם אתר נפרד בבוסטון ספא, West Yorkshire, שלא רלוונטי.
- שמות חלופיים: "BL". אחרים: null.
- אזור: St Pancras / Euston Road, NW1. borough: Camden (London Borough), לפי Historic England, סעיף Location.
- כתובת: 96 Euston Road, London NW1 2DB (bl.uk/visit; Historic England Location Description). זו כתובת המבנה והמפעיל. כניסה ראשית מסומנת במפעיל כ"main entrance" ו-"Information Desk", ללא נקודת מפה.
- אתר רשמי: https://www.bl.uk/visit
- lat (בדוח המקור): null
- lon (בדוח המקור): null
- point_type (בדוח המקור): null. ה-NGR של Historic England הוא TQ2997082897. זו נקודת רישום של המבנה בפורמט National Grid ולא WGS84, ולא הומרה. אין להציגה ככניסה.
- דיוק/מגבלה (בדוח המקור): null
- מקור נקודתי (בדוח המקור): Historic England NGR TQ2997082897 (נקודת מבנה בלבד, לא כניסה ולא הומרה).
- מצב ביקור: פתוח לציבור. ה-Treasures Gallery חינמי. יש תערוכות בתשלום בנפרד. כניסות נפרדות מוזכרות: Ossulston Street (נגישה, רמפה), Gate 1 (Ossulston), Gate 5 (Midland Road), Gate 4 (Euston Road). שימוש בהן ככניסות קהל לא הוכח (חלקן מצוינות לחניית אופניים).
- שעות: בניין ו-Treasures Gallery: שני–חמישי 09:30–20:00; שישי 09:30–18:00; שבת 09:30–17:00; ראשון 11:00–17:00. חדרי קריאה: שני 10:00–20:00; שלישי–חמישי 09:30–20:00; שישי–שבת 09:30–17:00; ראשון סגור (Maps, Manuscripts ו-Asian and African Studies נסגרים ב-17:00 שני–שבת). תערוכות בתשלום: שני 09:30–18:00; שלישי 09:30–20:00; רביעי–שישי 09:30–18:00; שבת 09:30–17:00; ראשון 10:00–17:00. שעות כניסה אחרונות: null.
- חריגים: 24–28 בדצמבר 2026 כל האתרים סגורים. 29–30 בדצמבר פתוח כרגיל. 31 בדצמבר 09:30–17:00 (London). 1 בינואר 2027 סגור. 2 בינואר פתוח כרגיל. 30–31 בינואר 2027 כל אתר St Pancras סגור. המפעיל מציין התאוששות מהתקפת סייבר ושירותים מסוימים טרם חזרו. - price_GBP: Treasures Gallery 0. תערוכות בתשלום: null (לא נפתח דף התערוכות).
- מחיר: Treasures Gallery 0. תערוכות בתשלום: null (לא נפתח דף התערוכות).
- הזמנה: Reader Pass חינם לחדרי קריאה. הזמנת תערוכות: null.
- נגישות: כניסת Ossulston Street ברמפה מלאה, כ-100 מטר מהכניסה הראשית. חניית Blue Badge ב-Ossulston Street. שירותים נגישים בכל הקומות. כיסאות גלגלים ידניים להשאלה בחינם. מכשירי השמעה ל-hearing loop. כלבי נחייה מותרים. מגבלות מזוודות: מעל 56×45×25 ס"מ אסור, ואין מלתחה בימי ראשון (יש לוקרים).
- recheck_before_visit: שעות, חגים, סגירת 30–31 בינואר 2027, מחירי תערוכות, זמינות שירותי מחקר. קישור: https://www.bl.uk/visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.bl.uk/visit (נגישה 2026-12-24). סעיפים: Christmas and New Year, London address, opening hours, accessibility. תומך בכתובת, בשעות, בחגים ובנגישות.   - https://historicengland.org.uk/listing/the-list/list-entry/1426345 (נגישה 2026-12-24). סעיפים: Overview ו-Location. תומך בזהות, ב-Grade I, ב-borough Camden ובכתובת, ובנקודת NGR של המבנה בלבד.   - https://www.britannica.com/topic/British-Museum: לא נפתח. הקישור הוא על המוזיאון הבריטי ולא על הספרייה הבריטית, ולכן לא מתאים. סתירה בטיוטה.
- פערים: קואורדינטות WGS84; כניסת קהל מוכחת; מחיר תערוכות; תחבורה; זמן ביקור; ה-Britannica בטיוטה שגוי או לא רלוונטי.
- סטטוס בדוח המקור: partial
- **proposed_status: supported**
- reason: זהות, כתובת סטטוטורית ונקודת מבנה נתמכות ברשומת Historic England שנפתחה בפועל; חסרים רק כניסה ופרטי תפעול (ראו פערים). הסטטוס שונה מ-partial בדוח המקור.
- נפתח בבדיקה זו: כן — https://historicengland.org.uk/listing/the-list/list-entry/1426345

## PLACE-0024 | מוזיאון פטרי לארכיאולוגיה מצרית | Petrie Museum
- שם בעברית ובאנגלית: מוזיאון פטרי לארכיאולוגיה מצרית | Petrie Museum
- זהות/סיווג: Petrie Museum of Egyptian and Sudanese Archaeology, מוזיאון של UCL עם יותר מ-80,000 פריטים (דף הבית של המוזיאון, "Top objects").
- שמות חלופיים: Petrie Museum. אחרים: null.
- אזור: UCL, Bloomsbury (לפי כתובת WC1E). borough: null (לא נבדק במקור).
- כתובת: Malet Place, University College London, London WC1E 6BT. אין בדף שנפתח הוכחה לדלת הכניסה בפועל.
- אתר רשמי: https://www.ucl.ac.uk/engage/museums-collections/petrie-museum-egyptian-and-sudanese-archaeology
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור. סגור כעת. הסגירה בחג הסתיימה לפי הדף ב-5 בינואר 2027 (פתיחה מחדש 13:00). זהו נתון מהמפעיל ולא הסקה על זמינות עתידית.
- שעות: שלישי–שבת 13:00–17:00. כניסה אחרונה 16:45.
- חריגים: סגור מ-17:00 ב-23 בדצמבר 2026 עד 13:00 ב-5 בינואר 2027. אין מענה בדוא"ל ובטלפון בתקופה זו. מוצגות תערוכות: "Broken, Burnt, Buried" (22 ביולי 2025 עד 13 בפברואר 2027) ו-"Groundbreakers: Women in Archaeology" (6 בנובמבר 2026 עד 30 בינואר 2027). - price_GBP: 0 (כניסה חופשית).
- מחיר: 0 (כניסה חופשית).
- הזמנה: לא נדרשת הזמנה.
- נגישות: null (לא נפתח דף נגישות).
- recheck_before_visit: שעות וסגירת חג, תערוכות ואירועים. קישור: https://www.ucl.ac.uk/engage/museums-collections/petrie-museum-egyptian-and-sudanese-archaeology
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.ucl.ac.uk/engage/museums-collections/petrie-museum-egyptian-and-sudanese-archaeology (נגישה 2026-12-24). סעיפים: Christmas and New Year closure, Opening times, Find us. תומך בשעות, במחיר, בהזמנה, בכתובת, בסגירה ובתערוכות.   - דפי About, History, Petrie today ודפי Top objects: לא נפתחו.
- פערים: קואורדינטות; כניסה מדויקת; borough; תחבורה; נגישות; זמן ביקור.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0025 | מוזיאון וולקום | Wellcome Collection
- שם בעברית ובאנגלית: מוזיאון וולקום | Wellcome Collection
- זהות/סיווג: Wellcome Collection, מוזיאון וספרייה בנושא בריאות ורפואה (visit-us). בניין אחד. בדף שנפתח יש גלריות, ספרייה, חנות ובית קפה. זהות רשמית מפורטת: null.
- שמות חלופיים: null
- אזור: Euston Road, NW1. borough: null.
- כתובת: 183 Euston Road, London NW1 2BE.
- אתר רשמי: https://wellcomecollection.org/visit-us
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור. תערוכות קבועות וזמניות ורוב האירועים חינמיים.
- שעות: הדף מציג רק "Today's opening times" ללא תאריך: גלריות 10:00–18:00, חנות 10:00–18:00, קפה 10:00–18:00, ספרייה סגורה. הערכים אינם מוכחים כשעות לפי ימים או כשעות היום (24 בדצמבר 2026), ולכן לא נקבעו. שעות לפי ימים: null.
- חריגים: null (לא נמצא באופן מפורש) - price_GBP: 0 (תערוכות קבועות וזמניות חינמיות, לפי visit-us). הערה: מחיר אירועים או הרצאות: null.
- מחיר: 0 (תערוכות קבועות וזמניות חינמיות, לפי visit-us). הערה: מחיר אירועים או הרצאות: null.
- הזמנה: קבוצות מוזמנות מראש. כניסה לתערוכות: null.
- נגישות: "Step free access"; מלתחה חינמית; דף נגישות נפרד: לא נפתח.
- recheck_before_visit: שעות יומיות וחגים, הספרייה, תערוכות. קישור: https://wellcomecollection.org/visit-us
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://wellcomecollection.org/visit-us (נגישה 2026-12-24). תומך בכתובת, במחיר, בחוסר צורך בהזמנה (לא מפורש), בגישה ללא מדרגות ובקבוצות.   - about-us, exhibitions/being-human, wellcome.org history ו-wilkinsoneyre: לא נפתחו.
- פערים: קואורדינטות; borough; שעות לפי ימים; חג; תחבורה; זמן ביקור; הוכחת זהות מפורטת; מצב התערוכה Being Human.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0026 | קרן סנט ברייד | St Bride Foundation
- שם בעברית ובאנגלית: קרן סנט ברייד | St Bride Foundation
- זהות/סיווג: St Bride Foundation, ארגון צדקה רשום 207607. בנוי מספרייה, ארכיון, תיאטרון (Bridewell Theatre, פועל מ-1994 בבריכת שחייה לשעבר), סדנת דפוס וחדרים להשכרה. נפתח ב-1891 עבור ענף הדפוס המקומי. זהו מתחם משותף עם תיאטרון וחדרי אירועים, ולא מקום ציבורי אחד של "מוזיאון". מקור: דף הבית.
- שמות חלופיים: SBF; Bridewell Theatre (חלק מהמתחם).
- אזור: Fleet Street / Bride Lane, EC4Y. borough: null.
- כתובת: 14 Bride Lane, Fleet Street, EC4Y 8EQ. הכניסה הציבורית: null (הכתובת היא כתובת המפעיל).
- אתר רשמי: https://sbf.org.uk/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח חלקית. חדר הקריאה פתוח לציבור בתיאום מראש. תיאטרון בהצגות ערב.
- שעות: חדר קריאה: רביעי 12:00–15:00 ו-15:30–18:30 בלבד. שעות שאר המבנה: null.
- חריגים: חדר הקריאה סגור ב-23 וב-30 בדצמבר וב-6 בינואר, ופותח שוב ב-13 בינואר 2027. הצגה: Puss in Boots 7–13 בדצמבר 2026. סדנאות: 13 ו-27 בינואר 2027. - price_GBP: חדר קריאה: דמי איתור £1 לפריט (חומר CLOSED ACCESS), היתר צילום £5 ליום. כניסה כללית: null. מחירי תיאטרון וסדנאות: null.
- מחיר: חדר קריאה: דמי איתור £1 לפריט (חומר CLOSED ACCESS), היתר צילום £5 ליום. כניסה כללית: null. מחירי תיאטרון וסדנאות: null.
- הזמנה: חדר קריאה מחייב הזמנה מראש במייל לפחות 48 שעות, מומלץ עד 10 פריטים. סדנאות והצגות: לפי דף האירוע (לא נבדק).
- נגישות: null
- recheck_before_visit: הזמנה וימי חדר הקריאה, חגים, הצגות וסדנאות. קישור: https://sbf.org.uk/collections/reading-room/
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://sbf.org.uk/ (נגישה 2026-12-24). תומך בזהות, בכתובת, בתיאטרון, בסדנאות ובאירועים.   - https://sbf.org.uk/collections/reading-room/ (נגישה 2026-12-24). סעיף How to book ו-Christmas closure. תומך בשעות, בהזמנה, במחירים ובסגירות.   - history, type-specimens, bridewell-theatre, ו-hire pages: לא נפתחו.
- פערים: קואורדינטות; borough; כניסת קהל; נגישות; תחבורה; זמן ביקור; מצב הגישה למבנה מחוץ לרביעי.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0028 | המוזיאון היהודי של לונדון | Jewish Museum London
- שם בעברית ובאנגלית: המוזיאון היהודי של לונדון | Jewish Museum London
- זהות/סיווג: ארגון Jewish Museum London. מבנה Camden נסגר ב-30.7.2023 ונמכר. כיום פועל חלל זמני בשם "Two Rooms by Jewish Museum London" בתוך JW3 (מתחם קהילתי משותף, לא מקום נפרד). הפתיחה הוכרזה ל-17.6.2026.
- שמות חלופיים: Jewish Museum London; Two Rooms; JW3 (המארח)
- אזור: Finchley, צפון לונדון. ה-borough לא אומת (לא נפתח מקור רשמי).
- כתובת: null (כניסת הקהל ל-Two Rooms לא אומתה)
- אתר רשמי: https://jewishmuseum.org.uk
- lat: null
- lon: null
- point_type: null (כניסה לא מאומתת; אין נקודת מבנה מאומתת)
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: חלק חיצוני/ארגוני: המבנה הישן ב-Camden סגור לציבור. החלל הזמני נפתח לפי הדיווח ב-17.6.2026, אבל המצב הנוכחי לא אומת באתר המפעיל. מקור: https://www.museumsassociation.org/museums-journal/news/2026/06/jewish-museum-london-to-open-first-exhibition-space-since-2023-closure/ (4.6.2026, פסקאות 1-3).
- שעות: null
- חריגים: null (חגים, שיפוצים ועונתיות לא נבדקו) - price_GBP: null (לא אומת; לא ידוע אם התערוכות בתשלום)
- מחיר: null (לא אומת; לא ידוע אם התערוכות בתשלום)
- הזמנה: null
- נגישות: null
- recheck_before_visit: שעות, מחיר, הזמנה, כתובת כניסה, תערוכות נוכחיות. קישור: https://jewishmuseum.org.uk
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.museumsassociation.org/museums-journal/news/2026/06/jewish-museum-london-to-open-first-exhibition-space-since-2023-closure/ : מוכיח שהחלל הזמני ב-JW3 (Finchley) אמור להיפתח ב-17.6.2026, עם תערוכות Legacy (J. Lyons) ו-Tree of Life, ושהמוזיאון מחפש בית קבוע עד 2030.   - https://www.museumsassociation.org/museums-journal/news/2023/07/jewish-museum-london-prepares-for-closing-day/ : מוכיח את סגירת Camden ב-30.7.2023.   - https://jewishmuseum.org.uk : דף הבית מאשר את קיומו של Two Rooms כחלל "interim" ב-JW3. אין בו שעות או מחיר בקטע שנפתח.
- פערים: לא נפתח londonist.com (שגיאת אחזור). דפי e-architect ו-JW3 לא נפתחו (דף jw3.org.uk/two-rooms נכשל). המידע על ה-borough, הכתובת, הקואורדינטות והשעות חסר. ייתכן שהטיוטה מיושנת אם היא מתארת את בניין Camden.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0029 | מוזיאון ויקטוריה ואלברט | V&A
- שם בעברית ובאנגלית: מוזיאון ויקטוריה ואלברט | V&A
- זהות/סיווג: V&A South Kensington. מוזיאון נפרד. (V&A East ו-Young V&A הם אתרים אחרים, לא נבדקו.)
- שמות חלופיים: Victoria and Albert Museum; V&A South Kensington
- אזור: South Kensington. ה-borough (בדרך כלל Kensington and Chelsea) לא אומת במקור שנפתח.
- כתובת: Cromwell Road, London SW7 2RL (כתובת האתר; אין הוכחה שזו כניסת קהל ספציפית)
- אתר רשמי: https://www.vam.ac.uk/south-kensington
- lat: null
- lon: null
- point_type: null (כניסה לא מאומתת)
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח
- שעות: יומי 10:00-17:45; יום שישי 10:00-22:00 (חלק מהגלריות נסגרות אחרי 17:45). פינוי גלריות מתחיל 30 דקות לפני הסגירה.
- חריגים: סגור 24, 25, 26 בדצמבר. סגירה מוקדמת ב-17:45 ביום שישי 1.1.2027. - price_GBP: 0 (כניסה חופשית). לתערוכות ולאירועים מסוימים יש תשלום נפרד, וסכומים לא נבדקו.
- מחיר: 0 (כניסה חופשית). לתערוכות ולאירועים מסוימים יש תשלום נפרד, וסכומים לא נבדקו.
- הזמנה: null (לא צוינה חובה בקטע שנפתח)
- נגישות: null
- recheck_before_visit: שעות, תערוכות בתשלום, סגירות גלריות. קישור: https://www.vam.ac.uk/south-kensington
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.vam.ac.uk/south-kensington : מוכיח כתובת, שעות, חריגי חג וכניסה חופשית.
- פערים: דפי articles (Cast Courts וכו') לא נפתחו ולא נדרשים כאן. אין קואורדינטות, תחבורה, נגישות או הוכחת כניסה.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0030 | מוזיאון המדע | Science Museum
- שם בעברית ובאנגלית: מוזיאון המדע | Science Museum
- זהות/סיווג: Science Museum, South Kensington. מקום נפרד.
- שמות חלופיים: Science Museum London
- אזור: South Kensington. ה-borough לא אומת.
- כתובת: Exhibition Road, South Kensington, London SW7 2DD. האתר מורה להיכנס דרך "Main Entrance on Exhibition Road" (what3words: ///reveal.slime.sugar).
- אתר רשמי: https://www.sciencemuseum.org.uk/visit
- lat: null
- lon: null
- point_type: null (כניסה מתוארת בטקסט בלבד; אין קואורדינטות מאומתות)
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח; נדרשת הזמנה מראש של כרטיס חינמי
- שעות: יומי 10:00-18:00; כניסה אחרונה 17:15.
- חריגים: סגור 24-26 בדצמבר. האתר מזהיר על שינויי גלריות וסגירות ("please check before visiting"), ללא פירוט שנפתח. - price_GBP: 0 לכניסה כללית (כרטיס חינמי בהזמנה). מחיר תערוכות בתשלום לא נבדק.
- מחיר: 0 לכניסה כללית (כרטיס חינמי בהזמנה). מחיר תערוכות בתשלום לא נבדק.
- הזמנה: חובה כרטיס חינמי מראש
- נגישות: צוות עוזר ומסייע במעליות לקבוצות; פרטים נוספים לא נבדקו. כרטיס מידע אינטראקטיבי זמין בשפות שונות.
- recheck_before_visit: הזמנה, סגירות גלריות, שעות. קישור: https://www.sciencemuseum.org.uk/visit
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.sciencemuseum.org.uk/visit : מוכיח כתובת, כניסה ראשית, שעות, כניסה אחרונה, חריגי חג, חובת כרטיס חינמי וזמן ביקור ממוצע.
- פערים: אין קואורדינטות, תחבורה ופרטי נגישות מלאים. דפי Energy Hall, Making the Modern World ו-PDF ההיסטוריה לא נפתחו.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0031 | המוזיאון להיסטוריה של הטבע | Natural History Museum
- שם בעברית ובאנגלית: המוזיאון להיסטוריה של הטבע | Natural History Museum
- זהות/סיווג: Natural History Museum, South Kensington. מקום נפרד. (NHM at Tring הוא אתר אחר.)
- שמות חלופיים: NHM; Hintze Hall (אולם בתוך המוזיאון)
- אזור: South Kensington. ה-borough לא אומת.
- כתובת: Cromwell Road, London SW7 5BD (כתובת האתר; כניסת הקהל הספציפית לא אומתה)
- אתר רשמי: https://www.nhm.ac.uk/visit.html
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח
- שעות: יומי 10:00-17:50; כניסה אחרונה 17:30.
- חריגים: סגור 24-26 בדצמבר 2026 וב-10.2.2027. - price_GBP: 0 לגלריות (תערוכות מיוחדות לא נבדקו)
- מחיר: 0 לגלריות (תערוכות מיוחדות לא נבדקו)
- הזמנה: null
- נגישות: null (קיים דף ייעודי שלא נפתח)
- recheck_before_visit: שעות, תערוכות בתשלום. קישור: https://www.nhm.ac.uk/visit.html
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.nhm.ac.uk/visit.html : מוכיח כתובת, שעות, כניסה אחרונה, חריגי חג וכניסה חופשית לגלריות.
- פערים: דפי Hintze Hall והיסטוריה לא נפתחו. אין קואורדינטות, כניסות, תחבורה ונגישות.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0032 | האגודה הגיאוגרפית המלכותית | Royal Geographical Society
- שם בעברית ובאנגלית: האגודה הגיאוגרפית המלכותית | Royal Geographical Society
- זהות/סיווג: Royal Geographical Society (with IBG), 1 Kensington Gore. ארגון חברים; לא אטרקציה פתוחה קבועה.
- שמות חלופיים: RGS
- אזור: South Kensington (לפי האתר). ה-borough לא אומת.
- כתובת: 1 Kensington Gore, London SW7 2AR. לפי האתר "main entrance is on Exhibition Road".
- אתר רשמי: https://www.rgs.org/about-us/visit-us
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: חלקי. ה-Exhibition Pavilion פתוח לכולם ללא הזמנה, אבל רק בזמן תערוכות. הארגון בדרך כלל סגור בסופי שבוע ובחגים. Members' Room, Tea Room ו-Monday lectures מיועדים לחברים. Foyle Reading Room: א'-ו' 10:00-13:00 ו-14:00-17:00, ומחקר דורש הזמנה.
- שעות: Pavilion: משתנה, רק בזמן תערוכות. שעות ציבוריות קבועות לא אומתו.
- חריגים: סגור בדרך כלל בסופ"ש ובחגים, עם חריגים בזמן אירועים או תערוכות - price_GBP: null לכניסה כללית. מחיר ה-pods לחברים: £10 ל-2 שעות.
- מחיר: null לכניסה כללית. מחיר ה-pods לחברים: £10 ל-2 שעות.
- הזמנה: אירועים דורשים כרטיס מראש; Pavilion לא
- נגישות: קיים דף ייעודי באתר; לא נפתח
- recheck_before_visit: האם יש תערוכה פעילה ושעות Pavilion. קישור: https://www.rgs.org/about-us/visit-us
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): https://www.rgs.org/about-us/visit-us : מוכיח כתובת, כניסה ראשית ב-Exhibition Road, כללי הגישה ושעות החדרים.
- פערים: אין קואורדינטות. דפי ההיסטוריה, האוספים ו-PDF לא נפתחו. אין שעות מאומתות לציבור ואין מידע על תערוכה פעילה.
- סטטוס בדוח המקור: partial ## סיכום - נבדקו: PLACE-0028 עד PLACE-0032 (5 מזהים). כולם partial. - חסר בכולם: קואורדינטות WGS84 ממפה שנפתחה, point_type, תחבורה ציבורית, הוכחת כניסה, זמני ביקור מומלצים (פרט ל-Science Museum), נגישות מפורטת. - חסר ב-PLACE-0028: כתובת, שעות ומחיר של Two Rooms. - חסום: londonist.com ו-jw3.org.uk/two-rooms לא נטענו.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0033 | הול אלברט המלכותי | Royal Albert Hall
- שם בעברית ובאנגלית: הול אלברט המלכותי | Royal Albert Hall
- **נקודת מבנה (חדש, נבדק מחדש):** lat=51.501032, lon=-0.177434, datum=WGS84, point_type=building; מקור: Historic England 1217742 (פתוח בפועל), NGR TQ 26602 79585, Grade I, כתובת Kensington Gore SW7 2AP; שיטה: המרה דטרמיניסטית EPSG:27700→4326; דיוק ±2 מ' מוצהר (ללא OSTN15) ולכן מסומן כמקורב; לא כניסה. מקור נפתח: כן. [https://historicengland.org.uk/listing/the-list/list-entry/1217742](https://historicengland.org.uk/listing/the-list/list-entry/1217742)
- נקודת כניסה: lat=null, lon=null; לא אומתה, אין מקור נקודתי.
- זהות/סיווג: Royal Albert Hall, בניין מוגן Grade I, מספר רשומה 1217742, נרשם ב-24.2.1958 [historicengland.org](https://historicengland.org.uk/listing/the-list/list-entry/1217742)
- שמות חלופיים: null
- אזור: Kensington Gore, SW7 2AP. רשות מקומית: City of Westminster. המקום עצמאי, והמדריך לא בדק אם הוא חלק ממתחם משותף. [historicengland.org](https://historicengland.org.uk/listing/the-list/list-entry/1217742)
- כתובת: Door 12, כניסה דרומית. משם יוצאים הסיורים. מקור צד שלישי מאשר זאת. [royalalberthall](https://www.royalalberthall.com/tickets/tours-and-exhibitions/royal-albert-hall-tour)
- אתר רשמי: [https://www.royalalberthall.com/tickets/tours-and-exhibitions/royal-albert-hall-tour](https://www.royalalberthall.com/tickets/tours-and-exhibitions/royal-albert-hall-tour) - lat / lon / point_type: null / null / null
- דיוק/מגבלה (בדוח המקור): null. הרשומה של Historic England נותנת רק National Grid Reference, TQ 26602 79585, ולא WGS84. [historicengland.org](https://historicengland.org.uk/listing/the-list/list-entry/1217742)
- מקור נקודתי (בדוח המקור): [https://historicengland.org.uk/listing/the-list/list-entry/1217742](https://historicengland.org.uk/listing/the-list/list-entry/1217742). מקור זה מוכיח רק את מיקום המבנה.
- מצב ביקור: פתוח לסיורים ולאירועים. אין כניסה חופשית לאולם, לפי אתר צד שלישי. אין הוכחה רשמית לכך. [thingstodoin-london](https://thingstodoin-london.com/royal-albert-hall/)
- שעות: בקופה, פתוח 9:00–21:00 בדלת 12, ובימים בלי הופעה סוגרים ב-17:00. שעות הסיורים הרשמיות לא אומתו. מקורות צד שלישי סותרים: 10:00–16:00 בנובמבר–מרץ, או כל 30 דקות. [royalalberthall](https://www.royalalberthall.com/visit/general-information/opening-times)
- חריגים: Booking.com מציין סגירה מוקדמת ב-24.12 ב-12:30. זה צד שלישי ולא אומת רשמית. אין מידע מאומת על שאר ימי החג. [booking](https://www.booking.com/attractions/gb/prl3fwbmhxnb-royal-albert-hall-tour.en-gb.html) - price_GBP: מ-£20 לפי צד שלישי. לא אומת באתר הרשמי. [londondrum](https://londondrum.com/events/?p=26002)
- מחיר: מ-£20 לפי צד שלישי. לא אומת באתר הרשמי. [londondrum](https://londondrum.com/events/?p=26002)
- הזמנה: לפי אתר צד שלישי, מומלץ להזמין שעה מראש. אין הוכחה רשמית. [thingstodoin-london](https://thingstodoin-london.com/royal-albert-hall/)
- נגישות: לפי האתר הרשמי, חלק מהמסלולים כוללים מדרגות. אפשר לבקש מסלול ללא מדרגות. לארכיון יש גישה ללא מדרגות. נדרשת הודעה מראש. סיור הארכיון הוא לפי תיאום מראש. [royalalberthall](https://www.royalalberthall.com/visit/accessibility-at-the-hall/when-youre-here)
- recheck_before_visit: שעות הסיורים, יום האירוע, סגירות חג, מחיר וזמינות. קישור לבדיקה: [https://www.royalalberthall.com/visit/general-information/opening-times](https://www.royalalberthall.com/visit/general-information/opening-times)
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - Historic England: זהות, כתובת, NGR.   - royalalberthall.com: דלת 12, שעות הקופה, נגישות.   - Londonist (שני הקישורים): היסטוריה בלבד, ולא נתוני ביקור.
- פערים: קואורדינטות. תחבורה רשמית. מחיר ושעות סיור רשמיים. מדיניות חג רשמית.
- סטטוס בדוח המקור: partial
- **proposed_status: supported**
- reason: זהות, כתובת סטטוטורית ונקודת מבנה נתמכות ברשומת Historic England שנפתחה בפועל; חסרים רק כניסה ופרטי תפעול (ראו פערים). הסטטוס שונה מ-partial בדוח המקור.
- נפתח בבדיקה זו: כן — https://historicengland.org.uk/listing/the-list/list-entry/1217742

## PLACE-0034 | מוזיאון העיצוב | Design Museum
- שם בעברית ובאנגלית: מוזיאון העיצוב | Design Museum
- זהות/סיווג: Design Museum [designmuseum](https://designmuseum.org/plan-your-visit)
- שמות חלופיים: null
- אזור: 224–238 Kensington High Street, London W8 6AG. borough ומתחם משותף: לא אומתו. [designmuseum](https://designmuseum.org/plan-your-visit)
- כתובת: אותה כתובת. כניסת קהל נפרדת לא אומתה.
- אתר רשמי: [https://designmuseum.org/plan-your-visit](https://designmuseum.org/plan-your-visit) - lat / lon / point_type / accuracy: null
- מקור נקודתי: null
- מצב ביקור: פתוח, אבל סגור ב-24, 25 ו-26.12.2026 ונפתח מחדש ב-27.12.2026. סגור גם ב-25.1.2027. [designmuseum](https://designmuseum.org/plan-your-visit)
- שעות: ב'–ה' 10:00–17:00. ו'–א' 10:00–18:00. [designmuseum](https://designmuseum.org/plan-your-visit)
- חריגים: סגירת חג כמצוין למעלה. שיפוצים: לא נבדקו. - price_GBP: התצוגה הקבועה Designer Maker User חינם, ב-Level 2. מחירי תערוכות זמניות לא נמצאו. [designmuseum](https://designmuseum.org/plan-your-visit)
- מחיר: התצוגה הקבועה Designer Maker User חינם, ב-Level 2. מחירי תערוכות זמניות לא נמצאו. [designmuseum](https://designmuseum.org/plan-your-visit)
- הזמנה: מומלץ להזמין מראש לתערוכות בתשלום. סיור חובה: null. [designmuseum](https://designmuseum.org/plan-your-visit)
- נגישות: קיים עמוד מידע נגישות, אך תוכנו לא נפתח. [designmuseum](https://designmuseum.org/plan-your-visit)
- recheck_before_visit: שעות, תערוכות, מחיר. קישור: [https://designmuseum.org/plan-your-visit](https://designmuseum.org/plan-your-visit)
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): designmuseum.org/plan-your-visit (כתובת, שעות, חריגי חג, חינם מול תשלום).
- פערים: רוב קישורי ההתחלה לא נפתחו (הסיפור, Head of Invention, Architectural Record, Designer Maker User). קואורדינטות, תחבורה, borough, נגישות מפורטת.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0035 | ארמון קנזינגטון | Kensington Palace
- שם בעברית ובאנגלית: ארמון קנזינגטון | Kensington Palace
- זהות/סיווג: Kensington Palace, בניהול Historic Royal Palaces [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- שמות חלופיים: null
- אזור: Kensington Gardens, London W8 4PX. borough לא אומת. [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- כתובת: אותה כתובת. כניסת קהל מדויקת לא אומתה.
- אתר רשמי: [https://www.hrp.org.uk/kensington-palace/](https://www.hrp.org.uk/kensington-palace/) - lat / lon / point_type / accuracy / location_source: null
- מצב ביקור: פתוח חלקית. הדירות הממלכתיות של המלכה (Queen's State Apartments) סגורות עד אביב 2027 לצורך הצגה מחדש. גלריית המלך (King's Gallery) סגורה בגלל תיקוני גג. [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- שעות: לפי העמוד הרשמי, בשבוע שבו נבדק: 21–22.12 סגור. 23.12 10:00–16:00. 24, 25 ו-26.12 סגור. 27.12 10:00–16:00. כניסה אחרונה 15:00. לא נמצא לוח שבועי קבוע. [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- חריגים: סגור היום, 24.12.2026. [hrp.org](https://www.hrp.org.uk/kensington-palace/) - price_GBP: מבוגר מ-£16, ילד (מתחת ל-16) £8, חברים חינם. המחיר "מ-", לא כולל תרומה. [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- מחיר: מבוגר מ-£16, ילד (מתחת ל-16) £8, חברים חינם. המחיר "מ-", לא כולל תרומה. [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- הזמנה: null
- נגישות: null
- recheck_before_visit: שעות, אילו חלקים פתוחים, מחיר. קישור: [https://www.hrp.org.uk/kensington-palace/](https://www.hrp.org.uk/kensington-palace/)
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): hrp.org.uk/kensington-palace/. העמוד מראה שהתערוכה "Victoria: A Royal Childhood" פתוחה בשעות הארמון. הקישור הנפרד שלה לא נפתח. [hrp.org](https://www.hrp.org.uk/kensington-palace/)
- פערים: קואורדינטות, תחבורה, נגישות, הזמנה מראש, שני קישורי היסטוריה.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0036 | בית לייטון | Leighton House
- שם בעברית ובאנגלית: בית לייטון | Leighton House
- זהות/סיווג: Leighton House Museum, בניהול RBKC Museums [rbkc.gov](https://www.rbkc.gov.uk/museums/leighton-house)
- שמות חלופיים: Leighton House Museum [visitlondon](https://www.visitlondon.com/things-to-do/place/121581-leighton-house-museum)
- אזור: 12 Holland Park Road, London W14 8LZ. borough הוא כנראה RBKC, אך לא אומת במפורש. [rbkc.gov](https://www.rbkc.gov.uk/museums/leighton-house)
- כתובת: אותה כתובת. כניסת קהל מדויקת לא אומתה. הכרטיס מכסה גם את Sambourne House כמקום נפרד, ויש כרטיס משותף. [rbkc.gov](https://www.rbkc.gov.uk/museums/plan-your-visit)
- אתר רשמי: [https://www.rbkc.gov.uk/museums/leighton-house](https://www.rbkc.gov.uk/museums/leighton-house) - lat / lon / point_type / accuracy / location_source: null
- מצב ביקור: פתוח. חלק מהאגף החדש חינם. [rbkc.gov](https://www.rbkc.gov.uk/museums/visit-us)
- שעות: ד'–ב' 10:00–17:30. כניסה אחרונה 16:30. סגור בימי ג'. הגן נסגר ב-17:00. [rbkc.gov](https://www.rbkc.gov.uk/museums/plan-your-visit)
- חריגים: חגים ושיפוצים לא אומתו. סתירה: Visit London מציג £9 וסופ"ש בלבד, כנראה מיושן. whichmuseum מציג שעות של סופ"ש בלבד. העמוד הרשמי גובר. [visitlondon](https://www.visitlondon.com/things-to-do/place/121581-leighton-house-museum) - price_GBP: מבוגר £14, הנחה £10, ילדים 6–18 £6. כרטיס משותף למבוגר £23. התערוכות הזמניות כלולות בכרטיס. [rbkc.gov](https://www.rbkc.gov.uk/museums/plan-your-visit)
- מחיר: מבוגר £14, הנחה £10, ילדים 6–18 £6. כרטיס משותף למבוגר £23. התערוכות הזמניות כלולות בכרטיס. [rbkc.gov](https://www.rbkc.gov.uk/museums/plan-your-visit)
- הזמנה: לא חובה. אפשר לקנות בדלפק או מראש. הזמנה מראש מומלצת. [rbkc.gov](https://www.rbkc.gov.uk/museums/plan-your-visit)
- recheck_before_visit: שעות חג, מחיר. קישור: [https://www.rbkc.gov.uk/museums/plan-your-visit](https://www.rbkc.gov.uk/museums/plan-your-visit)
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): עמודי rbkc.gov.uk/museums, ופורטל הכרטיסים Digitickets (נבדק ב-21.12.2026). [leightonhouse.digitickets.co](https://leightonhouse.digitickets.co.uk/faqs)
- פערים: ארבעת קישורי ההתחלה (londonxlondon, Londonist, RIBAJ) לא נפתחו. קואורדינטות, תחבורה, נגישות.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0037 | טייט מודרן | Tate Modern
- שם בעברית ובאנגלית: טייט מודרן | Tate Modern
- זהות/סיווג: Tate Modern [tate.org](https://www.tate.org.uk/visit/tate-modern)
- שמות חלופיים: null
- אזור: Bankside, London SE1 9TG. borough לא אומת. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- כתובת: כניסה דרך רמפת Turbine Hall או דרך Blavatnik Building. הכניסה הדרומית של Blavatnik Building דרך Park Street משמשת לנגישות. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- אתר רשמי: [https://www.tate.org.uk/visit/tate-modern](https://www.tate.org.uk/visit/tate-modern) - lat / lon / point_type / accuracy / location_source: null
- מצב ביקור: פתוח. סגור ב-24, 25 ו-26.12.2026. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- שעות: א'–ה' 10:00–18:00. ו'–ש' 10:00–21:00. כניסה אחרונה 30 דקות לפני הסגירה. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- חריגים: סגירת חג כמצוין. שיפוצים לא אומתו. - price_GBP: הכניסה לאוסף חינם. תערוכות בתשלום, ללא מחיר שנמצא. הנחות לבעלי מוגבלות, ומלווה חינם. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- מחיר: הכניסה לאוסף חינם. תערוכות בתשלום, ללא מחיר שנמצא. הנחות לבעלי מוגבלות, ומלווה חינם. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- הזמנה: מומלץ לתערוכות. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- נגישות: 12 חניות נכים דרך Park Street, בהזמנה של 24 שעות מראש. השאלת כיסא גלגלים. קטנוע בהזמנה של 24 שעות. שירותים נגישים בכל קומה. סיורי מגע בהזמנה. [tate.org](https://www.tate.org.uk/visit/tate-modern)
- recheck_before_visit: שעות, תערוכות. קישור: [https://www.tate.org.uk/visit/tate-modern](https://www.tate.org.uk/visit/tate-modern)
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): tate.org.uk/visit/tate-modern.
- פערים: קישורי Herzog & de Meuron ועמוד ההיסטוריה של Tate לא נפתחו. קואורדינטות, תחבורה, borough.
- סטטוס בדוח המקור: partial ## סיכום - נבדקו: 0033, 0034, 0035, 0036 ו-0037, כולן partial. - חסר בכל המזהים: קואורדינטות WGS84, point_type, מקור מפה שנפתח בפועל, תחבורה ציבורית רשמית. - נפתחו מקורות התחלה מתוך הרשימה: Historic England ושני עמודי Londonist (0033), designmuseum.org/plan-your-visit (0034), hrp.org.uk/kensington-palace/ (0035) ו-tate.org.uk/visit/tate-modern (0037). - שאר קישורי ההתחלה לא נפתחו. המקורות הרשמיים הנוספים שהוספתי נוספו כי הם רלוונטיים. - אין בטיוטה או במקורות הוכחה לכך שיש מקום שחסום באופן מלא, ולכן אף מזהה לא סומן blocked.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0038 | המכון הבריטי לקולנוע | BFI Southbank
- שם בעברית ובאנגלית: המכון הבריטי לקולנוע | BFI Southbank
- זהות/סיווג: BFI Southbank, a venue of the British Film Institute. The BFI is a registered charity governed by Royal Charter, founded 1933 (about-bfi). The BFI Mediatheque and the BFI Reuben Library are parts of the same venue (bfi-southbank, mediatheque).
- שמות חלופיים: BFI Southbank; BFI Mediatheque (free viewing space); BFI Reuben Library; BFI Riverfront (bar/restaurant). Hebrew name from the draft, not verified.
- אזור: South Bank, London SE1. Borough: null (not stated on the page; not verified).
- כתובת: Belvedere Road, South Bank, London SE1 8XT. This is the address on the official page. The page does not say it is the audience entrance.
- אתר רשמי: https://www.bfi.org.uk/bfi-southbank
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open. "Four screens open seven days a week". The Mediatheque and Reuben Library are free (bfi-southbank). It is a shared complex, not a single hall.
- שעות: Box office 11:00-20:45, opens 30 minutes before the first screening (bfi-southbank). Mediatheque Tue-Sun 11:00-21:00, closed Mon except Bank Holidays (mediatheque). Reuben Library hours: null. Screening times: null.
- חריגים: Mediatheque may close for private bookings and events. The page contained a notice of a 13:30 opening on Tue 15 December (no year given; it looks like an old notice). Hours for 24-26 Dec and 1 Jan: null, not stated. Seasonality and renovation: null. - price_GBP: Mediatheque and library free (bfi-southbank). The page headline "£4 cinema tickets" has no terms in the extract, so it is unclear whether it is fixed or a promotion. Standard ticket price: null.
- מחיר: Mediatheque and library free (bfi-southbank). The page headline "£4 cinema tickets" has no terms in the extract, so it is unclear whether it is fixed or a promotion. Standard ticket price: null.
- הזמנה: Tickets for screenings via box office, phone 020 7928 3232 (bfi-southbank). A tour requirement: null.
- נגישות: A dedicated "Accessibility at BFI Southbank" page exists but was not opened. Details: null.
- recheck_before_visit: Screening times and prices, Mediatheque hours, holiday closures. Operator: https://www.bfi.org.uk/bfi-southbank and the Mediatheque page.
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.bfi.org.uk/bfi-southbank (sections "Where to find us", "Make the most of your visit"). Supports the address, box office hours, seven-day opening, and free library and Mediatheque.   - https://www.bfi.org.uk/bfi-national-archive/watch-archive-collections/visit-us-view-archive-material/bfi-mediatheque (section "Opening hours"). Supports the Mediatheque hours, Monday closure and occasional private closures.   - https://www.bfi.org.uk/about-bfi. Supports the charity and Royal Charter status.
- פערים: coordinates, entrance, borough, transport, accessibility details, tickets, holiday hours, visit time, architectural sources (Carmody Groarke, RIBAJ) not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0039 | מוזיאון הגנים | Garden Museum
- שם בעברית ובאנגלית: מוזיאון הגנים | Garden Museum
- זהות/סיווג: Garden Museum, a registered charity no. 1088221. The site describes it as "Britain's only museum dedicated to gardens" (gardenmuseum.org.uk/visit).
- שמות חלופיים: null
- אזור: On the Thames, next to Lambeth Palace, opposite Parliament. Borough: Lambeth by implication only (the address is in Lambeth and the museum is for "Lambeth community organisations"); not stated outright on the page.
- כתובת: Lambeth Palace Road, London SE1 7LB (official page). Audience entrance: the page mentions the Lambeth Palace forecourt "next to the museum entrance" but gives no entrance address. Entrance not verified.
- אתר רשמי: https://gardenmuseum.org.uk/visit/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open. A separate site from Lambeth Palace, next door. The courtyard garden and a community garden are "open to all" per the page.
- שעות: Closed Mon. Tue-Fri 10:00-16:00. Sat-Sun 10:00-17:00. Last admission 30 minutes before closing. The café has separate hours (not opened).
- חריגים: The "amended opening hours" list on the page has dates without years (7 Oct, 8 Oct, 21 Oct, 2 Nov, 7 Nov, 28 Nov, 12 Dec). It is unclear whether they are for 2026, and "Monday 12 December" is a closing time on a day the museum is normally closed, which looks like a contradiction. None applies to 24 Dec or the holidays; the 24-26 Dec and 1 Jan hours are null (unknown). - price_GBP: Adult 16; senior 65+ 13; student 9; unemployed 9; Art Pass 8; child 7-18 9; child up to 6 free; family 1 (1+1) 20; family 2 (2+2) 40; free for Friends, Patrons, carers and the Community Access Scheme. Page: "Today's admission prices... may differ in future depending on programming". Fixed versus exhibition-related: not stated.
- מחיר: Adult 16; senior 65+ 13; student 9; unemployed 9; Art Pass 8; child 7-18 9; child up to 6 free; family 1 (1+1) 20; family 2 (2+2) 40; free for Friends, Patrons, carers and the Community Access Scheme. Page: "Today's admission prices... may differ in future depending on programming". Fixed versus exhibition-related: not stated.
- הזמנה: Not required by the page (not stated). Groups of 10+ via a group visits page (not opened).
- נגישות: The page says all stations have step-free access (check TfL). Accessible parking permit for the Lambeth Palace forecourt with advance notice by email (info@gardenmuseum.org.uk). No cloakroom. Large bags and suitcases are not accepted. An "Access" page exists but was not opened.
- recheck_before_visit: Hours and amended hours, prices, café, exhibitions, bag policy. Operator: https://gardenmuseum.org.uk/visit/
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://gardenmuseum.org.uk/visit/ (sections "Opening hours", "Admission Costs", "Upcoming amended opening hours", "How to get here"). Supports all items above.
- פערים: coordinates, entrance, borough (explicit), visit time, access page, exhibition pricing, Londonist and RIBAJ not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0040 | ארמון למבת' | Lambeth Palace
- שם בעברית ובאנגלית: ארמון למבת' | Lambeth Palace
- זהות/סיווג: Lambeth Palace, the London home of the Archbishop of Canterbury (archbishopofcanterbury.org visit page).
- שמות חלופיים: null
- אזור: On the south bank of the Thames, between Westminster Bridge and Lambeth Bridge. Borough: null (not stated on the page).
- כתובת: null. The visit page gives no public address. The Library address (15 Lambeth Palace Road, SE1 7JT) is a different venue, so I do not use it here. Management address: not used.
- אתר רשמי: https://www.archbishopofcanterbury.org/lambeth-palace/visit
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Not open for general walk-in visits. The page says that "on selected days" you can explore the Great Hall, Chapel, Guard Room and other rooms, through tours and open days (page section "Tours and open days"). It is a private residence with seasonal and ticketed events. The page shows no date-specific availability.
- שעות: null (no regular hours)
- חריגים: There were two Christmas concerts (5 Dec and 17 Dec, 19:30), both before the query date. Tickets via St Martin's Voices, not the Palace. - price_GBP: null (no price on the page)
- מחיר: null (no price on the page)
- הזמנה: Tours and open days only on selected days. Dates and booking: null. The page points to a newsletter sign-up for updates.
- נגישות: Step-free access to most areas; the team can assist. A full accessibility page is linked but not opened.
- recheck_before_visit: Tour and open-day dates, booking, prices. Operator: https://www.archbishopofcanterbury.org/lambeth-palace/visit
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.archbishopofcanterbury.org/lambeth-palace/visit (sections "Tours and open days", "Accessibility and facilities", "How to find us"). Supports the access model, transport and accessibility.
- פערים: public address, borough, coordinates, entrance, tour dates and prices, "inside-lambeth-palace" page and RIBAJ not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0052 | ספריית ארמון למבת' | Lambeth Palace Library
- שם בעברית ובאנגלית: ספריית ארמון למבת' | Lambeth Palace Library
- זהות/סיווג: Lambeth Palace Library, a reading-room-based research library. A separate unit from the Palace and from the Garden Museum. A separate site or a shared complex: not verified.
- שמות חלופיים: Bibliotheca Lambethana (a heading on the page; not confirmed as an alias).
- אזור: Lambeth. Borough: null.
- כתובת: 15 Lambeth Palace Road, London SE1 7JT (official page). Reader entrance: not verified.
- אתר רשמי: https://www.lambethpalacelibrary.info/using-the-library/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open to registered readers by booking. It is not a walk-in tourist site.
- שעות: Reading Room Mon, Wed, Fri 10:00-17:00 (last entry 16:40). Tue 11:00-17:00 (last entry 16:40). Thu 10:00-19:15 (last entry 18:45). Saturday opening is listed as "2027" (no date). Sat and Sun: null.
- חריגים: "Upcoming closures, 2026" is a heading on the page but the dates were not in the extract: null. Holiday closures: null. - price_GBP: null (not stated)
- מחיר: null (not stated)
- הזמנה: Registration and booking are required. The page strongly recommends booking at least two working days in advance. Details on "registering-and-booking", which was not opened.
- נגישות: A "Getting here" page mentions disabled parking booking. Details: null.
- recheck_before_visit: Closure dates, Saturday opening, registration. Operator: https://www.lambethpalacelibrary.info/using-the-library/
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.lambethpalacelibrary.info/using-the-library/ (sections "Opening Hours", "Contact and Travel"). Supports the hours, advance booking and address.
- פערים: closure dates, coordinates, entrance, transport, accessibility, booking page, building history pages and RIBAJ not opened.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0041 | המוזיאון האימפריאלי למלחמה | Imperial War Museum
- שם בעברית ובאנגלית: המוזיאון האימפריאלי למלחמה | Imperial War Museum
- זהות/סיווג: IWM London (Imperial War Museums). It is one of several IWM branches, so the identifier refers to the London branch.
- שמות חלופיים: IWM London
- אזור: Lambeth Road, London SE1 6HZ. Borough: null (not stated on the page).
- כתובת: Lambeth Road, London SE1 6HZ (official page). Audience entrance: not verified.
- אתר רשמי: https://www.iwm.org.uk/visits/iwm-london
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: Open. Free entry, no booking needed (official page).
- שעות: Daily 10:00-18:00. Day-by-day hours: not given beyond the daily range. Last admission: null.
- חריגים: Closed 24-26 December. The query date, 24 Dec 2026, falls in this closure, so the museum is closed today. The page says "Open every day except 24 to 26 December" with no year stated, so I am assuming it applies to 2026 but cannot confirm that. - price_GBP: Entry free (permanent). The exhibition "Childhood in War" (31 Jul 2026 - 28 Feb 2027) is also free. "Hidden History: India's Second World War" opens 12 Feb 2027 (price: null).
- מחיר: Entry free (permanent). The exhibition "Childhood in War" (31 Jul 2026 - 28 Feb 2027) is also free. "Hidden History: India's Second World War" opens 12 Feb 2027 (price: null).
- הזמנה: Not needed for entry.
- נגישות: null (the page did not cover it)
- recheck_before_visit: Hours, exceptions, new exhibitions. Operator: https://www.iwm.org.uk/visits/iwm-london
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.iwm.org.uk/visits/iwm-london (sections "Opening Times", "Location", "Childhood in War"). Supports free entry, hours, 24-26 Dec closure and address.
- פערים: coordinates, entrance, transport, accessibility, borough, galleries closed for renovation (not verified), history pages and RIBAJ not opened.
- סטטוס בדוח המקור: partial ## Summary - Checked (partially): PLACE-0038, PLACE-0039, PLACE-0040, PLACE-0052, PLACE-0041. - Missing for all five: lat/lon with a map source, entrance verification, point_type, accuracy, recommended_minutes, and borough stated by the operator. - Missing by place:   - 0038: accessibility details and ticket prices.   - 0039: year of the amended hours (and the apparent 12 December inconsistency).   - 0040: public address, tour dates and prices.   - 0052: closure dates, transport and booking details.   - 0041: transport and accessibility. - Contradiction or uncertainty: PLACE-0038 has a Mediatheque notice dated "Tuesday 15 December" with no year. PLACE-0039 has amended-hours dates without a year. - Blocked: none.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0042 | בית פרויד | Freud Museum London
- שם בעברית ובאנגלית: בית פרויד | Freud Museum London
- זהות/סיווג: Freud Museum London, בית הפרטי של זיגמונד ואנה פרויד, מוזיאון-צדקה (Registered charity 1112854). מקום נפרד.
- שמות חלופיים: null (לא נבדקו שמות חלופיים)
- אזור: Hampstead, London NW3. borough: null (לא אומת במקור שנפתח)
- כתובת: 20 Maresfield Gardens, Hampstead, London NW3 5SX. כניסת קהל: "מחלק האחורי של הבית, מסומנת בשילוט" (FAQ בדף visit). לא נקבע מיקום מדויק.
- אתר רשמי: https://www.freud.org.uk/visit/
- lat: null
- lon: null
- point_type: null (כניסה אחורית לא נמדדה; לא להציג סיכת מבנה ככניסה)
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור בכרטיס; כניסה אחורית. גישה לקומה ראשונה מוגבלת (ראו accessibility).
- שעות: רביעי–ראשון 10:30–17:00; שני ושלישי סגור (https://www.freud.org.uk/visit/, "Opening Times")
- חריגים: חגים 2026 לפי הדף: 23.12 פתוח; 24.12, 25.12, 26.12 סגור; 27.12 פתוח; 31.12 פתוח; 1.1.2027 סגור. כלומר היום (24.12.2026) סגור. סגור 3.4 ו-5.4, פתוח 4.4, סגור 31.8. שעת כניסה אחרונה: null. - price_GBP: מבוגר 16.90 עם תרומה / 14.90 בלי; הנחה 14.90/12.90; גיל 12–16: 11.00/9.00; עד 12 חינם; חברים חינם. כרטיס כולל תערוכה ומדריך שמע. תערוכות מוצגות כחלק מהכרטיס (הדף מציג בו-זמנית "40 Objects, 40 Years" ו-"Freud and Latin America" בדפים שונים - סתירה בין דפים לגבי התערוכה הנוכחית).
- מחיר: מבוגר 16.90 עם תרומה / 14.90 בלי; הנחה 14.90/12.90; גיל 12–16: 11.00/9.00; עד 12 חינם; חברים חינם. כרטיס כולל תערוכה ומדריך שמע. תערוכות מוצגות כחלק מהכרטיס (הדף מציג בו-זמנית "40 Objects, 40 Years" ו-"Freud and Latin America" בדפים שונים - סתירה בין דפים לגבי התערוכה הנוכחית).
- הזמנה: כרטיס לתאריך ושעה, מומלץ להזמין מראש; "drop in ומקום ברגע האחרון מתקבלים". כרטיסים לא מוחזרים; החלפה במייל.
- נגישות: קומה ראשונה לא נגישה לכולם; יש דפי תערוכה למי שאינו יכול לעלות; כרטיס מלווה חינם; חניית נכים בחצר; טלפון +44 20 7435 2002.
- recheck_before_visit: שעות, חריגי חג, מחירים, התערוכה הנוכחית, זמינות כרטיסים - https://www.freud.org.uk/visit/
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.freud.org.uk/visit/ - שעות, חגים 2026, מחירים, כניסה אחורית, תחבורה, נגישות   - https://www.freud.org.uk/about-us/the-house/ - כתובת, שעות, מחירים (עקבי עם visit)   - https://www.freud.org.uk/about-us/the-house/sigmund-freuds-famous-psychoanalytic-couch/ - לא תומך בשדות ביקור מעבר לשעות ומחירים; תוכן היסטורי, לא נבדק   - לא נפתחו: anna-freuds-story, schools/resources
- פערים: קואורדינטות כניסה; borough; aliases; כניסה אחרונה; סתירת תערוכה
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0043 | קנווד האוס | Kenwood House
- שם בעברית ובאנגלית: קנווד האוס | Kenwood House
- זהות/סיווג: Kenwood, בית היסטורי בניהול English Heritage, על שולי Hampstead Heath. מקום נפרד (בית + אחוזה/פארק של 112 דונם לפי האתר, "acres").
- שמות חלופיים: "Kenwood" (שם המפעיל)
- אזור: Hampstead, London NW3. borough: null
- כתובת: Hampstead Lane, Hampstead, Greater London, NW3 7JR. כניסת קהל לבית: null (לא אומת)
- אתר רשמי: https://www.english-heritage.org.uk/visit/places/kenwood/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח; כניסה חופשית. הבית והאחוזה (Estate) והקפה הם שירותים נפרדים בשעות שונות בחגים.
- שעות: הבית: מדי יום 10:00–16:00, כניסה אחרונה 15:30. שעות האחוזה והקפה בימים רגילים: null.
- חריגים: הבית סגור 24, 25, 26.12; האחוזה והקפה פתוחים 24 ו-26.12, סגורים 25.12. כלומר היום הבית סגור והאחוזה פתוחה. "Community Christmas Wreath Trail" 5.12.2026–3.1.2027, 10:00–16:00. - price_GBP: 0 (כניסה חופשית). תערוכות זמניות: null.
- מחיר: 0 (כניסה חופשית). תערוכות זמניות: null.
- הזמנה: לא חובה; הזמנה חינמית אונליין מבטיחה כניסה.
- נגישות: null (לא נפתח דף נגישות)
- recheck_before_visit: שעות הבית והאחוזה, חריגי חג, הזמנה - https://www.english-heritage.org.uk/visit/places/kenwood/
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.english-heritage.org.uk/visit/places/kenwood/ - כתובת, שעות, חגים, חינם, הזמנה   - לא נפתחו: history, history-stories, dido-belle, collections
- פערים: קואורדינטות; transport; accessibility; borough; שעות האחוזה; כניסות נפרדות; זמן ביקור
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0044 | הייגייט סמטרי | Highgate Cemetery
- שם בעברית ובאנגלית: הייגייט סמטרי | Highgate Cemetery
- זהות/סיווג: Highgate Cemetery, בית קברות פעיל ויעד מורשת בניהול Friends of Highgate Cemetery Trust (Registered Charity 1058392). מתחם משותף: צד מערב וצד מזרח, כרטיס אחד לשניהם.
- שמות חלופיים: West Cemetery / East Cemetery (צדדים; לפי המפעיל "West side", "East side")
- אזור: Highgate, London N6. borough: null
- כתובת: Highgate Cemetery, Swain's Lane, London N6 6PJ. שער ראשי של הצד המערבי וכניסה לצד המזרחי הם נקודות נפרדות; כתובתן המדויקת נפרדת: null. what3words: window.pouch.career.
- אתר רשמי: https://highgatecemetery.org/visit
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור בכרטיס; שני הצדדים נפתחים לביקור חופשי בלי סיור (מאז 2020 לפי האתר). הכנסייה חינם (תפילה פרטית). פעיל לקבורה - גישה עלולה להיות מוגבלת בזמן לוויות ומזג אוויר קשה.
- שעות: מרץ–אוקטובר: 10:00–17:00, כניסה אחרונה 16:30. נובמבר–פברואר: 10:00–16:00, כניסה אחרונה 15:30. מדי יום.
- חריגים: סגור 25 ו-26.12. היום (24.12.2026): פתוח לפי הכלל החורפי (10:00–16:00, כניסה אחרונה 15:30). חריג ל-24.12 לא פורסם בדף. - price_GBP: כניסה כללית: null (המחיר לא הופיע בדף). סיור פרטי: מבוגר 20, ילד 8–17: 9, סטודנט 12 (מינימום 10 משתתפים). ביקור קבוצתי בלי סיור: 12 / 5 / 10.
- מחיר: כניסה כללית: null (המחיר לא הופיע בדף). סיור פרטי: מבוגר 20, ילד 8–17: 9, סטודנט 12 (מינימום 10 משתתפים). ביקור קבוצתי בלי סיור: 12 / 5 / 10.
- הזמנה: לא חובה לכניסה פרטית; סיורים מומלצים ומוצמדים לכרטיס; תאריכי סיור נפתחים 4 שבועות מראש. קבוצות של 10+ חייבות להזמין בהתראה של שבועיים; אין סיורים פרטיים בסופ"ש. סיור: כ-75 דקות, באנגלית.
- נגישות: צד מערב: שני מדרגות מהכניסה לחצר, מדרגות עם מעקה, שבילים תלולים, חלקם חצץ/דשא. צד מזרח: שיפוע מתון, בלי מדרגות, נגיש יותר לכיסא גלגלים. שירותים נגישים בחצר המערבית. אין Changing Places. חניית Blue Badge בהזמנה 2 ימי עבודה מראש. כלבי נחייה בלבד.
- recheck_before_visit: שעות, מחיר כניסה, סיורים, חסימות לווייה/מזג אוויר - https://highgatecemetery.org/visit
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://highgatecemetery.org/visit - כתובת, שעות, חריגי חג, נגישות, סיורים, מחירי קבוצות   - לא נפתחו: Historic England 1000810, 1378868, 1378931, 1403424; London Museum; visitlondon; londonburialgrounds
- פערים: מחיר כניסה כללי; קואורדינטות לשתי הכניסות; borough; transport; זהות רשמית (רישום מורשת לא נבדק)
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0045 | בית וויליאם מוריס | William Morris Gallery
- שם בעברית ובאנגלית: בית וויליאם מוריס | William Morris Gallery
- זהות/סיווג: William Morris Gallery, מוזיאון עירוני בניהול London Borough of Waltham Forest; בניין Grade II*; מוסד נפרד בתוך Lloyd Park (פארק נפרד).
- שמות חלופיים: null
- אזור: Walthamstow, London E17. borough: Waltham Forest
- כתובת: Lloyd Park, Forest Road, Walthamstow, London E17 4PP. כניסת קהל: null (לא אומת; כתובת הנהלה/ארגון זהה לכתובת הפארק).
- אתר רשמי: https://www.walthamforest.gov.uk/libraries-arts-parks-and-leisure/arts-and-culture/william-morris-gallery
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח; כניסה חופשית (תרומה מומלצת). נפתח מחדש באוגוסט 2012 לאחר שיפוץ מרכזי (לפי הדף).
- שעות: שני סגור; שלישי–ראשון 10:00–17:00. כניסה אחרונה: null.
- חריגים: חריגי חג לדצמבר 2026: null (לא פורסם בדף שנפתח); אין להסיק שהיום פתוח למרות שחמישי רגיל 10:00–17:00. דף עודכן 19.3.2026 והבדיקה הבאה 19.3.2027. - price_GBP: 0 (תרומה מומלצת). תערוכות זמניות: null.
- מחיר: 0 (תרומה מומלצת). תערוכות זמניות: null.
- הזמנה: null
- נגישות: null (הדף מפנה ל-accessibility statement, לא נפתח)
- recheck_before_visit: שעות, חגים, תערוכות - אתר Waltham Forest לעיל. הדף מציין תקלות בטפסים מקוונים.
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.walthamforest.gov.uk/.../william-morris-gallery - כתובת, borough, שעות, כניסה חופשית, מצב שיפוץ היסטורי   - לא נפתחו: V&A (2 דפים), Londonist, Lloyd Park
- פערים: קואורדינטות; חגים; transport; accessibility; זמן ביקור; ההפרדה בין כניסת הגלריה לכניסות הפארק
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0046 | בית צ'יזוויק | Chiswick House
- שם בעברית ובאנגלית: בית צ'יזוויק | Chiswick House
- זהות/סיווג: Chiswick House & Gardens, בניין היסטורי וגנים בניהול Chiswick House and Gardens Trust (Registered Charity 1109239). מתחם משותף: הבית, הגנים (65 דונם, "acres" לפי האתר), Kitchen Garden, קפה, סטודיו אמנים. מוצג באתר English Heritage כרשומה היסטורית; מפעיל הביקור הוא ה-Trust.
- שמות חלופיים: "Chiswick House & Gardens"
- אזור: Chiswick, London W4. borough: null (הדף מזכיר Hounslow כמנהלת החניה, לא כ-borough רשמי של האתר)
- כתובת: Burlington Lane, Chiswick, London W4 2RP. SatNav: W4 2QN, למכוניות.
- אתר רשמי: https://chiswickhouseandgardens.org.uk/plan-your-visit/opening-times-and-prices/
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null. הערה: הדף מפרסם "Latitude 51.483279, Longitude -0.258700" לצורך SatNav (W4 2QN). זה אינו כניסה מאומתת ואינו נקודת בניין מאומתת; לא להשתמש בלי אימות מול מקור מפה.
- מצב ביקור: הגנים פתוחים לציבור, חינם. הבית סגור לציבור עד קיץ 2027 ("will reopen in early summer 2027"); סיורי קבוצות זמינים. Kitchen Garden פתוח בחלק מהימים.
- שעות: גנים: מדי יום 07:00 עד שקיעה. דצמבר: סגירה 17:00; ינואר: 18:00. חנות: 1.11–24.12, 09:30–16:40. Kitchen Garden: חמישי ושישי עד חג המולד. עגלת תוצרת: חמישי מ-11:00 (בדף מופיע גם "חמישי ושבת" - סתירה פנימית).
- חריגים: חג המולד: null; סגירות לאירועים פרטיים מפורסמות בדף Planned Closures שלא נפתח. - price_GBP: גנים 0; בית: null (סגור); Kitchen Garden 0.
- מחיר: גנים 0; בית: null (סגור); Kitchen Garden 0.
- הזמנה: גנים: לא. סיורי קבוצות: בהזמנה.
- נגישות: קומת קרקע נגישה (חלק מהפתחים צרים); הקומה הראשית רק במדרגות ספירליות תלולות, בלי מעלית ובלי גישה לכיסא גלגלים; טאבלט עם סיור וירטואלי. שבילי גנים בעיקר מישוריים/חצץ; גשר Classic Bridge תלול ויש עקיפה. קפה מישורי עם דלתות אוטומטיות; שירותים נגישים. חניית נכים מוקדמת בהזמנה במייל.
- recheck_before_visit: מועד פתיחת הבית, שעות סגירה של הגנים, Planned Closures - https://chiswickhouseandgardens.org.uk/plan-your-visit/opening-times-and-prices/
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - .../opening-times-and-prices/ - שעות, סגירת הבית, חנות, Kitchen Garden   - .../access/ - נגישות   - .../getting-to-chiswick-house/ - תחבורה, SatNav   - לא נפתחו: English Heritage history, our-story, Historic England 1000111, DCMS, Royal Academy
- פערים: קואורדינטות כניסה; borough; שער כניסה ראשי; Planned Closures; זמן ביקור; מחיר הבית לאחר פתיחה
- סטטוס בדוח המקור: partial ## סיכום נבדקו: PLACE-0042, 0043, 0044, 0045, 0046. כולם partial; אין blocked. חסר בכולם: קואורדינטות מאומתות ונקודות כניסה ממקור מפה שנפתח. חסר גם: borough ב-0042, 0043, 0044 ו-0046. חסרים ספציפית: מחיר כניסה ל-0044; transport ו-accessibility ל-0043 ו-0045; חריגי חג ל-0045. סתירות: תערוכה נוכחית ב-Freud ויום עגלת התוצרת ב-Chiswick.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0047 | מוזיאון הרציפים של לונדון (Museum of London Docklands)
- שם בעברית ובאנגלית: מוזיאון הרציפים של לונדון (Museum of London Docklands)
- זהות/סיווג: London Museum Docklands, שוכן ב-No. 1 Warehouse. זהו אתר נפרד מ-London Museum ב-Smithfield (EC1A 9AG), שהוא אתר אחות ולא אותו מקום.
- שמות חלופיים: Museum of London Docklands (השם הקודם, כך מופיע ב-Open House). London Museum Docklands (השם הנוכחי באתר המפעיל).
- אזור: West India Quay, Isle of Dogs / Canary Wharf, E14. ה-borough לא נקבע (null). דף Open House מזכיר את מועצת Tower Hamlets רק בהקשר של פסל מילאן. אין זה הוכחה ל-borough של האתר.
- כתובת: No. 1 Warehouse, West India Quay, London E14 4AL. זו כתובת האתר כפי שמפורסמת בדף המפעיל. כתובת פתח הכניסה המדויק לא אומתה.
- אתר רשמי: https://www.londonmuseum.org.uk/docklands
- lat: null
- lon: null
- point_type: null. כניסת קהל לא מאומתת, ולא נבדקה נקודת מבנה ממקור מפה.
- דיוק/מגבלה: null
- מקור נקודתי: null. לא נפתח מקור מפה.
- מצב ביקור: פתוח לציבור, לפי הדף החי של המפעיל. הגלריות החינמיות פתוחות.
- שעות: כל יום 10:00–17:00. הגלריות מתחילות להיסגר בסביבות 16:40 (דף Warehouse of the World).
- חריגים: סגור ב-24, 25 ו-26 בדצמבר. לכן המוזיאון סגור היום, 2026-12-24. לא נבדקו חריגי חג נוספים. - price_GBP: הדף של Warehouse of the World מגדיר את הגלריות כ-"free galleries". לא נמצא בדפים שנפתחו מחיר מפורש לכניסה כללית או לתערוכות (null).
- מחיר: הדף של Warehouse of the World מגדיר את הגלריות כ-"free galleries". לא נמצא בדפים שנפתחו מחיר מפורש לכניסה כללית או לתערוכות (null).
- הזמנה: null. לא אומת.
- נגישות: לפי Open House: שירותי נכים, Changing Places, כסא גלגלים להשאלה, מעקות משני צדי המדרגות, ישיבה, אזור שקט. מעליות לקומה 1 ו-3. Open House אינו המפעיל, ולכן הפרטים דורשים בדיקה בדף המפעיל.
- recheck_before_visit: שעות, חריגי חג, סגירות גלריות, תערוכות ומחירים. בדוק בדף https://www.londonmuseum.org.uk/docklands
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.londonmuseum.org.uk/collections/london-stories/west-india-docks/ . סעיף "Number One Warehouse" ובתחתית הדף. תומך בכתובת, בשעות ובסגירה ב-24–26 בדצמבר.   - https://www.londonmuseum.org.uk/docklands/free-galleries/warehouse-of-the-world/ . סעיף "Visiting the gallery". תומך ב-10:00–17:00, בסגירת הגלריות ב-16:40 ובהמלצת 15 דקות.   - https://programme.openhouse.org.uk/listings/1148 . סעיפים Getting there ו-Access. תומך בתחבורה ובנגישות. האירוע היה ב-12–20.9.26, וזה אינו משליך על היום.
- פערים: אין lat/lon. אין כניסה מאומתת. אין מחיר כניסה או תערוכות. borough לא אומת. לא נפתחו הדפים cwg.com, UCL, no-1-warehouse, sailortown ו-london-sugar-slavery.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0048 | מצפה גריניץ' המלכותי והמרידיאן (Royal Observatory Greenwich)
- שם בעברית ובאנגלית: מצפה גריניץ' המלכותי והמרידיאן (Royal Observatory Greenwich)
- **נקודת מבנה (חדש, נבדק מחדש):** lat=51.477738, lon=-0.001188, datum=WGS84, point_type=complex; מקור: Historic England 1002036 (פתוח בפועל), NGR TQ3890577314, כתובת Royal Observatory, Blackheath Avenue, SE10 8XJ; נקודת נכס רשום, לא כניסה; שיטה: המרה דטרמיניסטית EPSG:27700→4326; דיוק ±2 מ' מוצהר (ללא OSTN15) ולכן מסומן כמקורב; לא כניסה. מקור נפתח: כן. [https://historicengland.org.uk/listing/the-list/list-entry/1002036](https://historicengland.org.uk/listing/the-list/list-entry/1002036)
- נקודת כניסה: lat=null, lon=null; לא אומתה, אין מקור נקודתי.
- זהות/סיווג: Royal Observatory Greenwich, אתר של Royal Museums Greenwich (RMG). התאמה למתחם הנפרד או המשותף לא נבדקה במקור רשמי (null).
- שמות חלופיים: null
- אזור: גריניץ' (Greenwich), לונדון. ה-borough לא אומת (null).
- כתובת: null
- אתר רשמי: https://www.rmg.co.uk/royal-observatory
- lat (בדוח המקור): null
- lon (בדוח המקור): null
- point_type (בדוח המקור): null. כניסת הקהל לא אומתה.
- דיוק/מגבלה (בדוח המקור): null
- מקור נקודתי (בדוח המקור): null
- מצב ביקור: **חסום / סגור זמנית.** המצפה סגור זמנית לשיפוץ (דף המפעיל, 2026-12-24). מועד פתיחה מחדש: null.
- שעות: null. האתר סגור.
- חריגים: null - price_GBP: אין כניסה לאתר הסגור. דף המפעיל מציג חלופות ב-National Maritime Museum: ZWO Astronomy Photographer of the Year, מבוגר £12, ילד £6, סטודנט £9. הניסיון עם פלנטריום: מבוגר £18, ילד £16. ניסיון בלבד: £8. אלה מחירי תערוכה והופעות במוזיאון הימי, לא של המצפה.
- מחיר: אין כניסה לאתר הסגור. דף המפעיל מציג חלופות ב-National Maritime Museum: ZWO Astronomy Photographer of the Year, מבוגר £12, ילד £6, סטודנט £9. הניסיון עם פלנטריום: מבוגר £18, ילד £16. ניסיון בלבד: £8. אלה מחירי תערוכה והופעות במוזיאון הימי, לא של המצפה.
- הזמנה: null
- נגישות: null
- recheck_before_visit: מועד פתיחה מחדש, שעות ומחיר. בדוק בדף https://www.rmg.co.uk/royal-observatory
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.rmg.co.uk/royal-observatory . ראש הדף. מוכיח שהמצפה סגור זמנית לשיפוץ ושיש חלופות ב-NMM.
- פערים: אין סיבה לסימון מדויק של קו המרידיאן. לא נפתחו הדפים של Wikimedia, Historic England 1002036, ו-RMG attractions. לא נבדקו ויקיפדיה או מקור מפה.
- סטטוס בדוח המקור: blocked
- **דוח המשך 0048 (נשמר):** סגור לכל האתר מ-2.11.2026 (פרויקט First Light), אומת בפועל בעמוד הסגירות של RMG (https://www.rmg.co.uk/royal-observatory/plan-your-visit/closures, נפתח). חצר המרידיאן מתוכננת לקיץ 2027 (תכנון, לא מועד מאושר; אין לצפות זמינות). שאר האתר ללא מועד רשמי. סגירה זמנית אינה כשל זהות. כניסת קהל: null. שעות פארק גריניץ' ממקור משני בלבד.
- **proposed_status: supported**
- reason: זהות, כתובת סטטוטורית ונקודת מבנה נתמכות ברשומת Historic England שנפתחה בפועל; חסרים רק כניסה ופרטי תפעול (ראו פערים). הסטטוס שונה מ-blocked בדוח המקור. הסגירה הזמנית היא חסם תפעולי ולא כשל זהות.
- נפתח בבדיקה זו: כן — https://historicengland.org.uk/listing/the-list/list-entry/1002036

## PLACE-0049 | המוזיאון הימי הלאומי (National Maritime Museum)
- שם בעברית ובאנגלית: המוזיאון הימי הלאומי (National Maritime Museum)
- זהות/סיווג: National Maritime Museum, אתר של RMG. הוא אתר נפרד מ-Queen's House לפי דפי המפעיל. בכל אחד מהם מופיעה דלפק כניסה משלו.
- שמות חלופיים: NMM
- אזור: גריניץ', לונדון. ה-borough לא אומת (null).
- כתובת: null. הכתובת לא הופיעה בדף שנפתח.
- אתר רשמי: https://www.rmg.co.uk/national-maritime-museum
- lat: null
- lon: null
- point_type: null. כניסת קהל לא מאומתת.
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור בדרך כלל. מציג "Free entry", אך סגור היום.
- שעות: כל יום 10:00–17:00.
- חריגים: סגור ב-24, 25 ו-26 בדצמבר. לכן סגור היום, 2026-12-24. גלריות עשויות להיסגר לאירועים או לשימור, לפי הדף. - price_GBP: כניסה חופשית, ללא הזמנה. תערוכת ZWO Astronomy Photographer of the Year: מבוגר £12, ילד £6, סטודנט £9, חברים בחינם. ניסיון + פלנטריום: £18 מבוגר / £16 ילד. ניסיון בלבד: £8.
- מחיר: כניסה חופשית, ללא הזמנה. תערוכת ZWO Astronomy Photographer of the Year: מבוגר £12, ילד £6, סטודנט £9, חברים בחינם. ניסיון + פלנטריום: £18 מבוגר / £16 ילד. ניסיון בלבד: £8.
- הזמנה: לא נדרשת הזמנה לכניסה הכללית. לתערוכות ולפלנטריום יש כרטיסים (פרטי ההזמנה המדויקים: null).
- נגישות: הדף מפנה ל-enquiries@rmg.co.uk ולדלפק הכניסה. פרטי נגישות ספציפיים: null.
- recheck_before_visit: שעות, סגירות גלריות ומחירי תערוכה. בדוק בדף https://www.rmg.co.uk/national-maritime-museum
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.rmg.co.uk/national-maritime-museum . סעיפים Tickets and Opening ו-Gallery closures. תומך בשעות, בסגירה ב-24–26 בדצמבר, בכניסה חופשית, במחירי התערוכה ובתחנות.
- פערים: אין כתובת, lat/lon או כניסה מאומתת. לא נפתחו דפי Historic England, מסמך התכנון, ודפי attractions.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0051 | בית המלכה בגריניץ' (Queen's House)
- שם בעברית ובאנגלית: בית המלכה בגריניץ' (Queen's House)
- זהות/סיווג: Queen's House, אתר של RMG. אתר נפרד מ-NMM לפי דפי המפעיל (דלפק כניסה נפרד).
- שמות חלופיים: null
- אזור: גריניץ', לונדון. ה-borough לא אומת (null).
- כתובת: null
- אתר רשמי: https://www.rmg.co.uk/queens-house
- lat: null
- lon: null
- point_type: null
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור בדרך כלל, אך סגור היום.
- שעות: כל יום 10:00–17:00.
- חריגים: סגור ב-24, 25 ו-26 בדצמבר. לכן סגור היום, 2026-12-24. חלקים מהבית עשויים להיסגר לאירועים פרטיים או לשימור, ויש רשימת סגירות באתר. נקודת אי-ודאות: הדף מציג את Santa's Grotto עד 24 בדצמבר 2026, בניגוד לסגירת האתר ב-24 בדצמבר. הסתירה לא נפתרה. - price_GBP: כניסה חופשית. הדף מציין שיש צורך בכרטיס כדי לבקר (ההבדל בין "ללא הזמנה" לכרטיס חינם לא הובהר). Santa's Grotto: £30 מבוגר/ילד, £27 early bird.
- מחיר: כניסה חופשית. הדף מציין שיש צורך בכרטיס כדי לבקר (ההבדל בין "ללא הזמנה" לכרטיס חינם לא הובהר). Santa's Grotto: £30 מבוגר/ילד, £27 early bird.
- הזמנה: הדף אומר ש"you must have a ticket to visit", ללא פרטים נוספים (null). האם מדובר בכרטיס חינם מראש לא ברור, וזוהי סתירה לא פתורה.
- נגישות: מפנה לדלפק הכניסה ולמידע נגישות באתר. פרטים: null.
- recheck_before_visit: שעות, כרטיסים וסגירות. בדוק בדף https://www.rmg.co.uk/queens-house
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.rmg.co.uk/queens-house . סעיפים Tickets and Opening ו-House closures. תומך בשעות, בסגירה ב-24–26 בדצמבר, בכניסה חופשית ובדרישת כרטיס.
- פערים: אין כתובת, lat/lon או כניסה מאומתת. לא נפתחו דפי Historic England 1000096 ו-1211481, Art Fund, Tulip Stairs ו-Armada Portrait.
- סטטוס בדוח המקור: partial
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## PLACE-0050 | הגנים הבוטניים המלכותיים בקיו (Royal Botanic Gardens, Kew)
- שם בעברית ובאנגלית: הגנים הבוטניים המלכותיים בקיו (Royal Botanic Gardens, Kew)
- זהות/סיווג: Royal Botanic Gardens, Kew (Kew Gardens). אתר אחות: Wakehurst (Sussex), אתר נפרד.
- שמות חלופיים: Kew Gardens
- אזור: Kew, Richmond, London TW9 3AE. ה-borough לא אומת (null).
- כתובת: Kew, Richmond, London, TW9 3AE. זו כתובת האתר הכללית. כתובת שער ספציפי לא אומתה.
- אתר רשמי: https://www.kew.org/kew-gardens/visit-kew-gardens
- lat: null
- lon: null
- point_type: null. לגנים יש ארבעה שערים לפי דף המפעיל, אך שערי הכניסה לא פורטו ולא נמצאו קואורדינטות.
- דיוק/מגבלה: null
- מקור נקודתי: null
- מצב ביקור: פתוח לציבור.
- שעות: הדף מציג שעות של "היום" (2026-12-24): 10:00–15:15, כניסה אחרונה 14:30. שעות לפי ימים: null. לפי הדף: "Daily, 10am to 3.15pm (last entry 2.30pm)".
- חריגים: לא אומתו שעות לחגים (ב-25 בדצמבר וכו'). Kew מפרסם סגירות מתוכננות ו-visitor notices. בית Temperate House עשוי להיסגר לתחזוקה או בטיחות. - price_GBP: null. הדפים שנפתחו לא הציגו מחיר כניסה.
- מחיר: null. הדפים שנפתחו לא הציגו מחיר כניסה.
- הזמנה: null
- נגישות: Temperate House: השער הקרוב ביותר הוא Lion Gate. לגישה ללא מדרגות יש לעקוב אחר השילוט לצד המערבי של הבניין. מידע נגישות כללי: null.
- recheck_before_visit: שעות, כניסה אחרונה, סגירות מתוכננות, מחיר. בדוק בדף https://www.kew.org/kew-gardens/visit-kew-gardens
- checked_at: 2026-12-24
- sources (כפי שדווחו; לא נפתחו אצלי אלא אם צוין): - https://www.kew.org/kew-gardens/visit-kew-gardens . סעיפים Opening times ו-Directions. תומך בשעות, בארבעת השערים ובכתובת.   - https://www.kew.org/kew-gardens/whats-in-the-gardens/temperate-house . סעיפים Nearest entrance ו-Opening times. תומך ב-Lion Gate ובגישה ללא מדרגות.
- פערים: אין lat/lon, מחיר, שערים לפי כתובת, שעות לפי ימים וחריגי חג. לא נפתחו UNESCO, Historic England 1262670, ושאר דפי ה-Kew.
- סטטוס בדוח המקור: partial ## סיכום - נבדקו חלקית (partial): PLACE-0047, PLACE-0049, PLACE-0051, PLACE-0050. - חסום (blocked): PLACE-0048. המצפה סגור זמנית לשיפוץ. - חסר בכל חמשת המזהים: lat/lon מאומתים, point_type, כניסת קהל מאומתת ו-borough. - סתירה לא פתורה: PLACE-0051, בין "Free entry" לבין "you must have a ticket", ובין Santa's Grotto עד 24 בדצמבר לסגירת האתר באותו יום. - הערה על מזהים: PLACE-0050 מופיע אחרי PLACE-0051 בקלט. לא שיניתי מזהים.
- **proposed_status: partial**
- reason: כפי שנקבע בדוח המקור (לא אומת מחדש אצלי); ראו שדה פערים.
- נפתח בבדיקה זו: לא

## טבלת סיכום

| מזהה | שם | lat | lon | סטטוס |
|---|---|---|---|---|
| PLACE-0001 | Tower of London | 51.508278 | -0.076516 | supported |
| PLACE-0002 | St Paul's Cathedral | 51.513771 | -0.098523 | supported |
| PLACE-0003 | Bank of England Museum | 51.514239 | -0.088588 | supported |
| PLACE-0004 | Royal Courts of Justice | 51.514157 | -0.113482 | partial |
| PLACE-0005 | Guildhall | 51.515852 | -0.092052 | partial |
| PLACE-0006 | London's Roman Amphitheatre | 51.5155115 | -0.0914071 | partial |
| PLACE-0007 | London Museum | 51.5186844 | -0.1032715 | partial |
| PLACE-0008 | London Mithraeum | 51.5123791 | -0.0906755 | supported |
| PLACE-0009 | Millennium Bridge | 51.5098883 | -0.0985076 | partial |
| PLACE-0010 | Shakespeare's Globe | 51.5081214 | -0.0971864 | partial |
| PLACE-0011 | ארמון ווסטמינסטר – הביג בן והפרלמנט | null | null | partial |
| PLACE-0012 | מנזר ווסטמינסטר | null | null | partial |
| PLACE-0013 | חדרי המלחמה של צ'רצ'יל | null | null | partial |
| PLACE-0014 | הגלריה הלאומית לפורטרטים | null | null | partial |
| PLACE-0015 | הגלריה הלאומית | null | null | partial |
| PLACE-0016 | The Courtauld Gallery | null | null | partial |
| PLACE-0017 | Somerset House | null | null | partial |
| PLACE-0018 | Buckingham Palace | null | null | partial |
| PLACE-0019 | Royal Institution | null | null | partial |
| PLACE-0020 | Faraday Museum | null | null | partial |
| PLACE-0021 | British Museum | 51.519413 | -0.126957 | partial |
| PLACE-0022 | Sir John Soane's Museum | null | null | partial |
| PLACE-0023 | British Library | 51.530032 | -0.127719 | supported |
| PLACE-0024 | Petrie Museum | null | null | partial |
| PLACE-0025 | Wellcome Collection | null | null | partial |
| PLACE-0026 | St Bride Foundation | null | null | partial |
| PLACE-0028 | Jewish Museum London | null | null | partial |
| PLACE-0029 | V&A | null | null | partial |
| PLACE-0030 | Science Museum | null | null | partial |
| PLACE-0031 | Natural History Museum | null | null | partial |
| PLACE-0032 | Royal Geographical Society | null | null | partial |
| PLACE-0033 | Royal Albert Hall | 51.501032 | -0.177434 | supported |
| PLACE-0034 | Design Museum | null | null | partial |
| PLACE-0035 | Kensington Palace | null | null | partial |
| PLACE-0036 | Leighton House | null | null | partial |
| PLACE-0037 | Tate Modern | null | null | partial |
| PLACE-0038 | BFI Southbank | null | null | partial |
| PLACE-0039 | Garden Museum | null | null | partial |
| PLACE-0040 | Lambeth Palace | null | null | partial |
| PLACE-0052 | Lambeth Palace Library | null | null | partial |
| PLACE-0041 | Imperial War Museum | null | null | partial |
| PLACE-0042 | Freud Museum London | null | null | partial |
| PLACE-0043 | Kenwood House | null | null | partial |
| PLACE-0044 | Highgate Cemetery | null | null | partial |
| PLACE-0045 | William Morris Gallery | null | null | partial |
| PLACE-0046 | Chiswick House | null | null | partial |
| PLACE-0047 | מוזיאון הרציפים של לונדון (Museum of London Docklands) | null | null | partial |
| PLACE-0048 | מצפה גריניץ' המלכותי והמרידיאן (Royal Observatory Greenwich) | 51.477738 | -0.001188 | supported |
| PLACE-0049 | המוזיאון הימי הלאומי (National Maritime Museum) | null | null | partial |
| PLACE-0051 | בית המלכה בגריניץ' (Queen's House) | null | null | partial |
| PLACE-0050 | הגנים הבוטניים המלכותיים בקיו (Royal Botanic Gardens, Kew) | null | null | partial |

### ספירה לפי סטטוס
- partial: 44
- supported: 7
- סה"כ: 51

## פערי מיקום ומקורות
- אין נקודת מבנה WGS84 ל-37 מזהים: PLACE-0011, PLACE-0012, PLACE-0013, PLACE-0014, PLACE-0015, PLACE-0016, PLACE-0017, PLACE-0018, PLACE-0019, PLACE-0020, PLACE-0022, PLACE-0024, PLACE-0025, PLACE-0026, PLACE-0028, PLACE-0029, PLACE-0030, PLACE-0031, PLACE-0032, PLACE-0034, PLACE-0035, PLACE-0036, PLACE-0037, PLACE-0038, PLACE-0039, PLACE-0040, PLACE-0052, PLACE-0041, PLACE-0042, PLACE-0043, PLACE-0044, PLACE-0045, PLACE-0046, PLACE-0047, PLACE-0049, PLACE-0051, PLACE-0050.
- אין נקודת כניסה מאומתת באף מזהה (כולם null).
- נקודות 0006–0010 (OSM/Nominatim, מרכז פוליגון, ±10–30 מ') ו-0021 (כותרת "Getting here" באתר המוזיאון) אינן ממקור רשמי מדויק ונשארות partial אלא אם יוחלפו ב-NGR של Historic England/OS.
- דוח 01 ציין שלא נפתח מקור מפה חי; כל המקורות מהדוחות (פרט לארבעת העמודים שלעיל) לא נפתחו אצלי.
- 0005: שני NGR באותה רשומה (TQ 32485 81384 מול TQ3249081386) — פער כ-5 מ'.

## סתירות
- PLACE-0001: סתירה לא מוכרעת בשעות:** בלוק התאריכים בעמוד שעות הפתיחה מציג סגירה 16:30 וכניסה אחרונה 15:30, ואילו פסקת "Quieter times" באותו עמוד מציגה כניסה אחרונה 16:30 וסגירה 17:30. לא ניתן לקבוע מהמקור מהי השעה הנכונה; יש לאמת לפני ביקור.
- PLACE-0001: סתירה לא מוכרעת במחיר:** תיאור הדף בעמוד הכרטיסים כולל "Adult price from £37.00" בעוד הטבלה באותו עמוד מציגה £38.00.
- PLACE-0001: סתירה בהמלצת משך ביקור:** שעתיים מול שלוש שעות באותו עמוד מפעיל.
- PLACE-0003: סתירה בין שני עמודי מפעיל על מועדי סגירה:** עמוד המוזיאון (עודכן 8 בדצמבר 2026) מפרסם סגירה 21.12.2026–15.1.2027; עמוד "Plan your visit" (עודכן 21 בספטמבר 2026) מפרסם "all day Friday 2 October, from 3pm Friday 27 November". שני העמודים רשמיים של אותו מפעיל ואינם מתיישבים. **לא הוכרע ביניהם**; העמוד  […קוצר; המלא בדוח המקור]
- PLACE-0004: סתירה לא מוכרעת בשעות:** עמוד HMCTS המרכזי מפרסם "Court open Monday to Friday 9:00am to 4:00pm"; עלון הנגישות הרשמי של HMCTS (מאי 2026) מפרסם "9:00 – 16:30, Monday to Friday". פער של חצי שעה בין שני מסמכים רשמיים של אותו גוף. לא הוכרע.
- PLACE-0005: סתירה לא מוכרעת בשעות הפתיחה של הגלריה.** ארבעה נוסחים רשמיים של City of London: (1) "regular opening hours (10am-5pm)" בעמוד הביקור; (2) "Monday to Sunday, 10am to 5pm (last admission 4.45pm)" בהודעה אחת; (3) "Monday to Sunday, 10:30am to 4:30pm" בהודעות אחרות; (4) "Monday - Saturday, 10am - 5pm; S […קוצר; המלא בדוח המקור]
- PLACE-0006: (1) סתירה לגבי שעת הכניסה האחרונה: 16:30 ("last admission, 4.30pm", הודעת עיתונות רשמית מ-2026-01-05) מול 16:45 ("Last entry 4:45pm", עמוד ההכוונה העירוני onecitylondon, עדכון 2023). לא הכרעתי. (2) קואורדינטת כניסה מדויקת לאמפיתיאטרון/גלריה לא אומתה — הקואורדינטה היא מרכז מבנה. (3) אישור ימי הפתיחה  […קוצר; המלא בדוח המקור]
- PLACE-0007: (1) סתירה/פער במיקום: מקור מפה חלופי (אינדקס מקומות מקומי, לא מפה שנפתחה) מצביע על 51.5187514 / -0.1042488 — כ-70 מ' מערבית לרשומת OSM. לא הכרעתי; יש לאמת כניסה מול מפה סופית. (2) פער מיקוד: OSM מחזיר EC1A 9LH, האתר הרשמי מפרט EC1A 9AG. המקור הרשמי עדיף, אך הפער לא מיושב. (3) הרשומה ב-OSM מתויגת lan […קוצר; המלא בדוח המקור]
- PLACE-0016: קואורדינטות; borough; מקור מפה; זמן ביקור; סעיף הנגישות; Historic England 1237041 לא נפתח; עמודי collection, explore-impressionism ו-virtual-tours לא נפתחו. סתירה פוטנציאלית: שתי שורות מחיר Adult (19+) שונות.
- PLACE-0042: קואורדינטות כניסה; borough; aliases; כניסה אחרונה; סתירת תערוכה

## חסמים תפעוליים (נפרד מזהות)
- 0003: סגור 21.12.2026–15.1.2027 לפי עמוד המוזיאון (דוח 01); סתירה מול עמוד "Plan your visit".
- 0001: סגור 24–26.12.2026 (דוח 01).
- 0048: סגור זמנית לכל האתר מ-2.11.2026 (אומת בפועל); חצר מרידיאן בתכנון לקיץ 2027 בלבד.
- 0002: שעות חריגות ב-24.12.2026; מחירים עולים ב-4.1.2027.
- 0006/0005: סגור 24–26.12.2026 ו-1.1.2027 (דוח 02).
- שאר החסמים והחריגים בשדה exceptions/access_status של כל רשומה. אין להסיק זמינות עתידית.

## מזהים שלא נבדקו מחדש
כל 51 המזהים נקראו מהחבילה, אך אומתו מחדש מול מקור פתוח רק 0023, 0033, 0048. השאר (unchecked ברמת אימות עצמאי): PLACE-0001, PLACE-0002, PLACE-0003, PLACE-0004, PLACE-0005, PLACE-0006, PLACE-0007, PLACE-0008, PLACE-0009, PLACE-0010, PLACE-0011, PLACE-0012, PLACE-0013, PLACE-0014, PLACE-0015, PLACE-0016, PLACE-0017, PLACE-0018, PLACE-0019, PLACE-0020, PLACE-0021, PLACE-0022, PLACE-0024, PLACE-0025, PLACE-0026, PLACE-0028, PLACE-0029, PLACE-0030, PLACE-0031, PLACE-0032, PLACE-0034, PLACE-0035, PLACE-0036, PLACE-0037, PLACE-0038, PLACE-0039, PLACE-0040, PLACE-0052, PLACE-0041, PLACE-0042, PLACE-0043, PLACE-0044, PLACE-0045, PLACE-0046, PLACE-0047, PLACE-0049, PLACE-0051, PLACE-0050.

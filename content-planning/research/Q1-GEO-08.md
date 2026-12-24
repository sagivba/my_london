---
draft: true
content_status: unverified
---

> דוח ראיות זמני לקראת בקרת Q1; לא אישור Q1, לא מיועד לפרסום. סטטוסים וקואורדינטות בדוח אינם מחליפים בקרת עורך.

# Q1-GEO-08 | צפון ומערב לונדון

תאריך גישה לכל המקורות: 2026-12-24. כלי המרה: pyproj (EPSG:27700 → EPSG:4326), טרנספורמציה דטרמיניסטית; הדיוק המשוער הוא כמה מטרים (ייתכן שאין רשת OSTN15, ולכן ייתכן Helmert בדיוק של כ-5 מ'). נבדק מול ערך Historic England עבור Highgate (51.567772, -0.148621) והתאים.
לא נפתחו בפועל: OpenStreetMap/Nominatim (נחסם), ו-OS. לא נעשה שימוש ב-OSM כראיה בשום מזהה.

## PLACE-0042 | Freud Museum London
- שם רשמי: Freud Museum London. סוג: בית-מוזיאון (בית מגורים לשעבר). אזור: Hampstead, Camden.
- כתובת מאומתת: 20 Maresfield Gardens, Hampstead, London NW3 5SX.
- מקור כתובת: https://www.freud.org.uk/visit/ (נפתח, 2026-12-24). קטע: "20 Maresfield Gardens, Hampstead, London NW3 5SX"; "Entry to the Museum is from the back of the house, and the entrance will be clearly sign posted."
- נפתחו גם: /about-us/the-house/ (מאשר "20 Maresfield Gardens"), ודף ה-couch (אותה כתובת).
- Historic England: List entry 1113113 "20, MARESFIELD GARDENS" (נפתח; התוכן שנמשך כלל רק שם וכתובת, ללא NGR).
- lat/lon: null. datum: null. point_type: null. NGR: null. שיטת המרה: אין. דיוק: אין.
- כניסה: null (כניסה אחורית, ללא מדידה).
- proposed_status: **partial**. זהות וכתובת מאומתות, וקיימת רשומת HE תואמת. לא התקבלה נקודה. חסר: NGR/קואורדינטות של המבנה, ונקודת הכניסה האחורית.

## PLACE-0043 | Kenwood House
- שם רשמי: Kenwood (English Heritage); Kenwood House (Iveagh Bequest). סוג: בית היסטורי, Grade I. אזור: Hampstead Heath, Camden.
- כתובת מאומתת: Hampstead Lane, Hampstead, Greater London, NW3 7JR.
- מקור כתובת: https://www.english-heritage.org.uk/visit/places/kenwood/ (תוצאת חיפוש, תוכן ישיר). קטע: "Address Hampstead Lane, Hampstead, Greater London, NW3 7JR".
- נקודת מבנה: Historic England list entry 1379242, https://historicengland.org.uk/listing/the-list/list-entry/1379242 (תוצאת חיפוש; הדף לא נפתח במלואו). NGR: TQ 27085 87418 (E 527085, N 187418).
- המרה (pyproj): lat 51.571317, lon -0.167654. datum: WGS84 (מ-OSGB36/EPSG:27700). point_type: building (נקודת מבנה). דיוק: כמה מטרים.
- נקודה נוספת, לא כניסה: EH SatNav 51.570146, -0.16658 (https://www.english-heritage.org.uk/visit/places/kenwood/plan-your-visit/directions/; נפתח). זו נקודת נגישות לרכב ולא בהכרח כניסת הבית; הפער כ-130 מ'.
- כניסה: null.
- proposed_status: **supported** (זהות, כתובת ונקודת מבנה). חסר: כניסת קהל לבית.

## PLACE-0044 | Highgate Cemetery
- שם רשמי: Highgate Cemetery. סוג: בית קברות (Grade I, Register of Parks and Gardens). אזור: Highgate, Camden.
- כתובת מאומתת: Highgate Cemetery, Swain's Lane, London N6 6PJ.
- מקור כתובת: https://highgatecemetery.org/visit (תוצאת חיפוש). קטע: "Our address is Highgate Cemetery, Swain's Lane, London N6 6PJ." וכן "Your admission ticket gives you entry to both sides."
- Historic England list entry 1000810, https://historicengland.org.uk/listing/the-list/list-entry/1000810 . NGR: TQ 28414 87057 ו-TQ 28704 86796 (שתי נקודות במתחם).
- המרה (pyproj): 51.567772, -0.148621 (הנקודה הראשונה, תואמת לערך lat/lon שמופיע במאגר IEJP) ו-51.565361, -0.144534 (השנייה). datum: WGS84. point_type: מתחם (site/complex), שתי נקודות ייצוג. דיוק: כמה מטרים בהמרה; הנקודות אינן שערים.
- מקור משני: parksandgardens.org, 51.5669271, -0.1470709 (OSGB). לא נעשה בו שימוש כנקודה מאומתת.
- what3words (window.pouch.career): לא אומת.
- כניסה: null. השער המערבי והכניסה המזרחית לא נמדדו ולא אומתו; לא נקבעה ביניהם הבחנה בכתובת.
- proposed_status: **partial**. זהות, כתובת ומתחם מאומתים. חסרות נקודות שני השערים.

## PLACE-0045 | William Morris Gallery
- שם רשמי: William Morris Gallery. סוג: מוזיאון בבניין Water House (Grade II*). אזור: Walthamstow, Waltham Forest.
- כתובת מאומתת: Lloyd Park, Forest Road, Walthamstow, London E17 4PP.
- מקור כתובת: https://www.walthamforest.gov.uk/libraries-arts-parks-and-leisure/arts-and-culture/william-morris-gallery (תוצאת חיפוש). קטע: "Lloyd Park, Forest Road, Walthamstow, London E17 4PP". אושר גם ב-wmgallery.org.uk/visit.
- נקודת מבנה: Historic England list entry 1065620 "The Water House, Lloyd Park (William Morris Gallery)", https://historicengland.org.uk/listing/the-list/list-entry/1065620 (תוצאת חיפוש). NGR: TQ 37229 89902 (E 537229, N 189902).
- המרה (pyproj): lat 51.591263, lon -0.020405. datum: WGS84. point_type: building. דיוק: כמה מטרים.
- הערה: כתובת הפארק זהה לכתובת הגלריה; הנקודה היא של מבנה Water House ולא מרכז הפארק.
- כניסה: null.
- proposed_status: **supported** (נקודת מבנה). חסר: כניסת קהל.

## PLACE-0046 | Chiswick House
- שם רשמי: Chiswick House (Chiswick House and Gardens). סוג: וילה פלדיאנית, Grade I. אזור: Chiswick, Hounslow.
- כתובת: Burlington Lane, W4 (HE statutory address "CHISWICK HOUSE, BURLINGTON LANE W4"); מיקוד W4 2RP מופיע בתוצאת HE 1079611 עבור Conservatory באותו אתר. מיקוד SatNav W4 2QN לא אומת.
- מקור: https://historicengland.org.uk/listing/the-list/list-entry/1079607 (נפתח, 2026-12-24). קטע: "NGR TQ 21008 77524"; "Lord Burlington's Palladian Villa".
- NGR: TQ 21008 77524 (E 521008, N 177524).
- המרה (pyproj): lat 51.483733, lon -0.258692. datum: WGS84. point_type: building. דיוק: כמה מטרים.
- דף chiswickhouseandgardens.org.uk (מקור ההתחלה) לא נפתח.
- כניסה: null.
- proposed_status: **supported** (נקודת מבנה). חסרים: כניסה ואימות W4 2QN.

## PLACE-0028 | Jewish Museum London
- שם רשמי: Jewish Museum London; החלל הזמני: Two Rooms by Jewish Museum London. סוג: מוזיאון בחלל ביניים. אזור: Finchley Road, Camden (Hampstead/West Hampstead).
- מצב מעבר: המוזיאון עזב את האתר הקודם בקמדן ב-2023 (מקור התחלה על סגירה לא נפתח). אין להשתמש בנקודת האתר הקודם. היעד הנוכחי: קומה עליונה של JW3.
- כתובת מאומתת: Top floor of JW3, 341-351 Finchley Road, London NW3 6ET.
- מקור: https://jewishmuseum.org.uk/about-us/where-to-find-us/ (תוצאת חיפוש) וכן https://jewishmuseum.org.uk/contact-us/ . קטע: "Top Floor of JW3, 341-351 Finchley Road, NW3 6ET". דף הבית https://jewishmuseum.org.uk נפתח ומאשר "Two Rooms ... located at JW3". אושר גם ב-jw3.org.uk.
- Two Rooms נפתח לציבור לפי The List ב-13 בדצמבר 2026 (תקופת תערוכה עד 16 במאי 2027); זה לא נבדק במקור ראשוני.
- מקורות Museums Association לא נפתחו.
- lat/lon: null. NGR: null. לא נמצאה ישות מבנה מאומתת של JW3.
- כניסה: null (הכניסה היא כניסת JW3; לא אומתה).
- proposed_status: **partial**. זהות וכתובת הנוכחית מאומתות. חסרה נקודת מבנה JW3.

## סיכום
- supported: 3 (PLACE-0043, PLACE-0045, PLACE-0046). partial: 3 (PLACE-0042, PLACE-0044, PLACE-0028). blocked: 0. unchecked: 0.
- כניסות חסרות: כל 6 (0042 אחורית, 0043, 0044 שני שערים, 0045, 0046, 0028 JW3).

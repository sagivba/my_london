---
draft: true
content_status: unverified
---

> דוח ראיות זמני לקראת בקרת Q1; לא אישור Q1, לא מיועד לפרסום. סטטוסים וקואורדינטות בדוח אינם מחליפים בקרת עורך.

# Q1-GEO-04 | בדיקה משלימה: סאות׳ קנזינגטון א׳

תאריך גישה: 2026-12-24. בדיקה משלימה לדוח Perplexity; אין כאן אישור Q1 פורמלי. נפתחו בפועל ארבעת אתרי המפעילים, דפי ההגעה הנוספים של V&A, Science Museum ו-NHM, ושלוש רשומות Historic England. ההמרה הדטרמיניסטית בוצעה באמצעות GDAL 3.10.3, `gdaltransform -s_srs EPSG:27700 -t_srs EPSG:4326`, מ-OSGB36/British National Grid ל-WGS84. הערכים מעוגלים לשש ספרות אחרי הנקודה לצורך אחידות; דיוק התמרת הדאטום לא אומת בנפרד, והמיקום הוא נקודת ייחוס של נכס רשום, לא קואורדינטה מדודה של דלת. לא נפתחו OSM way/API או what3words; לא הוסקו מהם נקודות כניסה.

## PLACE-0029 | Victoria and Albert Museum (V&A)
- שם רשמי: V&A South Kensington (Victoria and Albert Museum). סוג: מוזיאון. אזור: South Kensington.
- כתובת: Cromwell Road, London SW7 2RL. נפתחה [כתובת המפעיל](https://www.vam.ac.uk/south-kensington), סעיף V&A South Kensington; הכתובת תואמת לקלט.
- מקור נקודתי: [Historic England 1190187](https://historicengland.org.uk/listing/the-list/list-entry/1190187), סעיף Location: NGR TQ 26985 79096, כתובת סטטוטורית Cromwell Road SW7.
- NGR: TQ2698579096; Easting 526985, Northing 179096; latitude: 51.496552; longitude: -0.172095; datum: WGS84; point_type: נקודת מבנה/נכס רשום, לא כניסה; המרה כמפורט במבוא. מזהה NHLE 1190187; דיוק מדידה של הנקודה לא צוין.
- כניסה: [דף הביקור הרשמי](https://www.vam.ac.uk/south-kensington/visit), סעיף Cloakrooms, מאשר כניסות Cromwell Road ו-Exhibition Road. קואורדינטות כניסה: null.
- proposed_status: supported. זהות וכתובת, וכן NGR של המוזיאון, נתמכים בדפים שנפתחו. נקודת Wikidata הקודמת לא אומתה; הנקודה החדשה היא נקודת רשומה ולא טענה לגבי מרכז גאומטרי.

## PLACE-0030 | Science Museum
- שם רשמי: Science Museum. סוג: מוזיאון. אזור: South Kensington.
- כתובת: Exhibition Road, South Kensington, London SW7 2DD. [דף ההגעה הרשמי](https://www.sciencemuseum.org.uk/visit/getting-here) נפתח ומאשר את הכתובת; [דף הביקור](https://www.sciencemuseum.org.uk/visit), Key info, מאשר שער ראשי על Exhibition Road וכתובת what3words `reveal.slime.sugar`.
- [Mapcarta](https://mapcarta.com/39561540), Key Facts, נפתח ומציג מועמד מבוסס OSM: latitude 51.4974, longitude -0.17623, דרך OSM way 27765411 עם building=public ו-tourism=museum. [ישות OSM](https://www.openstreetmap.org/way/27765411) ו-API לא נפתחו בפועל. Mapcarta מציג London בלבד בשדה כתובת, לכן אין אימות ישיר של הישות וכתובת הרחוב ב-OSM. הנתון שונה מהדיווח הקודם; אין להסיק איזו נקודה נכונה בלי הישות.
- latitude: null; longitude: null; datum: null; point_type: null (מועמד נקודת מבנה ממופה בנפרד לעיל). NGR: null; לא בוצעה המרה. דיוק מועמד לא אומת.
- כניסה: תיאור רשמי על Exhibition Road, what3words כפי שמופיע בדף הרשמי; קישור what3words לא נפתח ולא הומר ל-WGS84. קואורדינטות: null.
- proposed_status: partial. זהות וכתובת נתמכות; המיקום הממופה חסר אימות ישיר. אין להשתמש בנקודת תחנה או במרכז מיקוד.

## PLACE-0031 | Natural History Museum
- שם רשמי: Natural History Museum, London. סוג: מוזיאון. אזור: South Kensington.
- כתובת: Cromwell Road, London SW7 5BD. [דף המפעיל](https://www.nhm.ac.uk/visit.html), Our address, נפתח ומאשר את הכתובת.
- מקור נקודתי: [Historic England 1080675](https://historicengland.org.uk/listing/the-list/list-entry/1080675), Location ו-Summary. הרשומה כוללת את המוזיאון המרכזי וכן את בית השער, השערים והגדרות; לא רק בית שער. חלק מהאגפים המודרניים מוחרגים מן הרישום. NGR TQ2668278986.
- NGR: TQ2668278986; Easting 526682, Northing 178986; latitude: 51.495631; longitude: -0.176497; datum: WGS84; point_type: נקודת רשומת נכס/מתחם היסטורי, לא דלת או מרכז מבנה שנמדד; המרה כמפורט במבוא. מזהה NHLE 1080675; דיוק מדידה לא צוין. אין להחליף את נקודת הרשומה בנקודה המעוגלת מ-WRENN.
- כניסה: [דף ההגעה הרשמי](https://www.nhm.ac.uk/visit/getting-here.html), Entrances, נפתח: כניסה מרכזית דרך East Gate בפינת Cromwell Road ו-Exhibition Road; כניסה מזרחית מ-Exhibition Road; כניסה מערבית דרך Queen's Gate. שלוש כתובות what3words מצוינות בדף, אך לא הומרו. קואורדינטות כניסה: null.
- proposed_status: supported. זהות וכתובת וכן נקודת הנכס נתמכות במקורות שנפתחו. פער: אין נקודת כניסה.

## PLACE-0032 | Royal Geographical Society
- שם רשמי: Royal Geographical Society (with IBG). סוג: אגודה מקצועית ומטה מוסדי. אזור: South Kensington.
- כתובת: 1 Kensington Gore, London SW7 2AR. [אתר האגודה](https://www.rgs.org/about-us/visit-us), Visit us, נפתח ומאשר כתובת ואת הכניסה הראשית מ-Exhibition Road.
- מקור נקודתי: [Historic England 1217774](https://historicengland.org.uk/listing/the-list/list-entry/1217774), Location ו-Details: רשומת המטה ב-1 Kensington Gore SW7 ו-NGR TQ 26759 79634.
- NGR: TQ2675979634; Easting 526759, Northing 179634; latitude: 51.501437; longitude: -0.175156; datum: WGS84; point_type: נקודת מבנה/נכס רשום, לא כניסה; המרה כמפורט במבוא. מזהה NHLE 1217774; דיוק המדידה לא צוין.
- כניסה: Exhibition Road (תיאור רשמי); קואורדינטות: null.
- proposed_status: supported. זהות, כתובת ומיקום נכס נתמכים. פער: נקודת דלת לא אומתה.

## סיכום
- supported: 3; partial: 1; blocked: 0; unchecked: 0.
- נקודות מבנה/נכס נתמכות: 3/4. כל ארבע נקודות הכניסה חסרות; תיאור רחוב קיים לכל הארבעה. אין אישור Q1 רשמי.

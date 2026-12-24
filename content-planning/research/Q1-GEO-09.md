---
draft: true
content_status: unverified
---

> דוח ראיות זמני לקראת בקרת Q1; לא אישור Q1, לא מיועד לפרסום. סטטוסים וקואורדינטות בדוח אינם מחליפים בקרת עורך.

# Q1-GEO-09 | אימות מחדש – הסיטי א׳ (לונדון)

תאריך גישה: 2026-12-24. 
**נפתחו בפועל:** HRP Visit us (Tower); Historic England 1002061, 1079157, 1079134, 1264258, 1064675; St Paul's Planning your visit; Bank of England Plan your visit. 
**לא נפתחו / נכשלו:** HRP opening-times (שגיאת טעינה, לא נדרש); St Paul's visit/opening-times; Find a Court (HMCTS); מדריך King's Bench; עמודי Guildhall/City of London; OSM/OS (לא נבדקו). 
שיטת המרה לכל המזהים: pyproj, EPSG:27700 (OSGB36/BNG) ל-EPSG:4326 (WGS84), טרנספורמציה ללא גריד OSTN15; דיוק מוצהר סביר ±2 מ' (ייתכנו סטיות של מטרים בודדים עד כ-5 מ' ללא OSTN15). התוצאות זהות לערכי הקלט עד 6 ספרות.

## PLACE-0001 | Tower of London
- שם רשמי: Tower of London; סוג: מבצר/אנדרטה מתוזמנת (Scheduled Monument), אתר מורשת עולמית; אזור: Tower Hamlets, Greater London.
- כתובת מאומתת: Tower of London, London, EC3N 4AB. מקור: https://www.hrp.org.uk/tower-of-london/visit/ (נפתח), סעיף Getting here: "Tower of London, London, EC3N 4AB".
- lat/lon: 51.508278, -0.076516; datum: WGS84; point_type: נקודת אתר/מתחם (לא כניסה); מקור: https://historicengland.org.uk/listing/the-list/list-entry/1002061 ; קוד ישות: 1002061.
- NGR: TQ 33585 80570 (E 533585, N 180570); המרה: pyproj EPSG:27700→4326, ללא OSTN15; ±2 מ'.
- כניסה: null (אין ראיה לקואורדינטת שער; העמוד מזכיר מפת כניסה/יציאה אך לא נבדקה).
- proposed_status: **supported** – זהות, כתובת ונקודת אתר אומתו; כניסה חסרה.

## PLACE-0002 | St Paul's Cathedral
- שם רשמי: Cathedral Church of St Paul; סוג: כתדרלה, בניין רשום; אזור: City of London.
- כתובת: St Paul's Cathedral, St Paul's Churchyard, London, EC4M 8AD. מקור: https://www.stpauls.co.uk/planning-your-visit (נפתח): "The address of the Cathedral is: St Paul's Cathedral, St Paul's Churchyard, London, EC4M 8AD". כתובת סטטוטורית (HE): St Paul's Churchyard EC4.
- lat/lon: 51.513771, -0.098523; WGS84; point_type: נקודת מבנה; מקור: https://historicengland.org.uk/listing/the-list/list-entry/1079157 ; קוד: 1079157.
- NGR: TQ 32042 81141 (E 532042, N 181141); המרה כנ"ל; ±2 מ'.
- כניסה: null.
- proposed_status: **supported** – עמוד opening-times לא נפתח, אך עמוד אחר מאשר את הכתובת.

## PLACE-0003 | Bank of England Museum
- שם רשמי: Bank of England (מבנה רשום; המוזיאון בתוך אותו מבנה); סוג: מוזיאון בבניין רשום; אזור: City of London.
- כתובת: Bartholomew Lane, London EC2R 8AH. מקור: https://www.bankofengland.co.uk/museum/plan-your-visit (נפתח): "Our museum entrance is on Bartholomew Lane, London EC2R 8AH. If you are facing the Bank of England's main entrance on Threadneedle Street, we are around the corner on the right." HE מפרט כתובות סטטוטוריות: Bartholomew Lane, Prince's Street, Threadneedle Street.
- lat/lon: 51.514239, -0.088588; WGS84; point_type: נקודת בניין רשום (לא כניסת מוזיאון); מקור: https://historicengland.org.uk/listing/the-list/list-entry/1079134 ; קוד: 1079134.
- NGR: TQ 32730 81211 (E 532730, N 181211); המרה כנ"ל; ±2 מ'.
- כניסה: כתובת טקסטואלית בלבד (Bartholomew Lane); קואורדינטה null.
- proposed_status: **partial** – זהות, כתובת כניסה ובניין מאומתים; קואורדינטת כניסה חסרה.

## PLACE-0004 | Royal Courts of Justice
- שם רשמי: Royal Courts of Justice: The Law Courts, Screen Walls, Gates, Railings and Lamps; סוג: בניין רשום; אזור: City of Westminster.
- כתובת: The Strand, Westminster, London, WC2A 2LL (HE, נפתח). הכתובת HMCTS ("Royal Courts Of Justice, Strand, London, WC2A 2LL") לא נפתחה בפועל.
- lat/lon: 51.514157, -0.113482; WGS84; point_type: נקודת מבנה; מקור: https://historicengland.org.uk/listing/the-list/list-entry/1264258 ; קוד: 1264258.
- NGR: TQ 31003 81157 (E 531003, N 181157); המרה כנ"ל; ±2 מ'.
- כניסה: null בקואורדינטה; "Main entrance Strand" מהמדריך לא נפתח – לא אומת מחדש.
- proposed_status: **partial** – נקודה וכתובת סטטוטורית אומתו; מקור המפעיל ומדריך הכניסה לא נפתחו.

## PLACE-0005 | Guildhall
- שם רשמי: Guildhall; סוג: בניין רשום (Guildhall Yard); אזור: City of London.
- כתובת: Guildhall, Guildhall Yard EC2 (סטטוטורית, HE, נפתח). EC2V 5AE – מקור City of London/Art Gallery לא נפתח; לא אומת מחדש.
- lat/lon: 51.515852, -0.092052; WGS84; point_type: נקודת מבנה; מקור: https://historicengland.org.uk/listing/the-list/list-entry/1064675 ; קוד: 1064675.
- NGR: TQ 32485 81384 (E 532485, N 181384) בסעיף Location; Listing NGR בטקסט: TQ3249081386 → 51.515868, -0.091979 (פער ~5 מ'). נבחר הערך בסעיף Location. המרה כנ"ל; ±2 מ' + אי-ודאות ~5 מ'.
- כניסה: null; נקודת מפגש לסיורים/גלריה לא אומתה.
- proposed_status: **partial** – נקודת מבנה מאומתת; מיקוד EC2V 5AE ללא אימות ממקור מפעיל.

## סיכום
- supported: 2 (PLACE-0001, 0002); partial: 3 (0003, 0004, 0005); blocked: 0; unchecked: 0.
- כניסות חסרות (קואורדינטה): כל 5 המזהים. PLACE-0003 – כתובת כניסה טקסטואלית קיימת (Bartholomew Lane). PLACE-0004 – כניסת Strand לא אומתה.

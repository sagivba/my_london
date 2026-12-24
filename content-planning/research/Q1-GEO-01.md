---
draft: true
content_status: unverified
---

> דוח ראיות זמני לקראת בקרת Q1; לא אישור Q1, לא מיועד לפרסום. סטטוסים וקואורדינטות בדוח אינם מחליפים בקרת עורך.

# Q1-GEO-01 — אימות זהות ומיקום: ווסטמינסטר וטרפלגר

תאריך גישה לכל המקורות: 2026-12-24.
**נפתחו בפועל:** parliament.uk (3 דפי הפתיחה), westminster-abbey.org/visit-us, iwm.org.uk (whats-here), npg.org.uk/visit, nationalgallery.org.uk/visiting/plan-your-visit. רשומות Historic England הגיעו כקטעי תוצאות חיפוש (לא נפתחו כדפים מלאים; הקטעים כוללים כותרת, מספר רשומה ו-NGR). **לא נפתח:** OpenStreetMap/Nominatim (שגיאת טעינה), ולכן לא נאסף מזהה OSM מאומת. מזהה Wikidata Q62408 / OSM relation 1567699 לארמון הופיע רק כקטע חיפוש ולא נפתח.
**שיטת המרה (כל הרשומות):** NGR (OSGB36 / EPSG:27700) ← WGS84 (EPSG:4326) בעזרת pyproj (Transformer.from_crs, דטרמיניסטי). דיוק מוערך: כמה מטרים (תלוי בשיטת ההמרה), ובנוסף דיוק הנקודה של Historic England עצמה (נקודה מייצגת של הרשומה, לא גבול).

## PLACE-0011 | Palace of Westminster
- שם רשמי: Houses of Parliament and The Palace of Westminster (Historic England, Grade I). סוג: מבנה ממשלתי/מתחם היסטורי. אזור: Westminster, City of Westminster, לונדון.
- כתובת מאומתת: Parliament Square, Westminster, London, SW1A 0AA (Historic England). כתובת הקלט (Portcullis House, Victoria Embankment, SW1A 2LW) היא משרד הכרטיסים לפי parliament.uk/visiting, כפי שנפתח ואומת (Portcullis House היא מבנה נפרד, הושלם ב-2000 לפי דף Key dates); אינה כתובת הארמון ואינה כניסת מבקרים.
- מקור כתובת: https://www.parliament.uk/visiting/ — קטע: "ticket office (Portcullis House, Victoria Embankment, London SW1A 2LW)". זהות/שם: https://www.parliament.uk/about/living-heritage/building/palace/architecture/key-dates-fire1834-to-present/ ו-.../big-ben/facts-figures/ (נפתחו; מאשרים את Elizabeth Tower/Big Ben ואת הארמון).
- lat, lon: 51.499472, -0.124692 | datum: WGS84 (מומר מ-OSGB36) | point_type: נקודת מבנה/מתחם (נקודה מייצגת של רשומת רשימה) | source: https://historicengland.org.uk/listing/the-list/list-entry/1226284 | קוד ישות: NHLE 1226284.
- NGR: TQ 30267 79504 (Easting 530267, Northing 179504); בטקסט הרשימה מופיע גם "Listing NGR TQ3026379543" (הפרש של כ-40 מ' בצפון בין השדות). נשתמש בשדה הרשמי. שיטה: pyproj; דיוק: כמה מטרים מהמרה + דיוק רשומה.
- כניסה: null (אין ראיה לכניסת מבקרים ספציפית בדפים שנפתחו).
- proposed_status: **supported** — זהות ומיקום מבנה מאומתים. פער: אין OSM שנפתח; אין כניסת מבקרים.

## PLACE-0012 | Westminster Abbey
- שם רשמי: Westminster Abbey (The Collegiate Church of St Peter) (Historic England, Grade I; חלק מאתר מורשת עולמית). סוג: כנסייה/מנזר היסטורי. אזור: Westminster, לונדון.
- כתובת מאומתת: Dean's Yard, London SW1P 3PA (westminster-abbey.org/visit-us; Historic England: 20 Dean's Yard, SW1P 3PA). החנות: Broad Sanctuary, SW1P 3JS, ביציאת המבקרים ב-West Towers — לא כניסה.
- מקור: https://www.westminster-abbey.org/visit-us — קטעים: "Entry is via the North Entrance on Parliament Square."; "Dean's Yard London SW1P 3PA".
- lat, lon: 51.499389, -0.127361 | WGS84 | point_type: נקודת מבנה | source: https://historicengland.org.uk/listing/the-list/list-entry/1291494 | קוד: NHLE 1291494.
- NGR: TQ 30082 79490 (530082, 179490); המרה pyproj; דיוק: כמה מטרים.
- כניסה: שם בלבד — North Entrance, Parliament Square (מאומת בדף הרשמי). קואורדינטות כניסה: null. כתובת רחוב לדלת: null. הדף מציין גם שיש גישה ללא מדרגות דרך North Door, Great West Door וכניסת הקלויסטר ב-Dean's Yard.
- proposed_status: **supported** — זהות ומיקום מבנה. פער: אין נקודת כניסה, אין OSM.

## PLACE-0013 | Churchill War Rooms
- שם רשמי: Churchill War Rooms (IWM). סוג: מוזיאון בתוך מבנה ממשלתי (בבסיס ה-HM Treasury / New Government Offices). אזור: Westminster, לונדון.
- כתובת מאומתת: Clive Steps, King Charles Street, London SW1A 2AQ. מקור: https://www.iwm.org.uk/visits/churchill-war-rooms/whats-here — קטע: "Clive Steps, King Charles Street, London, SW1A 2AQ"; ולמוגבלי ניידות: "front entrance via Birdcage Walk by St James's Park".
- lat, lon: 51.501781, -0.129078 | WGS84 | point_type: מבנה-משנה/מתחם מארח — נקודה של הרשומה הרשמית של "New Government Offices (HM Treasury) and archway link ... King Charles Street", שבה נאמר שהמרתף המבוטן "contains the 'War Rooms'". זו נקודת מבנה מארח (לא נקודת המוזיאון עצמו; אין כניסה). source: https://historicengland.org.uk/listing/the-list/list-entry/1066103 | קוד: NHLE 1066103.
- NGR: TQ 29956 79753 (529956, 179753); pyproj; דיוק: כמה מטרים לנקודת הרשומה, אך המבנה גדול ולכן הנקודה עשויה להיות רחוקה עשרות מטרים מ-Clive Steps.
- כניסה: null כקואורדינטות. נקודות מוצהרות בשם: Clive Steps (כתובת) ו-Birdcage Walk (כניסה נגישה); ללא קואורדינטות מאומתות.
- proposed_status: **partial** — זהות וכתובת מאומתות; מיקום הוא של מבנה מארח, לא של פתח המוזיאון.

## PLACE-0014 | National Portrait Gallery
- שם רשמי: National Portrait Gallery (Historic England; רשימה בכתובת Charing Cross Road WC2). סוג: גלריה לאומית. אזור: Westminster, ליד Trafalgar Square.
- כתובת מאומתת: St Martin's Place, London WC2H 0HE. מקור: https://www.npg.org.uk/visit/ — קטעים: "located on St Martin's Place, London, WC2H 0HE"; "The main entrance is at Ross Place. The groups entrance is on St Martin's Place." מספר רחוב ל-Ross Place: null. ארכיון Heinz: 39–45 Orange Street.
- lat, lon: 51.509483, -0.128201 | WGS84 | point_type: נקודת מבנה | source: https://historicengland.org.uk/listing/the-list/list-entry/1066285 | קוד: NHLE 1066285.
- NGR: TQ 29995 80611 (529995, 180611); pyproj; דיוק: כמה מטרים.
- כניסה: Ross Place (ראשית, בשם בלבד); כניסת קבוצות ב-St Martin's Place. קואורדינטות: null.
- proposed_status: **supported** — זהות, כתובת ומיקום מבנה. פער: אין נקודת כניסה, אין OSM.

## PLACE-0015 | National Gallery
- שם רשמי: National Gallery (Historic England, Grade I). סוג: גלריה לאומית. אזור: Trafalgar Square, לונדון.
- כתובת מאומתת: Trafalgar Square, London WC2N 5DN (הכניסה דרך Sainsbury Wing). מקור: https://www.nationalgallery.org.uk/visiting/plan-your-visit — קטעים: "Entrance via Sainsbury Wing. Trafalgar Square, London WC2N 5DN"; "Our main entrance for everyone is the Sainsbury Wing. It faces onto Trafalgar Square, at the corner of Pall Mall and Whitcomb Street."
- lat, lon (מבנה ראשי): 51.508889, -0.128715 | WGS84 | point_type: נקודת מבנה | source: https://historicengland.org.uk/listing/the-list/list-entry/1066236 | קוד: NHLE 1066236.
- NGR: TQ 29961 80544 (529961, 180544); pyproj; דיוק: כמה מטרים. (רשומה נפרדת ב-Heritage Gateway 1104372 נותנת TQ 29950 80561 — עקבית בטווח כ-20 מ'.)
- מבנה-משנה Sainsbury Wing: NHLE 1451082, NGR TQ2988580510 → 51.508600, -0.129822 (מבנה-משנה, לא נקודת דלת).
- כניסה: Sainsbury Wing (אומת בשם; הקואורדינטות שלמעלה הן של מבנה-משנה ולא של הדלת). כניסת ציבור כנקודה: null.
- proposed_status: **supported** — פער: אין OSM, אין נקודת דלת.

## סיכום
- supported: 4 (PLACE-0011, 0012, 0014, 0015); partial: 1 (PLACE-0013); blocked: 0; unchecked: 0.
- כניסות חסרות (קואורדינטות): כל 5 המזהים. כניסות בשם בלבד: 0012 (North Entrance), 0013 (Clive Steps / Birdcage Walk), 0014 (Ross Place), 0015 (Sainsbury Wing); 0011: null.

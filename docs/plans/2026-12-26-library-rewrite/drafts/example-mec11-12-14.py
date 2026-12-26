import sys; sys.path.insert(0,'tools')
from cards import *
F=('sym','`F` — a force acting on the body, in newtons (N)','`F` — כוח שפועל על הגוף, בניוטון (N)')
Fp=('sym','`F_(∥)` — the part of the force along the direction of motion, in newtons (N). Plus if it points with the motion, minus if against it','`F_(∥)` — החלק של הכוח שלאורך כיוון התנועה, בניוטון (N). פלוס אם הוא עם כיוון התנועה, מינוס אם נגדה')
W=('sym','`W` — work: the energy a force gives a body (or takes from it), in joules (J)','`W` — עבודה: האנרגיה שכוח נותן לגוף (או לוקח ממנו), בג\'אול (J)')
d=('sym','`d` — the distance the body moves, in metres (m)','`d` — המרחק שהגוף עובר, במטרים (m)')
m=('sym','`m` — the mass of the body, in kilograms (kg)','`m` — המסה של הגוף, בקילוגרמים (kg)')
g=('sym','`g` — the acceleration of gravity, about `9.8 m/s²`','`g` — תאוצת הכובד, בערך `9.8 m/s²`')
K=('sym','`K` — kinetic energy: the energy a body has because it moves, in joules (J)','`K` — אנרגיה קינטית: האנרגיה שיש לגוף בגלל שהוא נע, בג\'אול (J)')
v=('sym','`v` — the speed of the body, in metres per second (m/s)','`v` — מהירות הגוף, במטרים לשנייה (m/s)')
v12=('sym','`v₁`, `v₂` — the speed at the start and at the end','`v₁`, `v₂` — המהירות בהתחלה ובסוף')
KU12=('sym','`K₁`, `U₁` and `K₂`, `U₂` — the kinetic and potential energy at the start (1) and at the end (2)','`K₁`, `U₁` ו־`K₂`, `U₂` — האנרגיה הקינטית והפוטנציאלית בהתחלה (1) ובסוף (2)')
x=('sym','`x` — how far the spring is stretched or squeezed from its natural length, in metres (m)','`x` — כמה הקפיץ מתוח או דחוס ביחס לאורך הטבעי שלו, במטרים (m)')
k=('sym','`k` — the spring constant: how stiff the spring is, in newtons per metre (N/m)','`k` — קבוע הקפיץ: כמה הקפיץ קשיח, בניוטון למטר (N/m)')
SVGA='''<svg class="ill" viewBox="0 0 420 200" role="img" aria-label="a box pulled by a force F at angle theta to the floor; the part of the force along the floor is F parallel, and the box moves a distance d">
    <path class="ax" d="M30 150 H400"/>
    <rect class="box" x="70" y="100" width="80" height="50"/><rect class="gd" x="280" y="100" width="80" height="50"/>
    <path class="cv" d="M110 120 L173.9 75.3"/><path class="vh" d="M183.7 68.4 L176.8 79.4 L171 71.2 Z"/>
    <path class="cv3" d="M110 120 H172"/><path class="vh3" d="M184 120 L172 125 L172 115 Z"/><path class="gd" d="M183.7 68.4 V120"/><path class="ax" d="M145 120 A35 35 0 0 0 138.7 99.9"/>
    <path class="cv2" d="M80 175 L318 175"/><path class="vh2" d="M330 175 L318 180 L318 170 Z"/>
    <text x="190" y="66">F</text><text x="152" y="114">θ</text><text x="192" y="126">F∥ = F cos θ</text><text x="200" y="194">d</text>
  </svg>'''
SVGK='''<svg class="ill" viewBox="0 0 420 200" role="img" aria-label="the force F = kx on a graph against x: a straight line from 0; the work is the triangle under it, one half times x times kx">
    <path class="band" d="M80 165 L300 165 L300 45 Z"/>
    <path class="ax" d="M60 165 H380 M80 185 V20"/>
    <path class="cv" d="M80 165 L330 28.6"/>
    <path class="gd" d="M300 165 V45 H80"/>
    <text x="372" y="184">x</text><text x="58" y="30">F</text><text x="296" y="184">x</text><text x="48" y="50">kx</text><text x="204" y="140">W = ½ kx²</text>
  </svg>'''
P='p'
main=('mec11:kinetic-energy-and-the-work-energy-theor','Work and kinetic energy: the main equations','עבודה ואנרגיה קינטית: המשוואות העיקריות','Definition, Theorem',[
 ('eq','**Work:** `W = F_(∥) d`','**עבודה:** `W = F_(∥) d`'),
 ('eq','**Kinetic energy:** `K = 1/(2) mv²`','**אנרגיה קינטית:** `K = 1/(2) mv²`'),
 ('eq','**Work–energy theorem:** `W_(net) = K₂ − K₁ = 1/(2) mv₂² − 1/(2) mv₁²`','**משפט עבודה–אנרגיה:** `W_(net) = K₂ − K₁ = 1/(2) mv₂² − 1/(2) mv₁²`'),
 W,Fp,d,K,m,v,
 ('sym','`W_(net)` — the net work: the work of all the forces added together','`W_(net)` — העבודה הכוללת: סכום העבודות של כל הכוחות'),
 ('sym','`K₁`, `v₁` and `K₂`, `v₂` — the kinetic energy and speed at the start (1) and at the end (2)','`K₁`, `v₁` ו־`K₂`, `v₂` — האנרגיה הקינטית והמהירות בהתחלה (1) ובסוף (2)'),
 (P,'**Work** is force times distance. Push a cart with `10 N` for `5 m` along its path: the work is `50 J`. Only the part of the force along the motion counts.','**עבודה** היא כוח כפול מרחק. דוחפים עגלה בכוח `10 N` לאורך `5 m` בכיוון התנועה: העבודה היא `50 J`. רק החלק של הכוח שלאורך התנועה נחשב.'),
 (P,'**Work changes the speed.** Positive net work speeds the body up, negative net work slows it down, and zero net work leaves its speed as it was.','**עבודה משנה את המהירות.** עבודה כוללת חיובית מאיצה את הגוף, שלילית מאטה אותו, ואפס משאירה את המהירות כמו שהייתה.'),
 (P,'**Example:** that cart has mass `4 kg`, starts from rest, and has no friction. `50 = 1/(2) · 4 · v₂²`, so `v₂² = 25` and `v₂ = 5 m/s`.','**דוגמה:** לעגלה הזאת מסה של `4 kg`, היא מתחילה ממנוחה ואין חיכוך. `50 = 1/(2) · 4 · v₂²`, ולכן `v₂² = 25` ו־`v₂ = 5 m/s`.'),
 (P,'**Where the theorem comes from** (for a constant net force): Newton\'s second law says the net force is `ma`, where `a` is the acceleration. So `W_(net) = m a d`. Motion with constant acceleration gives `a d = (v₂² − v₁²)/2`. Put it in and you get the theorem.','**מאיפה המשפט מגיע** (לכוח שקול קבוע): לפי החוק השני של ניוטון הכוח השקול הוא `ma`, כאשר `a` היא התאוצה. לכן `W_(net) = m a d`. בתנועה בתאוצה קבועה `a d = (v₂² − v₁²)/2`. מציבים ומקבלים את המשפט.'),
],'Work, Kinetic energy')
angle=('mec11:work','Work of a force at an angle','העבודה של כוח בזווית','Formula',[
 ('eq','**The part of the force along the motion:** `F_(∥) = F cos θ`','**החלק של הכוח שלאורך התנועה:** `F_(∥) = F cos θ`'),
 ('eq','**So the work is:** `W = F d cos θ`','**ולכן העבודה היא:** `W = F d cos θ`'),
 W,F,Fp,d,
 ('sym','`θ` — the angle between the force and the direction of motion','`θ` — הזווית בין הכוח לכיוון התנועה'),
 ('sym','`cos θ` — the cosine of that angle: what fraction of the force points along the motion','`cos θ` — הקוסינוס של הזווית: איזה חלק מהכוח פונה לאורך התנועה'),
 ('raw',SVGA,None),
 (P,'**It is the same equation**, `W = F_(∥) d`. The cosine is only the way to find `F_(∥)` when the force is tilted.','**זו אותה משוואה**, `W = F_(∥) d`. הקוסינוס הוא רק הדרך למצוא את `F_(∥)` כשהכוח נטוי.'),
 ('li','`θ = 0°` (force along the motion): `W = Fd`, all of it counts.','`θ = 0°` (כוח לאורך התנועה): `W = Fd`, כולו נחשב.'),
 ('li','`θ = 90°` (force across the motion): `W = 0`.','`θ = 90°` (כוח מאונך לתנועה): `W = 0`.'),
 ('li','`θ = 180°` (force against the motion): `W = −Fd`, it takes energy away.','`θ = 180°` (כוח נגד התנועה): `W = −Fd`, הוא לוקח אנרגיה.'),
 (P,'**Example:** a rope pulls a box with `50 N` at `60°` above the floor, for `4 m`. `F_(∥) = 50 · cos 60° = 25 N`, so `W = 25 · 4 = 100 J`.','**דוגמה:** חבל מושך ארגז בכוח `50 N` בזווית `60°` מעל הרצפה, לאורך `4 m`. `F_(∥) = 50 · cos 60° = 25 N`, ולכן `W = 25 · 4 = 100 J`.'),
 (P,'**Short vector form:** `W = F⃗ · d⃗`. The arrows mean vectors (size and direction), and the dot is the scalar product, which already contains the cosine.','**כתיבה וקטורית קצרה:** `W = F⃗ · d⃗`. החצים מסמנים וקטורים (גודל וכיוון), והנקודה היא מכפלה סקלרית, שכבר כוללת את הקוסינוס.'),
],None)
common=('mec11:the-work-of-common-forces','The work of common forces','העבודה של כוחות נפוצים','Formula',[
 ('eq','**Gravity:** `W = −m g h` going up, `W = +m g h` going down','**כובד:** `W = −m g h` בעלייה, `W = +m g h` בירידה'),
 ('eq','**Kinetic friction:** `W = −f d`','**חיכוך קינטי:** `W = −f d`'),
 ('eq','**Normal force** (from a surface at rest): `W = 0`','**כוח נורמלי** (ממשטח במנוחה): `W = 0`'),
 W,m,g,
 ('sym','`h` — the change in height (straight up or down), in metres (m)','`h` — השינוי בגובה (ישר למעלה או למטה), במטרים (m)'),
 ('sym','`f` — the friction force, in newtons (N)','`f` — כוח החיכוך, בניוטון (N)'),d,
 (P,'**Why the signs:** gravity points down, so it works against a body going up and with a body going down. Friction points against the motion, so it takes energy. The normal force is at `90°` to the motion, so it does no work.','**למה הסימנים האלה:** הכובד פונה למטה, ולכן הוא נגד גוף שעולה ועם גוף שיורד. החיכוך פונה נגד התנועה, ולכן הוא לוקח אנרגיה. הכוח הנורמלי בזווית `90°` לתנועה, ולכן הוא לא עושה עבודה.'),
 (P,'**Several forces:** find the work of each one and add them, with their signs. That is the net work.','**כמה כוחות:** מוצאים את העבודה של כל אחד ומחברים, עם הסימנים. זו העבודה הכוללת.'),
 (P,'**Example:** a box is pulled `3 m` along a level floor by a horizontal force of `40 N`, with friction of `15 N`. Pull: `40 · 3 = 120 J`. Friction: `−15 · 3 = −45 J`. Gravity and the normal force: `0`. Net work: `120 − 45 = 75 J`.','**דוגמה:** מושכים ארגז `3 m` על רצפה מאוזנת בכוח אופקי של `40 N`, עם חיכוך של `15 N`. המשיכה: `40 · 3 = 120 J`. החיכוך: `−15 · 3 = −45 J`. הכובד והכוח הנורמלי: `0`. העבודה הכוללת: `120 − 45 = 75 J`.'),
],None)
vary=('mec11:the-work-of-a-varying-force','The work of a changing force','העבודה של כוח משתנה','Formula',[
 ('eq','**Force that changes along a line:** `W = ∫_(x₁)^(x₂) F(x) dx`','**כוח שמשתנה לאורך קו ישר:** `W = ∫_(x₁)^(x₂) F(x) dx`'),
 ('eq','**Stretching a spring from its natural length:** `W = 1/(2) kx²`','**מתיחת קפיץ מהאורך הטבעי שלו:** `W = 1/(2) kx²`'),
 W,
 ('sym','`x` — the position of the body along the line; for a spring, how far it is stretched, in metres (m)','`x` — מיקום הגוף לאורך הקו; בקפיץ, כמה הוא מתוח, במטרים (m)'),
 ('sym','`x₁`, `x₂` — where the motion starts and where it ends','`x₁`, `x₂` — היכן התנועה מתחילה והיכן היא נגמרת'),
 ('sym','`F(x)` — the force along the line when the body is at `x`, in newtons (N)','`F(x)` — הכוח לאורך הקו כשהגוף נמצא ב־`x`, בניוטון (N)'),
 ('sym','`dx` — a tiny step along the line','`dx` — צעד זעיר לאורך הקו'),
 ('sym','`∫` — the integral: add up the tiny pieces, from `x₁` to `x₂`','`∫` — אינטגרל: מחברים את כל החתיכות הזעירות, מ־`x₁` עד `x₂`'),
 k,('raw',SVGK,None),
 (P,'**The idea:** `W = F_(∥) d` (where `d` is the distance) needs one fixed force. When the force changes, cut the path into tiny steps `dx`. On each step the force is almost fixed, so the work there is `F(x) dx`. Add all the steps. On a graph of the force, that sum is the **area under the line**.','**הרעיון:** `W = F_(∥) d` (כאשר `d` הוא המרחק) דורשת כוח קבוע אחד. כשהכוח משתנה, חותכים את הדרך לצעדים זעירים `dx`. בכל צעד הכוח כמעט קבוע, ולכן העבודה בו היא `F(x) dx`. מחברים את כל הצעדים. בגרף של הכוח, הסכום הזה הוא **השטח מתחת לקו**.'),
 (P,'**The spring:** stretching it takes a force `F = kx`, which grows steadily from 0. The area is a triangle with base `x` and height `kx`, so `W = 1/(2) · x · kx = 1/(2) kx²`.','**הקפיץ:** כדי למתוח אותו צריך כוח `F = kx`, שגדל בהדרגה מ־0. השטח הוא משולש עם בסיס `x` וגובה `kx`, ולכן `W = 1/(2) · x · kx = 1/(2) kx²`.'),
 (P,'**Example:** a spring with `k = 200 N/m` stretched by `0.1 m` takes `1/(2) · 200 · 0.1² = 1 J`. Stretched twice as far it takes four times as much, `4 J`.','**דוגמה:** מתיחת קפיץ עם `k = 200 N/m` ב־`0.1 m` דורשת `1/(2) · 200 · 0.1² = 1 J`. מתיחה כפולה דורשת פי ארבעה, `4 J`.'),
 (P,'**On a curved path** the same idea is written `W = ∫ F⃗ · dr⃗`. Here `r⃗` is the **position vector**: the arrow from the origin to the body. `dr⃗` is a tiny step along the path, and the dot (scalar product) keeps only the part of the force `F⃗` along that step.','**במסלול עקום** כותבים את אותו רעיון כך: `W = ∫ F⃗ · dr⃗`. כאן `r⃗` הוא **וקטור המקום**: החץ מהראשית אל הגוף. `dr⃗` הוא צעד זעיר לאורך המסלול, והנקודה (מכפלה סקלרית) משאירה רק את החלק של הכוח `F⃗` שלאורך הצעד.'),
],None)
U=('sym','`U` — potential energy: energy stored because of position, in joules (J)','`U` — אנרגיה פוטנציאלית: אנרגיה שאגורה בגלל המקום, בג\'אול (J)')
E_=('sym','`E` — mechanical energy: kinetic plus potential, in joules (J)','`E` — אנרגיה מכנית: קינטית ועוד פוטנציאלית, בג\'אול (J)')
h_=('sym','`h` — the height above the zero level you choose, in metres (m)','`h` — הגובה מעל מפלס האפס שבוחרים, במטרים (m)')
TAB='''<div class="bi-table" data-cpart="expl" data-table='{"rows":[{"c":["1 kg dropped from 5 m","U (J)","K (J)","E (J)"]},{"c":["at the top","49","0","49"]},{"c":["half way down","24.5","24.5","49"]},{"c":["at the ground","0","49","49"]}],"head":1,"side":1}'></div>'''
pot=('mec12:gravitational-potential-energy-and-mecha','Potential energy and conservation: the main equations','אנרגיה פוטנציאלית ושימור: המשוואות העיקריות','Definition, Theorem',[
 ('eq','**Gravitational potential energy:** `U = m g h`','**אנרגיה פוטנציאלית כובדית:** `U = m g h`'),
 ('eq','**Mechanical energy:** `E = K + U`','**אנרגיה מכנית:** `E = K + U`'),
 ('eq','**Conservation of mechanical energy** (no friction): `K₁ + U₁ = K₂ + U₂`','**שימור האנרגיה המכנית** (בלי חיכוך): `K₁ + U₁ = K₂ + U₂`'),
 U,m,g,h_,
 ('sym','`K` — kinetic energy, `1/(2) mv²`, where `v` is the speed, in joules (J)','`K` — אנרגיה קינטית, `1/(2) mv²`, כאשר `v` היא המהירות, בג\'אול (J)'),
 E_,KU12,
 (P,'**Potential energy:** lifting a body by `h` takes work `m g h`. That energy is stored, and the body gets it back as speed when it falls. Choose the zero level anywhere you like: only the **change** in height matters.','**אנרגיה פוטנציאלית:** הרמת גוף לגובה `h` דורשת עבודה `m g h`. האנרגיה הזאת נאגרת, והגוף מקבל אותה בחזרה כמהירות כשהוא נופל. בוחרים את מפלס האפס איפה שרוצים: רק **השינוי** בגובה חשוב.'),
 (P,'**Conservation:** when only gravity and springs do work, energy moves between `K` and `U`, but the sum `E` stays the same.','**שימור:** כשרק הכובד וקפיצים עושים עבודה, האנרגיה עוברת בין `K` ל־`U`, אבל הסכום `E` נשאר קבוע.'),
 ('raw',TAB,None),
 (P,'**Example:** the body in the table starts at rest, so `m g h = 1/(2) mv₂²`, where `v₂` is its speed at the ground. The mass cancels: `v₂ = √(2gh) = √(2 · 9.8 · 5) ≈ 9.9 m/s`.','**דוגמה:** הגוף שבטבלה מתחיל ממנוחה, ולכן `m g h = 1/(2) mv₂²`, כאשר `v₂` היא מהירותו בקרקע. המסה מצטמצמת: `v₂ = √(2gh) = √(2 · 9.8 · 5) ≈ 9.9 m/s`.'),
],None)
spring=('mec12:the-potential-energy-of-a-spring','The potential energy of a spring','האנרגיה הפוטנציאלית של קפיץ','Formula',[
 ('eq','**Potential energy of a spring:** `U = 1/(2) kx²`','**אנרגיה פוטנציאלית של קפיץ:** `U = 1/(2) kx²`'),
 ('eq','**Force of the spring (Hooke\'s law):** `F = −kx`','**הכוח של הקפיץ (חוק הוק):** `F = −kx`'),
 ('sym','`U` — the energy stored in the spring, in joules (J)','`U` — האנרגיה שאגורה בקפיץ, בג\'אול (J)'),
 k,x,
 ('sym','`F` — the force the spring pulls or pushes with, in newtons (N). The minus says it points back toward the natural length','`F` — הכוח שבו הקפיץ מושך או דוחף, בניוטון (N). המינוס אומר שהוא פונה בחזרה לאורך הטבעי'),
 (P,'**Where it comes from:** `1/(2) kx²` is exactly the work it took to stretch the spring (The work of a changing force). The spring stores it and gives it back when released.','**מאיפה זה מגיע:** `1/(2) kx²` היא בדיוק העבודה שנדרשה כדי למתוח את הקפיץ (העבודה של כוח משתנה). הקפיץ אוגר אותה ומחזיר אותה כשמשחררים אותו.'),
 (P,'**Example:** a spring gun with `k = 400 N/m` is squeezed by `0.1 m`, so it stores `1/(2) · 400 · 0.1² = 2 J`. All of it becomes the kinetic energy of a `0.2 kg` ball: `2 = 1/(2) · 0.2 · v²`, where `v` is the ball\'s speed, so `v ≈ 4.5 m/s`.','**דוגמה:** רובה קפיץ עם `k = 400 N/m` נדחס ב־`0.1 m`, ולכן הוא אוגר `1/(2) · 400 · 0.1² = 2 J`. הכול הופך לאנרגיה הקינטית של כדור של `0.2 kg`: `2 = 1/(2) · 0.2 · v²`, כאשר `v` היא מהירות הכדור, ולכן `v ≈ 4.5 m/s`.'),
],None)
fric=('mec12:when-friction-acts','Energy with friction','אנרגיה עם חיכוך','Formula',[
 ('eq','**Energy with friction:** `K₁ + U₁ − f d = K₂ + U₂`','**אנרגיה עם חיכוך:** `K₁ + U₁ − f d = K₂ + U₂`'),
 KU12,
 ('sym','`f` — the kinetic friction force, in newtons (N)','`f` — כוח החיכוך הקינטי, בניוטון (N)'),
 ('sym','`d` — the distance the body slides, in metres (m)','`d` — המרחק שהגוף מחליק, במטרים (m)'),
 ('sym','`f d` — the energy friction takes away, in joules (J)','`f d` — האנרגיה שהחיכוך לוקח, בג\'אול (J)'),
 (P,'**In words:** what you start with, minus what friction takes, is what is left. The lost energy isn\'t destroyed: it turns into heat.','**במילים:** מה שהיה בהתחלה, פחות מה שהחיכוך לוקח, הוא מה שנשאר. האנרגיה שאבדה לא נהרסת: היא הופכת לחום.'),
 (P,'**Example:** a sled starts from rest and slides `10 m` down a slope, dropping `5 m`. Its mass is `20 kg` and the friction is `17 N`. Start: `U₁ = 20 · 9.8 · 5 = 980 J`. Friction takes `17 · 10 = 170 J`. Left at the bottom: `K₂ = 810 J`. Then `810 = 1/(2) · 20 · v₂²`, where `v₂` is the speed at the bottom, so `v₂ = 9 m/s`.','**דוגמה:** מזחלת מתחילה ממנוחה ומחליקה `10 m` במורד מדרון, בירידה של `5 m`. המסה שלה `20 kg` והחיכוך `17 N`. בהתחלה: `U₁ = 20 · 9.8 · 5 = 980 J`. החיכוך לוקח `17 · 10 = 170 J`. נשאר בתחתית: `K₂ = 810 J`. אז `810 = 1/(2) · 20 · v₂²`, כאשר `v₂` היא המהירות בתחתית, ולכן `v₂ = 9 m/s`.'),
],None)
cons=('mec12:conservative-forces','Conservative forces','כוחות משמרים','Definition',[
 ('desc','A force is **conservative** when its work between two points depends only on the points, **not on the path** between them. Around a closed path its total work is zero.','כוח הוא **משמר** כשהעבודה שלו בין שתי נקודות תלויה רק בנקודות, **לא במסלול** ביניהן. במסלול סגור העבודה הכוללת שלו היא אפס.'),
 (P,'**Conservative:** gravity, the force of a spring, electric forces between charges at rest. Lifting a body to a certain height takes the same work straight up or along a ramp without friction. That is why these forces can have a potential energy: it depends only on the position.','**משמרים:** הכובד, הכוח של קפיץ, כוחות חשמליים בין מטענים במנוחה. הרמת גוף לגובה מסוים דורשת אותה עבודה ישר למעלה או במעלה רמפה בלי חיכוך. לכן לכוחות האלה יכולה להיות אנרגיה פוטנציאלית: היא תלויה רק במקום.'),
 (P,'**Not conservative:** friction. A longer path means more energy lost, so there is no potential energy for friction.','**לא משמר:** חיכוך. מסלול ארוך יותר פירושו יותר אנרגיה שאובדת, ולכן אין אנרגיה פוטנציאלית לחיכוך.'),
],None)
law=('mec14:the-law-of-conservation-of-energy','The law of conservation of energy','חוק שימור האנרגיה','Theorem',[
 ('desc','**Energy is never created or destroyed.** It only changes form, or moves from one body to another. In a closed system (nothing goes in or out) the total stays constant.','**אנרגיה לא נוצרת ולא נהרסת.** היא רק משנה צורה, או עוברת מגוף לגוף. במערכת סגורה (שום דבר לא נכנס או יוצא) הסכום הכולל נשאר קבוע.'),
 (P,'**Forms of energy:** kinetic, potential, heat, chemical (fuel, food), electric, light, nuclear. A power station turns the chemical energy of fuel into heat, then motion, then electricity.','**צורות של אנרגיה:** קינטית, פוטנציאלית, חום, כימית (דלק, מזון), חשמלית, אור, גרעינית. תחנת כוח הופכת את האנרגיה הכימית של הדלק לחום, אחר כך לתנועה, ואז לחשמל.'),
 (P,'**Don\'t mix them up:** **mechanical** energy (kinetic plus potential) stays constant only without friction. The **total** energy, heat included, always does.','**לא להתבלבל:** האנרגיה **המכנית** (קינטית ועוד פוטנציאלית) נשארת קבועה רק בלי חיכוך. האנרגיה **הכוללת**, כולל החום, תמיד קבועה.'),
],None)
power=('mec14:power','Power: how fast work is done','הספק: כמה מהר נעשית העבודה','Definition, Formula',[
 ('eq','**Power:** `P = W/t`','**הספק:** `P = W/t`'),
 ('eq','**Power of a force on a moving body:** `P = F_(∥) v`','**ההספק של כוח על גוף נע:** `P = F_(∥) v`'),
 ('sym','`P` — power: the energy per second, in watts (W). `1 W = 1 J/s`','`P` — הספק: האנרגיה בכל שנייה, בוואט (W). `1 W = 1 J/s`'),
 ('sym','`W` in the equation — the work done, in joules (J). (As a unit, W means watt.)','`W` במשוואה — העבודה שנעשתה, בג\'אול (J). (כיחידה, W פירושו ואט.)'),
 ('sym','`t` — the time it took, in seconds (s)','`t` — הזמן שזה לקח, בשניות (s)'),
 Fp,v,
 (P,'**In words:** two cranes that lift the same load to the same height do the same work, but the faster one has more power.','**במילים:** שני עגורנים שמרימים אותו מטען לאותו גובה עושים אותה עבודה, אבל למהיר יותר יש הספק גדול יותר.'),
 (P,'**Where the second one comes from:** `P = (F_(∥) d)/t`, and `d/t` (distance over time) is the speed `v`. When the speed changes, it gives the power at that moment.','**מאיפה השנייה מגיעה:** `P = (F_(∥) d)/t`, ו־`d/t` (מרחק חלקי זמן) היא המהירות `v`. כשהמהירות משתנה, מקבלים את ההספק באותו רגע.'),
 (P,'**Example:** lifting a `300 kg` lift by `20 m` in `15 s` takes `300 · 9.8 · 20 = 58 800 J`, so the power is `58 800/15 = 3920 W`.','**דוגמה:** הרמת מעלית של `300 kg` ב־`20 m` במשך `15 s` דורשת `300 · 9.8 · 20 = 58 800 J`, ולכן ההספק הוא `58 800/15 = 3920 W`.'),
 (P,'**Other units:** 1 horsepower is about `746 W`. A kilowatt-hour is **energy**, not power: `1 kWh = 3.6 × 10⁶ J`. A 1.5 kW heater on for 2 hours uses 3 kWh.','**יחידות נוספות:** כוח סוס אחד הוא בערך `746 W`. קילוואט־שעה היא **אנרגיה**, לא הספק: `1 kWh = 3.6 × 10⁶ J`. תנור של 1.5 kW שדולק שעתיים צורך 3 kWh.'),
],'Power')
replace_pane('mec11','11','Work and kinetic energy',[main,angle,common,vary])
replace_pane('mec12','12','Potential energy and conservation of mechanical energy',[pot,spring,fric,cons])
replace_pane('mec14','13','Conservation of energy and power',[law,power])
L=lambda xs:'\n### What each letter means\n'+'\n'.join('- '+a[1] for a in xs)
LH=lambda xs:'\n### מה כל אות אומרת\n'+'\n'.join('- '+a[2] for a in xs)
th=('sym','`θ` — the angle between a force and the direction of motion','`θ` — הזווית בין כוח לכיוון התנועה')
f_=('sym','`f` — the friction force, in newtons (N)','`f` — כוח החיכוך, בניוטון (N)')
ws=[W,('sym','`W_(net)` — the work of all the forces added together','`W_(net)` — סכום העבודות של כל הכוחות'),F,Fp,d,th,f_,
 ('sym','`N` — the normal force: the push of the surface, at 90° to it, in newtons (N)','`N` — הכוח הנורמלי: הדחיפה של המשטח, בזווית 90° אליו, בניוטון (N)'),
 ('sym','`μ_(k)` — the coefficient of kinetic friction: `f = μ_(k) N`','`μ_(k)` — מקדם החיכוך הקינטי: `f = μ_(k) N`'),m,v12]
edit_method('pp_bi_mecwork',{
 'st_bi_mecwork1':("A free-body diagram; mark the displacement `S`.","A free-body diagram; mark the distance `d` the body moves."+L(ws),"תרשים כוחות; מסמנים את המרחק `d` שהגוף עובר."+LH(ws)),
 'st_bi_mecwork2':("`W = FS cos θ`, with `θ` between that force and the displacement. Perpendicular forces: `0`. Friction: `−fS`.","`W = F_(∥) d` for each force. If the force is tilted, `F_(∥) = F cos θ`. Perpendicular forces: `0`. Friction: `−f d`.","`W = F_(∥) d` לכל כוח. אם הכוח נטוי, `F_(∥) = F cos θ`. כוחות מאונכים: `0`. חיכוך: `−f d`.")})
es=[('sym','`E` — mechanical energy: kinetic plus potential, in joules (J). `E_(before)` and `E_(after)` are its values at the two moments','`E` — אנרגיה מכנית: קינטית ועוד פוטנציאלית, בג\'אול (J). `E_(before)` ו־`E_(after)` הם הערכים שלה לפני ואחרי'),m,v,g,h_,k,x,f_,('sym','`d` — the distance the body slides with friction, in metres (m)','`d` — המרחק שהגוף מחליק עם חיכוך, במטרים (m)'),('sym','`μ_(k)` — the coefficient of kinetic friction: friction divided by the normal force','`μ_(k)` — מקדם החיכוך הקינטי: החיכוך חלקי הכוח הנורמלי')]
import json as J
T=J.load(open(HE,encoding='utf8'))['text']
o1='"Before" and "after": the one you know everything about and the one you ask about. Choose the zero level for `h`.'
edit_method('pp_bi_mecenergy',{'st_bi_mecenergy1':(o1,o1+L(es),T[o1]+LH(es))})
ps=[('sym','`P` — power: energy per second, in watts (W)','`P` — הספק: אנרגיה לשנייה, בוואט (W)'),('sym','`P_(out)` — the useful power that comes out','`P_(out)` — ההספק המועיל שיוצא'),W,('sym','`t` — the time, in seconds (s)','`t` — הזמן, בשניות (s)'),m,g,('sym','`h` — the height it is lifted, in metres (m)','`h` — הגובה שאליו מרימים, במטרים (m)'),('sym','`ΔK` — the change in kinetic energy, in joules (J)','`ΔK` — השינוי באנרגיה הקינטית, בג\'אול (J)'),('sym','`c` — the specific heat: joules to warm 1 kg by 1 degree, in J/(kg·K)','`c` — החום הסגולי: כמה ג\'אול מחממים 1 ק"ג במעלה אחת, ב־J/(kg·K)'),('sym','`ΔT` — the change in temperature, in degrees','`ΔT` — השינוי בטמפרטורה, במעלות'),('sym','`E` — the efficiency: useful power out divided by power in, a number between 0 and 1','`E` — הנצילות: ההספק המועיל שיוצא חלקי ההספק שנכנס, מספר בין 0 ל־1')]
o2="Lifting: `m g h`; speeding up: `ΔK`; heating: `mcΔT`."
edit_method('pp_bi_mecpower',{'st_bi_mecpower1':(o2,o2+L(ps),T[o2]+LH(ps))})
t=open(ETI,encoding='utf8').read(); i=t.index('{ "id": "pp_bi_mecwork"'); e=t.index('\n{ "id": "pp_',i+5); mm=t[i:e]
print('S labels',mm.count('>S<'),mm.count('displacement S'),mm.count('F S cos'))
mm=mm.replace('>S (displacement)<','>d (distance)<').replace('>S = 10 m<','>d = 10 m<').replace('F S cos θ','F d cos θ').replace('−f S','−f d').replace('displacement S','direction of motion, over a distance d').replace('F S cos theta','F d cos theta').replace('minus f S','minus f d')
t=t[:i]+mm+t[e:]
j=J.load(open(HE,encoding='utf8'))
for sec in ('ui','names','text'):
    for k_ in list(j[sec]):
        nk=k_.replace('F S cos θ','F d cos θ').replace('−f S','−f d')
        if nk!=k_: j[sec][nk]=j[sec].pop(k_).replace('F S cos θ','F d cos θ').replace('−f S','−f d'); print('he',nk,j[sec][nk])
j['ui']['d (distance)']='d (מרחק)'; j['ui'][LETTERS]='מה כל אות אומרת'; save(t,j)
# names no longer used
for n in ['Work done by a force','The work of a varying force','Kinetic energy and the work–energy theorem','Gravitational potential energy and mechanical energy','When friction acts','Power: the rate of doing work']:
    if t.count('>'+n+'<')==0 and '"name": "'+n not in t: j['names'].pop(n,None)
save(t,j)

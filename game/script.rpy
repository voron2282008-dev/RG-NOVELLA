# Сценарий игры распологается в этом файле.
define kolya = Character("Коля", color="#00CED1")
define tanya = Character("Таня", color="#FF00FF")
define dima = Character("Дима", color="#FFA500")
define sasha = Character("Саша",color="#00FF00")
define ilya = Character("Илья", color="#FF0000")
define danya = Character("Даня", color="#20B2AA")
define kobelev = Character("Артём", color="#FF1493")
define vanya = Character("Ваня", color="#FAFAD2")
define varaksin = Character("Вараксин", color="#BDB76B")
define n = Character(None, what_italic=True, what_color="#ffffff") #Рассказчик (мои мысли)
define train_talker = Character("Громкоговоритель", what_italic=True, what_color="#ffffff")
define config.end_splash_transition = Dissolve(1.0)

transform left_no_legs:
    xalign 0.08  
    yalign 1.0   
    yoffset 320  
transform center_face:
    xalign 0.5     
    yalign 0.0    
    zoom 2.2       
    yoffset -60    
transform right_no_legs:
    xalign 0.92  
    yalign 1.0     
    yoffset 380   
transform center_pos:
    xalign 0.5     
    yalign 1.0     
    yoffset 380  
define config.enter_transition = Dissolve(1.0)

#Стартовое интро
label splashscreen:
    scene black
    pause 0.5
    scene logo with Dissolve(1.0)
    pause 3.0
    scene black with Dissolve(1.0)
    return

# Здесь начанается игра
label start:
    scene black

    n "Вот и почти прошел очередной год."
    n "Ну а в РГ все как обычно, Янка находится в самом низу пищевой цепи, Вараксин так и не вернул долги."
    n "А, еще Ванек всех пранканул с рехабом, хах, мелкий говнюк, я ведь поверил."
    n "Ну да ладно, если смотреть на весь лор РГ, ни на одном Новом Году не было конфликтов, разве что все набухивались в хлам."
    n "Жаль, что последний год я не смог приехать из-за обстоятельств. Сейчас я не потеряю возможность сюда прихать."
    n "Звонил Саша, говорит что он и Дима встретят меня, как только электричка приедет в Яр."

    train_talker "Просёлок. Следующая остановка: Яр."

    scene headphones with Dissolve(1)

    n "Время идет, а вид из окна не изменился."
    n "Зато наушники теряю каждый месяц."

    scene train with Dissolve(1.5)


    n "Прощай цивилизация - привет деревенщина."
    n "Четыре часа поездки прошли незаметно, как будто ехал всего пару остановок."

    scene traindoor with Dissolve(1)


    n "Моя электричка останавливается со страшным свистом тормозов, и сильным потряхиванием всего состава."
    n "Вроде новая электричка, а звучит все те же." #Тормоза повторялись 2 раза -- это не хорошо

    train_talker "Яр. Следующая остановка: Луговая."

    scene station with Dissolve (2)

    n "Никто кроме меня в Яру и не вышел, что на самом деле неудивительно."
    n "Эхом из электрички было слышно:"

    train_talker "Осторожно, двери закрываются."

    n "Она уехала в темноту."
    n "В дали темной лесной гущи было видно два силуэта. Это были Дима и Саша."

    show dimaneutral at left_no_legs
    show sashaneutral at right_no_legs
    with Dissolve (1)
    dima "Здарова, Шкура!"
    n "Дима протянул мне руку. Я её жму."
    n "Пидор блять, он так и не забыл про этот подъёб."

    kolya "Ахахаха, и тебе привет, Ушастик!"
    n "Дима ухмельнулся."
    sasha "Здарова."
    kolya "Привет."
    kolya "А где остальные?"
    dima "У меня щас на даче Таня с Тёмой и Даней."
    kolya "Какой именно Тёма?"
    dima "Кобель."
    kolya "Вы помирились что-ли?"
    dima "Ну, не то, чтобы. Так, нейтрально относимся друг к другу."
    dima "Хе-Хе-Хе"
    sasha "Заебали, пошлите уже."
    kolya "Газ."

    n "Блять, ненавижу это слово, само вырывается изо рта. Надо избавляться."
    n "Мы чуть постояли, поперебрасывались словами, и в итоге отправились в сторону дачи Димы."

    scene les_malo_elok with dissolve 
    pause 1.5
    
    
    show dimaneutral at left_no_legs
    show sashaneutral at right_no_legs
    with dissolve

    n "Мы прошли только половину пути, а ботинки уже набиты снегом."
    n "Но это мне не помешает насладиться зимним Яром."
    n "Заснеженные ёлки, глубокие сугробы, зимний ветерок, идеальный вайб."

    dima "Ну что, Коля, рассказывай, что у тебя нового?"

    n "Из нового только наушники, прошлые я потерял где-то в автобусе."

    kolya "Да ничего на самом деле, чисто сессию закрыл, да свалил сюда, с вами Новый Год отметить."
    dima "М-м-м, понятненько."
    kolya "А шакалы сейчас как поживают?"

    n "Не дай бог с ними пересечься, и это будут худшие каникулы в моей жизни, после лета дветысячи двадцать пятого, конечно."

    sasha "Чирок с армии вернулся, Попик все ещё на СВО, а Цвях где то тут обитает, ещё хуже стал, чем был."
    kolya "Ужас."

    n "Ну вот мы и на месте."

    scene dachaoutside with dissolve
    pause 1.0

    show dimaneutral at left_no_legs
    show sashaneutral at right_no_legs
    with dissolve

    n "Дача Димы, столько воспоминаний об этом месте."
    n "Что тут только не происходило, и Пригожин тут умер, и Янку драли."
    n "Просто ужас."

    dima "Пойдем."

    scene dacha with dissolve
    pause 1.0

    n "О, да. Запах курева сразу ударил мне в нос."
    n "В уши ударила музыка."
    n "Данёк слушает свою новую демку."
    n "Все, кто сидел на даче идут со мной здороваться."

    show kobelevneutral at center_pos
    with dissolve

    kobelev "Привет."
    n "Он подошел, пожал мне руку, приобнял."

    hide kobelevneutral with dissolve

    n "За ним уже стояла Таня."

    show tanyaneutral at center_pos
    with dissolve

    tanya "Привет, Коля!"
    n "Она приобнимает меня и улыбается." #добавить ей улыбку
    
    hide tanyaneutral with dissolve

    n "А за ней Данек."

    show danyaneutral at center_pos
    with dissolve

    danya "Оу щит, мабой, кого я вижу?"

    n "Какие люди."

    kolya "Здарова, биг бой."

    n "Мы оба приулыбнулись."

    kolya "А где все остальные?"
    n "С дивана кричит Тёма."

    kobelev "Вараксин и Очкастый чето ахуели, не захотели идти."
    kolya "М-м-м, ништяк. А Илюха чо?"
    danya "Я ему писал, он говорил что аниме смотрит."
    kolya "Кидалы бля, я приехал а они даже не встречают."

    n "Саня прокричал с кресла."

    sasha "Да ты нахуй не сдался никому."
    n "Комната озарилось хохотом."
    kolya "Да соси, бля."

    scene black with dissolve

    show screen notifi("Прошло 2 часа") 
    pause 1.0
    scene dacha with dissolve
    show danyaneutral at center_pos
    with dissolve

    n "Дане позвонили."
    danya "Ало?"
    danya "Да, бабушка, щас пойду уже."
    danya "Ага, пока."
    n "Прозвучали гудки, и Даня положил трубку."
    danya "Все, давайте барни, мне пора отчаливать домой."

    show tanyaneutral at left_no_legs
    with dissolve

    tanya "Мы пожалуй тоже пойдем домой."

    show kobelevneutral at right_no_legs
    with dissolve

    kobelev "Идём?"

    kolya "Идём."

    n "В итоге все начали собираться, и мы вышли на улицу."

    scene dachaoutside with dissolve
    show danyaneutral at left_no_legs
    with dissolve
    show dimaneutral at right_no_legs
    with dissolve

    danya "Давайте, щеглы, завтра утром ещё потусим."
    n "Все по очереди прощаются с Даньком, пока не наступает моя очередь."
    kolya "Давай бротелло, завтра нанюхачимся."
    danya "Ха-ха-ха, делаем грязюку, бро."
    n "Дима пошёл с Даней, он решил пойти к бабушке."
    kolya "До завтра, Димахер."
    dima "Йееее, давай."
    hide danyaneutral with dissolve
    hide dimaneutral with dissolve
    n "Я жму им руки, и иду к остальным, пока Даня и Дима уходят во тьму."
    show sashaneutral at center_pos
    show tanyaneutral at left_no_legs
    show kobelevneutral at right_no_legs
    with dissolve
    sasha "Ну что, идем?"
    tanya "Пойдем."
    return

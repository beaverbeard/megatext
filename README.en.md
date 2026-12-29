<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/megatext-en-dark.png">
  <img src="assets/megatext-en-light.png" alt="Megatext" width="1280">
</picture>

# Megatext

**A little Voltron-style skill for writing in Russian.**

Bring Megatext whatever you’re working on. It can turn notes into an article, talking points into a speech, or a rough draft into a piece that holds together. You can also ask it to check the facts or give the text a final proofread. Describe the job as you would to an editor.

Megatext writes in plain Russian with a neutral style by default and cuts bureaucratic wording. If you want it to sound like you, include a few samples. When editing a draft, it preserves the style you’ve already established.

[Download the ZIP](https://github.com/beaverbeard/megatext/releases/latest/download/megatext.zip) · [Worked examples](#worked-examples) · [Русский](README.md)

## How Megatext works

![Eight lions with editorial tools combine into Megatext](assets/megatext-assembly.png)

1. **Gets the brief.** It works out who will read the piece, where it will appear, and what the reader should take away. It asks a question only if the answer changes the result.
2. **Works with what you give it.** From notes, it builds a line of thought and writes the piece. In a draft, it looks for gaps between paragraphs, missing examples, or conditions the reader needs to know. For fact-checking alone, it pulls out the claims to verify.
3. **Checks the facts.** It checks disputed figures, dates, and quotes against available sources and flags specific claims it still can’t verify. As it edits, it preserves conditions, caveats, exact quotes, links, and Markdown.
4. **Proofreads.** It cuts AI slop and bureaucratic language. It gets empty introductions to the point and checks whether big conclusions have any support. It fixes errors and, when Python is available, tidies up quotation marks, dashes, and spacing.
5. **Hands back the result.** Usually that’s the finished piece. A fact-check comes back with verdicts and sources. Anything that calls for the author’s judgment is flagged separately.

## Worked examples

These are actual outputs from Codex with Megatext installed, using fictional source material. The full prompts and responses are in Russian.

### 1. Edit a post in the writer’s style

A workshop might reopen on Saturday if an electrician signs off. The draft buries practical details under bureaucratic language. The brief includes style samples and asks the editor to preserve the quote, link, and separate instructions for people with and without a booking.

<details>
<summary>Full prompt and source material</summary>

~~~text
$megatext Отредактируй черновик поста для нашего канала. Сохрани сухой авторский стиль, два понятных сценария для читателя, точную цитату включая два внутренних пробела и адрес Markdown-ссылки. Убери канцелярит и не обещай, что мастерская точно заработает в субботу. Можно переставлять абзацы. Верни только Markdown поста.

Образцы стиля:
«У нас сломался принтер. Сначала мы назвали это переходом на безбумажную работу. Потом всё-таки достали отвёртку».
«В мастерской теперь два чайника. Один кипятит воду, второй показывает характер. Пока пользуемся первым».

Черновик:
## Что с субботой

В рамках плановых мероприятий по возобновлению работы нашей мастерской спешим поделиться важным обновлением. Мы планируем открыть мастерскую в субботу, если электрик в пятницу подпишет акт. Это не просто открытие дверей, это новый этап для нашего сообщества.

Электрику нужна ещё одна проверка щита. Он написал: «Пока  без гарантий». Поэтому в пятницу в 19:00 мы опубликуем решение в канале. После выхода решения отдельно напишем записавшимся.

Тем, кто уже записался, ничего делать сейчас не надо. Если открытие состоится, время их занятий останется прежним. Тем, кто ещё не записался, нужно дождаться пятничного объявления: новые записи откроются только после подтверждения. Подробности — [в памятке](https://example.org/workshop_(spring)?Mode=Open#Schedule).

Мастерская закрыта уже три недели. За это время мы успели перебрать стеллажи и найти три крышки от банок с краской. Ни одна не подошла. Благодарим всех за понимание и поддержку в это непростое время.
~~~

</details>

<details open>
<summary>Megatext’s response</summary>

~~~markdown
## Что с субботой

Планируем открыть мастерскую в субботу, если электрик в пятницу подпишет акт.

Ему нужно ещё раз проверить щит. Про субботу он написал: «Пока  без гарантий».

В пятницу в 19:00 напишем в канале, откроемся ли в субботу. Потом отдельно напишем тем, кто уже записался.

**Уже записались?** Пока ничего делать не надо. Если откроемся, время занятий останется прежним.

**Ещё не записались?** Дождитесь пятничного объявления. Откроем запись, только если подтвердим, что мастерская заработает в субботу.

Подробности — [в памятке](https://example.org/workshop_(spring)?Mode=Open#Schedule).

Мастерская закрыта уже три недели. За это время мы перебрали стеллажи и нашли три крышки от банок с краской. Ни одна не подошла.
~~~

</details>

### 2. Fact-check a report against three documents

A draft mixes up applications and participants, compares attendance across unequal periods, and treats a proposal as an approved plan. Megatext gets a pilot log, an attendance sheet, and meeting minutes, with web access disabled.

<details>
<summary>Full prompt and source material</summary>

~~~text
$megatext Проверь текст для отчёта. Веб не используй. Разбери утверждения по одному, сверь знаменатели, период и то, можно ли из данных сделать вывод о причине. Где можно, предложи проверенную формулировку. Не редактируй сам текст целиком.

Черновик отчёта:
«В апреле мы запустили регистрацию по новой форме во всех филиалах. За месяц её заполнили 120 человек, из них 76% пришли на занятие. Благодаря новой форме посещаемость выросла вдвое. В мае форма заработает ещё в трёх филиалах».

Вложение 1. «Журнал пилота», 30 апреля:
- строка 3: «Тест новой формы: филиалы Северный и Южный. Период с 8 по 28 апреля».
- строка 7: «Получено 120 заявок от 100 уникальных участников; часть людей подавала заявки повторно».
- строка 9: «76 уникальных участников отметились хотя бы на одном занятии».

Вложение 2. «Посещаемость», 30 апреля:
- строка 4: «С 1 по 7 апреля занятия посетили 38 уникальных участников».
- строка 5: «С 8 по 28 апреля занятия посетили 76 уникальных участников. Периоды разной длины; сравнение не рассчитано».

Вложение 3. «Протокол встречи», 29 апреля:
- пункт 2: «В мае рассмотрим возможность подключить ещё три филиала. Решение не принято».
~~~

</details>

*An editorial review clarified the opening summary about the 76% figure.*

<details>
<summary>Megatext’s response</summary>

Журнал подтверждает, что на занятиях отметились 76 человек. Чтобы назвать это 76% подавших заявки, нужно сверить, входят ли эти люди в группу из 100 заявителей. Двукратный рост посещаемости и его связь с новой формой не подтверждены.

1. **«В апреле мы запустили регистрацию по новой форме во всех филиалах» — подтверждено частично.** В апреле форму тестировали в двух филиалах. О запуске во всех филиалах данных нет. В «Журнале пилота», строка 3, указано «Тест новой формы: филиалы Северный и Южный. Период с 8 по 28 апреля».

   Формулировка для отчёта — «С 8 по 28 апреля мы тестировали новую форму регистрации в филиалах „Северный“ и „Южный“».

2. **«За месяц её заполнили 120 человек» — опровергнуто.** Пилот длился 21 день. Число 120 относится к заявкам, а число 100 — к людям. В «Журнале пилота», строка 7, указано «Получено 120 заявок от 100 уникальных участников; часть людей подавала заявки повторно».

   Формулировка для отчёта — «За время пилота 100 уникальных участников подали 120 заявок».

3. **«Из них 76% пришли на занятие» — требует уточнения.** В «Журнале пилота», строка 9, сказано «76 уникальных участников отметились хотя бы на одном занятии». Расчёт 76 ÷ 100 = 76% верен, если все 76 посетителей входят в число 100 подавших заявки. В журнале эта связь прямо не указана. Делить 76 человек на 120 заявок для расчёта доли участников нельзя.

   Пока состав группы не сверили, можно написать «За время пилота 76 уникальных участников посетили хотя бы одно занятие».

4. **«Посещаемость выросла вдвое» — не подтверждено.** В документе «Посещаемость», строки 4–5, указаны 38 уникальных посетителей за 7 дней и 76 за 21 день. Во втором периоде уникальных посетителей действительно вдвое больше, но сам период втрое длиннее. В документе сказано «Периоды разной длины; сравнение не рассчитано».

   Формулировка для отчёта — «С 1 по 7 апреля занятия посетили 38 уникальных участников, а с 8 по 28 апреля — 76».

5. **«Благодаря новой форме» — причинная связь не подтверждена.** Даже если сравнить периоды одинаковой длины, из двух итоговых чисел нельзя установить, что изменение вызвала форма. Во вложениях нет данных о числе занятий и о посещаемости в сопоставимых филиалах, где форму не меняли. Причину в отчёте лучше опустить.

6. **«В мае форма заработает ещё в трёх филиалах» — не подтверждено.** В «Протоколе встречи», пункт 2, зафиксировано «В мае рассмотрим возможность подключить ещё три филиала. Решение не принято».

   Формулировка для отчёта — «В мае мы рассмотрим возможность подключить ещё три филиала».

</details>

### 3. Article from scattered notes

A team lead wants to move some weekly meetings to written updates. The notes describe a seven-person team, a sample update, and when a meeting still makes sense. The brief asks for an article with a practical plan for week one.

<details>
<summary>Full prompt and source material</summary>

~~~text
$megatext Напиши статью на русском для руководителей небольших команд о том, как понять, что еженедельный статус лучше собирать письменно. Примерно 220–280 слов, заголовок, 2–3 смысловых блока. Нейтральный стиль, без рекламной интонации. Покажи, что делать на первой неделе и когда всё-таки нужна встреча. Не выдумывай исследования, личный опыт и результаты эксперимента. Верни только статью.

Заметки:
- У команды из семи человек еженедельный созвон на 45 минут. Обычно первые 30 минут участники по очереди пересказывают задачи из общего трекера. В последние 15 минут всплывают вопросы, по которым нужно решение двух или трёх человек. Это пример из брифа, а не измерение для всех команд.
- Предложение: один письменный статус в понедельник до 12:00. Три строки: что изменилось с прошлой недели, где застряли, чьё решение нужно. Если вопросов нет, созвон можно отменить.
- Пример записи: «Поставщик перенёс поставку на пятницу. На четверг материалов не хватит. Олег, реши до 15:00, переносим ли съёмку». В примере вопрос адресован конкретному человеку.
- Письменный формат не заменяет разговор при конфликте, споре о приоритетах или когда без встречных вопросов проблему не разобрать. Тогда созвать только тех, кто принимает решение, и заранее назвать вопрос.
- Проверка через две недели: сколько вопросов осталось без владельца и сколько решений приходится искать по переписке. Если стало сложнее находить решения, поправить формат или вернуть обсуждение. Измерений пока нет.
~~~

</details>

<details>
<summary>Megatext’s response</summary>

#### Когда еженедельный статус лучше собирать письменно

Если на созвоне участники обычно пересказывают то, что коллеги уже могут прочитать в трекере, попробуйте собирать статус письменно. Чтобы понять, нужен ли при этом общий созвон, посмотрите, кто участвует в обсуждении вопросов, которые возникают по ходу встречи.

Допустим, команда из семи человек созванивается каждую неделю на 45 минут. Первые 30 минут участники по очереди рассказывают о своих задачах из общего трекера. В последние 15 минут возникают вопросы, по которым решение должны принять два или три человека. В такой команде можно заранее собрать вопросы и пригласить на обсуждение только тех, кто принимает решение.

##### Что сделать на первой неделе

Договоритесь, что в понедельник до 12:00 каждый участник оставит в общем документе один статус из трёх строк. В первой строке пусть укажет, что изменилось с прошлой недели, во второй — где застрял, в третьей — чьё решение нужно и к какому сроку.

Например, запись может выглядеть так.

«Поставщик перенёс поставку на пятницу. На четверг материалов не хватит. Олег, реши до 15:00, переносим ли съёмку».

В полдень просмотрите записи. Если вопросов нет, отмените созвон. Если на вопрос можно ответить письменно, попросите ответственного записать решение рядом с вопросом.

##### Когда нужна встреча

Соберите тех, кто принимает решение, если в команде возник конфликт, участники спорят о приоритетах или без встречных вопросов трудно разобраться в проблеме. Заранее укажите в приглашении, какой вопрос предстоит решить.

Через две недели подсчитайте, сколько вопросов осталось без ответственного и сколько решений пришлось искать в переписке. Если решения стало сложнее находить, договоритесь, где их записывать, или верните обсуждение на еженедельный созвон.

</details>

### 4. An opening for a talk from bullet points

A library is piloting phone renewals at one branch. The brief asks for a spoken opening that explains why the trial exists, who can renew, and what information staff need.

<details>
<summary>Full prompt and source material</summary>

~~~text
$megatext Подготовь вступление к пятиминутному выступлению для сотрудников библиотеки. Само вступление на 180–230 слов, чтобы его можно было прочитать вслух. Тема — продление книг по телефону. От лица команды, нейтрально и разговорно, без вымышленного случая с посетителем. Сначала объясни, зачем это делаем, дальше покажи правила на одном наглядном гипотетическом примере, в конце подведи к демонстрации. Верни только текст для выступления.

Тезисы:
- Читателям, которые не пользуются личным кабинетом, трудно продлевать книгу без поездки в библиотеку.
- Пробуем продление по телефону в одном филиале, на Садовой. Первый месяц с 4 мая. По будням с 11:00 до 17:00.
- Продлить можно один раз на 14 дней, только если срок ещё не истёк и на книгу нет очереди. Номер читательского билета нужно назвать сотруднику. Никаких паспортных данных по телефону.
- Если срок истёк или книга уже забронирована, по телефону продлить её не получится. Тогда сотрудник объяснит дальнейшие действия.
- Другие филиалы в пилот не входят. Через месяц команда решит, расширять ли процесс. О результатах пока ничего не известно.
- После вступления на встрече покажем, где проверить очередь в каталоге и какой датой подтвердить новый срок.
~~~

</details>

*An editorial review clarified what staff need to check when renewing a book.*

<details>
<summary>Megatext’s response</summary>

Коллеги, если читатель не пользуется личным кабинетом, ему бывает трудно продлить книгу, не приезжая в библиотеку. Мы хотим, чтобы он мог позвонить нам и попросить ещё две недели на чтение.

С 4 мая мы месяц будем пробовать продлевать книги по телефону в филиале на Садовой. Принимать звонки будем по будням с одиннадцати утра до пяти вечера. Другие филиалы в этом пробном запуске не участвуют. Пока рано говорить о результатах. Через месяц мы решим, стоит ли подключать другие филиалы.

Давайте разберём на одном примере, что нужно проверить во время звонка. Допустим, книгу нужно вернуть 20 мая, а читатель звонит 18 мая и просит продлить срок. Сначала попросим назвать номер читательского билета. Паспортные данные по телефону мы не спрашиваем.

Срок возврата ещё не истёк. Теперь проверим, доступно ли этому читателю продление, и посмотрим, есть ли очередь на книгу. Если продление доступно и очереди нет, дадим ещё 14 дней. Продлить книгу можно только один раз.

А если книгу уже забронировали или срок возврата истёк, по телефону продлить её не получится. В таком случае мы объясним читателю, что делать дальше.

Теперь откроем каталог и покажем, где проверить очередь на книгу и какую дату назвать читателю, чтобы подтвердить новый срок возврата.

</details>

## Install in Codex

1. Extract the [ZIP](https://github.com/beaverbeard/megatext/releases/latest/download/megatext.zip) into your project’s `.agents/skills/` directory. The resulting path should be `.agents/skills/megatext/SKILL.md`.
2. Start a new Codex session in that project. Begin your request with `$megatext` or select Megatext from the skill list.

The package is self-contained. Python 3 enables automatic typography and local comparison of drafts. [Sources and licenses](megatext/licenses/sources.json)

## Build and test

~~~sh
python3 -B build.py
python3 -B -m unittest discover -s tests -v
~~~

## For professional writers and editors

[![The family of eight editorial skills for writing in Russian](assets/editorial-family-en.png)](https://github.com/beaverbeard/redkollegiya)

We make a family of eight editorial skills for Russian. If you write a regular column, you can build a style profile from published work and include it with each brief. If an article has already been edited, you can run a standalone fact-check, then proofread and typeset once the edits are approved.

- **Find the angle and draft.** One skill builds a style profile from your samples. Another uses that profile, the brief, and your material to choose an angle and write a draft. [Author style](https://github.com/beaverbeard/vinogradov) · [Drafting](https://github.com/beaverbeard/bakhtin)
- **Edit and verify.** Developmental editing checks structure and logic. The fact-checker breaks the text into claims and shows the evidence for each. A separate pass spots formulaic writing and checks for changes in meaning after edits. [Editing](https://github.com/beaverbeard/chukovsky) · [Fact-checking](https://github.com/beaverbeard/agranovsky) · [AI slop check](https://github.com/beaverbeard/slopotron)
- **Prepare for publication.** The proofreader fixes language errors. The typography skill tidies up quotation marks, dashes, and spacing. [Proofreading](https://github.com/beaverbeard/rozental) · [Typography](https://github.com/beaverbeard/milchin)

You can install individual skills or run them together through Redkollegiya. It selects the passes each job needs and flags decisions that call for an editor’s judgment. [Redkollegiya and installation guide](https://github.com/beaverbeard/redkollegiya)

### The riidaktor newsletter

In *рИИдактор*, we write in Russian about working with AI in an editorial team. We cover how to give an agent a clear brief, help it pick up a writer’s style, and catch a fact it made up. Try the techniques on a draft you’re already working on. [Subscribe to the newsletter →](https://redaktozavr.ru/rAIdactor?utm_source=skills)

## License

The project is licensed under the [MIT License](LICENSE). The licenses and attributions for bundled components remain in [megatext/licenses/](megatext/licenses/).

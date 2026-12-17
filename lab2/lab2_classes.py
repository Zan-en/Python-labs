class Disciplina:
    def __init__(self, nazvanie, kafedra, kurs=1, semestr=1):
        self.nazvanie = nazvanie
        self.kafedra = kafedra
        self.kurs = kurs
        self.semestr = semestr
        self.specialnosti = set()


class Kafedra:
    def __init__(self, nazvanie, opisanie=""):
        self.nazvanie = nazvanie
        self.opisanie = opisanie
        self.discipliny = {}

    def chitaet_li(self, nazvanie, spec):
        n = norm(nazvanie)
        for d_nazv, d in self.discipliny.items():
            if norm(d_nazv) == n and spec in d.specialnosti:
                return True
        return False


class Student:
    def __init__(self, id_, fio, spec, semestr=1):
        self.id = str(id_)
        self.fio = fio
        self.spec = spec
        self.semestr = semestr
        self.status = "учится"
        self.profil = None
        self.kafedra = None
        self.ball_konkursa = None
        self.zapisan = {}
        self.ocenki = {}
        self.fayli_vedomostey = []

    @property
    def kurs(self):
        return (self.semestr + 1) // 2

    @property
    def semestr_v_kurse(self):
        return 1 if self.semestr % 2 == 1 else 2

    def srednii_ball(self):
        vse = [b for sem in self.ocenki.values() for b in sem.values() if b is not None]
        return round(sum(vse) / len(vse), 2) if vse else 0


FAIL_VEDOMOSTI = "vedomosti.txt"
FAIL_VEDOMOSTI_DISC = "vedomosti_discipliny.txt"
RAZDELITEL = "\n=====\n"
MIN_BALL = 4
MAX_BALL = 10

KAF_MAT = "Кафедра высшей математики и математической физики"
KAF_FIZ = "Кафедра физики и аэрокосмических технологий"
KAF_KIS = "Кафедра информатики и компьютерных систем"
KAF_INTSIS = "Кафедра интеллектуальных систем"
KAF_SACM = "Кафедра системного анализа и компьютерного моделирования"
KAF_KIBIT = "Кафедра кибербезопасности и информационных технологий"
KAF_KRO = "Кафедра квантовой радиофизики и оптоэлектроники"
KAF_RDMT = "Кафедра радиофизики и цифровых медиа технологий"
KAF_FENT = "Кафедра физической электроники и нанотехнологий"
KAF_DRUG = "Другой факультет"


def norm(tekst):
    return " ".join(tekst.lower().replace("ё", "е").replace('"', "").replace("«", "").replace("»", "").split())


SPECIALNOSTI = {
    "РФ": ("Радиофизика и информационные технологии", ["радиофизика", "рфиит", "рф"]),
    "ПИ": ("Прикладная информатика", ["прикладная информатика", "пи"]),
    "КБ": ("Кибербезопасность", ["кибер безопасность", "кибербезопасность", "кб"]),
    "ИнтЭЛ": ("Интеллектуальная электроника", ["иэ", "интэл", "интеллектуальная электроника"]),
}

PROFILI = {
    "Аэрокосмические технологии": ("РФ", KAF_FIZ, 24, ["аэро"]),
    "Радиофизика и цифровые технологии": ("РФ", KAF_RDMT, 23, ["рцт"]),
    "Интеллектуальные и киберфизические системы": ("ПИ", KAF_INTSIS, 27, ["икс"]),
    "Анализ больших данных и биоинформатика": ("ПИ", KAF_SACM, 27, ["абдиб", "биоинформатика"]),
    "Безопасность компьютерных технологий и систем": ("КБ", KAF_KIBIT, 26, ["бктс"]),
    "Киберустойчивость и безопасность киберфизических систем": ("КБ", KAF_KIBIT, 30, ["куб", "кубкфс"]),
    "Цифровые интеллектуальные системы": ("ИнтЭЛ", KAF_KIS, 30, ["цис"]),
}

KAFEDRY_INFO = {
    KAF_MAT: "Высшая математика, линейная алгебра, дифференциальные уравнения и уравнения математической физики",
    KAF_FIZ: "Общая физика (механика, электричество и магнетизм, оптика, квантовая физика), термодинамика и статфизика, ГИС",
    KAF_KIS: "Программирование на C++, численные методы, архитектура компьютеров, компьютерные измерительные и аэрокосмические системы",
    KAF_INTSIS: "Алгоритмы и структуры данных, искусственный интеллект и машинное обучение, мультиагентные системы, электроника и схемотехника",
    KAF_SACM: "Теория вероятностей и математическая статистика, базы данных, интеллектуальный анализ данных, анализ больших данных",
    KAF_KIBIT: "Основы кибербезопасности, криптография и защита информации, сети и ОС, технологии программирования и Java",
    KAF_KRO: "Квантовая радиофизика и оптоэлектроника, оптико-физические измерения и фотоника",
    KAF_RDMT: "Радиофизика, статистическая радиофизика и теория информации, прикладная электродинамика, цифровые медиатехнологии",
    KAF_FENT: "Физическая электроника, физика полупроводников и нанотехнологии",
    KAF_DRUG: "Общеуниверситетская кафедра / другой факультет",
}

DISCIPLINY_PO_KURSAM = {
    1: {
        1: {
            "РФ": [("Математический анализ", KAF_MAT), ("Механика", KAF_FIZ)],
            "ПИ": [("Математический анализ", KAF_MAT), ("Механика", KAF_FIZ)],
            "КБ": [("Математический анализ", KAF_MAT), ("Механика", KAF_FIZ)],
            "ИнтЭЛ": [("Математический анализ", KAF_MAT), ("Механика", KAF_FIZ)],
        },
        2: {
            "РФ": [("Электричество и магнетизм", KAF_FIZ), ("Программирование на C++", KAF_KIS)],
            "ПИ": [("Аналитическая геометрия и линейная алгебра", KAF_MAT), ("Программирование на C++", KAF_KIS)],
            "КБ": [("Алгоритмы и структуры данных", KAF_INTSIS), ("Программирование на C++", KAF_KIS)],
            "ИнтЭЛ": [("Электричество и магнетизм", KAF_FIZ), ("Программирование на C++", KAF_KIS)],
        },
    },
    2: {
        1: {
            "РФ": [("Оптика", KAF_FIZ), ("Теория вероятностей и математическая статистика", KAF_SACM)],
            "ПИ": [("Численные методы", KAF_KIS), ("Теория вероятностей и математическая статистика", KAF_SACM)],
            "КБ": [("Дифференциальные уравнения", KAF_MAT), ("Базы данных", KAF_SACM)],
            "ИнтЭЛ": [("Дифференциальные уравнения", KAF_MAT), ("Оптика", KAF_FIZ)],
        },
        2: {
            "РФ": [("Физическая электроника", KAF_FENT), ("Базы данных", KAF_SACM)],
            "ПИ": [("Архитектура компьютеров", KAF_KIS), ("Искусственный интеллект и методы машинного обучения", KAF_INTSIS)],
            "КБ": [("Квантовая физика", KAF_FIZ), ("Программирование на Java", KAF_KIBIT)],
            "ИнтЭЛ": [("Архитектура компьютеров", KAF_KIS), ("Физическая электроника", KAF_FENT)],
        },
    },
    3: {
        1: {
            "РФ": [("Термодинамика и статистическая физика", KAF_FIZ)],
            "ПИ": [("Операционные системы", KAF_KIBIT)],
            "КБ": [("Основы кибербезопасности", KAF_KIBIT)],
            "ИнтЭЛ": [("Операционные системы", KAF_KIBIT)],
        },
        2: {
            "РФ": [("Статистическая радиофизика и теория информации", KAF_RDMT)],
            "ПИ": [("Интеллектуальный анализ данных", KAF_SACM)],
            "КБ": [("Прикладная электродинамика", KAF_RDMT)],
            "ИнтЭЛ": [("Цифровая обработка сигналов", KAF_KIS)],
        },
    },
    4: {
        1: {
            "РФ": [("Квантовая радиофизика и оптоэлектроника", KAF_KRO)],
            "ПИ": [("Анализ больших данных", KAF_SACM)],
            "КБ": [("Криптографический инжиниринг", KAF_KIBIT)],
            "ИнтЭЛ": [("Квантовая радиофизика и оптоэлектроника", KAF_KRO)],
        },
        2: {
            "РФ": [("Геоинформационные системы и технологии", KAF_FIZ)],
            "ПИ": [("Мультиагентные системы", KAF_INTSIS)],
            "КБ": [("Распределённые вычислительные системы и облачные технологии", KAF_KIBIT)],
            "ИнтЭЛ": [("Распределённые вычислительные системы и облачные технологии", KAF_KIBIT)],
        },
    },
}


class FakultetRFKT:
    def __init__(self, nazv="РФиКТ БГУ"):
        self.nazv = nazv
        self.studenty = []
        self.kafedry = {}
        self.discipliny = []
        for nazv_kaf, opis in KAFEDRY_INFO.items():
            self.kafedry[nazv_kaf] = Kafedra(nazv_kaf, opis)
        for kurs, semestry in DISCIPLINY_PO_KURSAM.items():
            for semestr, spec_dict in semestry.items():
                for spec_kod, sp_disc in spec_dict.items():
                    for nazv_disc, nazv_kaf in sp_disc:
                        if nazv_kaf not in self.kafedry:
                            self.kafedry[nazv_kaf] = Kafedra(nazv_kaf)
                        d = self._disc(nazv_disc, nazv_kaf, kurs, semestr)
                        self.kafedry[nazv_kaf].discipliny[d.nazvanie] = d
                        d.specialnosti.add(spec_kod)

    def _disc(self, nazv_disc, nazv_kaf, kurs=1, semestr=1):
        for d in self.discipliny:
            if norm(d.nazvanie) == norm(nazv_disc) and norm(d.kafedra) == norm(nazv_kaf) and d.kurs == kurs and d.semestr == semestr:
                return d
        d = Disciplina(nazv_disc, nazv_kaf, kurs, semestr)
        self.discipliny.append(d)
        return d

    def _spec(self, spec_vvod):
        n = norm(spec_vvod)
        for kod, (polnoe, sinonimy) in SPECIALNOSTI.items():
            if n == norm(kod) or n == norm(polnoe) or n in [norm(s) for s in sinonimy]:
                return kod
        return None

    def _stud(self, id_stud):
        return next((s for s in self.studenty if s.id == str(id_stud)), None)

    def _disc_stud(self, stud, nazv_disc):
        return next((d for d in stud.zapisan if norm(d.nazvanie) == norm(nazv_disc)), None)

    def _sem_discipliny(self, spec_kod, kurs, semestr):
        sp = DISCIPLINY_PO_KURSAM.get(kurs, {}).get(semestr, {}).get(spec_kod, [])
        return [self._disc(nd, nk, kurs, semestr) for nd, nk in sp]

    def _ubrat_iz_faila(self, filename, stud):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                bloki = f.read().split(RAZDELITEL)
        except FileNotFoundError:
            return
        ost = [b.strip() for b in bloki if b.strip() and f"ID: {stud.id}\n" not in b and f"Студент: {stud.fio}\n" not in b]
        with open(filename, "w", encoding="utf-8") as f:
            f.write((RAZDELITEL.join(ost) + RAZDELITEL) if ost else "")

    def zachislit(self, id_stud, fio, spec_vvod, kurs=1, semestr=1):
        spec_kod = self._spec(spec_vvod)
        if not spec_kod:
            raise ValueError(f"Специальность '{spec_vvod}' не найдена")
        if not (1 <= kurs <= 4 and 1 <= semestr <= 2):
            raise ValueError("Курс должен быть 1-4, семестр 1-2")
        if self._stud(id_stud):
            raise ValueError(f"Студент с ID {id_stud} уже существует")
        obshiy_sem = (kurs - 1) * 2 + semestr
        stud = Student(id_stud, fio, spec_kod, obshiy_sem)
        for k, semestry in DISCIPLINY_PO_KURSAM.items():
            for s, spec_dict in semestry.items():
                d_sem = (k - 1) * 2 + s
                if d_sem < obshiy_sem:
                    for nd, nk in spec_dict.get(spec_kod, []):
                        d = self._disc(nd, nk, k, s)
                        stud.ocenki.setdefault(d_sem, {})[d.nazvanie] = MIN_BALL
        for d in self._sem_discipliny(spec_kod, kurs, semestr):
            stud.zapisan[d] = None
            stud.ocenki.setdefault(obshiy_sem, {})[d.nazvanie] = None
        self.studenty.append(stud)
        return stud

    def otchislit(self, id_stud):
        stud = self._stud(id_stud)
        if not stud:
            raise LookupError("Студент не найден")
        for fname in set(stud.fayli_vedomostey) | {FAIL_VEDOMOSTI}:
            self._ubrat_iz_faila(fname, stud)
        stud.status = "отчислен"
        self.studenty.remove(stud)
        return stud

    def dobavit_na_disciplinu(self, id_stud, nazv_disc):
        stud = self._stud(id_stud)
        if not stud:
            raise LookupError("Студент не найден")
        n = norm(nazv_disc)
        podh = [d for d in self.discipliny if norm(d.nazvanie) == n and stud.spec in d.specialnosti]
        if not podh:
            raise ValueError("Дисциплина не найдена для специальности студента")
        disc = next((d for d in podh if d.kurs == stud.kurs and d.semestr == stud.semestr_v_kurse), None)
        if not disc:
            raise ValueError(f"Дисциплина не относится к {stud.kurs} курсу, {stud.semestr_v_kurse} семестру ({stud.spec})")
        kaf = self.kafedry.get(disc.kafedra)
        if not kaf or not kaf.chitaet_li(disc.nazvanie, stud.spec):
            raise ValueError("Кафедра не читает эту дисциплину для специальности студента")
        if disc in stud.zapisan:
            raise ValueError("Студент уже записан на эту дисциплину")
        stud.zapisan[disc] = None
        stud.ocenki.setdefault(stud.semestr, {})[disc.nazvanie] = None
        return disc

    def ubrat_s_discipliny(self, id_stud, nazv_disc):
        stud = self._stud(id_stud)
        if not stud:
            raise LookupError("Студент не найден")
        disc = self._disc_stud(stud, nazv_disc)
        if not disc:
            raise ValueError("Студент не записан на эту дисциплину")
        del stud.zapisan[disc]
        stud.ocenki.get(stud.semestr, {}).pop(disc.nazvanie, None)
        return disc

    def postavit_ocenku(self, id_stud, nazv_disc, ocenka):
        stud = self._stud(id_stud)
        if not stud:
            raise LookupError("Студент не найден")
        if isinstance(ocenka, bool) or not isinstance(ocenka, int) or not (MIN_BALL <= ocenka <= MAX_BALL):
            raise ValueError(f"Оценка должна быть целым числом от {MIN_BALL} до {MAX_BALL}")
        disc = self._disc_stud(stud, nazv_disc)
        if not disc:
            raise ValueError("Студент не записан на эту дисциплину")
        stud.zapisan[disc] = ocenka
        stud.ocenki.setdefault(stud.semestr, {})[disc.nazvanie] = ocenka
        return disc

    def perevesti(self, id_stud):
        stud = self._stud(id_stud)
        if not stud:
            raise LookupError("Студент не найден")
        if not stud.zapisan:
            raise ValueError("У студента нет дисциплин")
        for d, ball in stud.zapisan.items():
            if ball is None or ball < MIN_BALL:
                raise ValueError(f"Не сдана дисциплина '{d.nazvanie}'")
        if stud.kurs == 4 and stud.semestr_v_kurse == 2:
            stud.status = "закончил"
            stud.zapisan = {}
            return None
        stud.semestr += 1
        stud.zapisan = {}
        novye = self._sem_discipliny(stud.spec, stud.kurs, stud.semestr_v_kurse)
        for d in novye:
            stud.zapisan[d] = None
            stud.ocenki.setdefault(stud.semestr, {})[d.nazvanie] = None
        return novye

    def vedomost_studenta(self, id_stud, filename=FAIL_VEDOMOSTI):
        stud = self._stud(id_stud)
        if not stud:
            raise LookupError("Студент не найден")
        spec_poln = SPECIALNOSTI[stud.spec][0]
        lines = [
            f"Студент: {stud.fio}",
            f"ID: {stud.id}",
            f"Специальность: {spec_poln} ({stud.spec})",
            f"Курс: {stud.kurs}, Семестр: {stud.semestr_v_kurse}",
            "Дисциплины:",
        ]
        pokazano = set()
        for d, ball in stud.zapisan.items():
            b_str = str(ball) if ball is not None else "нет"
            lines.append(f"  {d.nazvanie} ({d.kafedra}): {b_str}")
            pokazano.add(d.nazvanie)
        for sem_num, d_map in sorted(stud.ocenki.items()):
            for nazv_d, ball in d_map.items():
                if nazv_d in pokazano:
                    continue
                d_obj = next((x for x in self.discipliny if x.nazvanie == nazv_d), None)
                kaf = d_obj.kafedra if d_obj else KAF_DRUG
                b_str = str(ball) if ball is not None else "нет"
                lines.append(f"  {nazv_d} ({kaf}): {b_str}")
                pokazano.add(nazv_d)
        lines.append(f"Средний балл: {stud.srednii_ball()}")
        self._ubrat_iz_faila(filename, stud)
        with open(filename, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + RAZDELITEL)
        if filename not in stud.fayli_vedomostey:
            stud.fayli_vedomostey.append(filename)
        return filename

    def vedomost_discipliny(self, nazv_disc, filename=FAIL_VEDOMOSTI_DISC):
        n = norm(nazv_disc)
        podh = [d for d in self.discipliny if norm(d.nazvanie) == n]
        if not podh:
            raise ValueError("Дисциплина не найдена")
        kafedry = list(dict.fromkeys(d.kafedra for d in podh))
        bally = []
        sp_stud = []
        for s in self.studenty:
            ball = None
            est = False
            for d, b in s.zapisan.items():
                if norm(d.nazvanie) == n:
                    est = True
                    ball = b
            if not est:
                for d_map in s.ocenki.values():
                    for d_n, b in d_map.items():
                        if norm(d_n) == n:
                            est = True
                            ball = b
            if est:
                b_str = str(ball) if ball is not None else "нет"
                sp_stud.append(f"  {s.fio} (ID: {s.id}, {s.spec}): {b_str}")
                if ball is not None:
                    bally.append(ball)
        sr = round(sum(bally) / len(bally), 2) if bally else 0
        lines = [
            f"Дисциплина: {podh[0].nazvanie}",
            f"Кафедра: {', '.join(kafedry)}",
            f"Средний балл: {sr}",
            "Студенты:",
        ] + (sp_stud if sp_stud else ["  нет"])
        with open(filename, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + RAZDELITEL)
        return filename


def pokazat_disc_studenta(st):
    if not st.zapisan:
        print("Дисциплины студента: нет")
        return
    print("Дисциплины студента:")
    for d, b in st.zapisan.items():
        print(f"  - {d.nazvanie}: {b if b is not None else 'не сдана'}")


fac = FakultetRFKT()

while True:
    print("\nМЕНЮ УПРАВЛЕНИЯ ФАКУЛЬТЕТОМ")
    print("1. Зачислить студента")
    print("2. Отчислить студента")
    print("3. Добавить студента на дисциплину")
    print("4. Удалить студента с дисциплины")
    print("5. Выставить оценку")
    print("6. Перевести на следующий семестр")
    print("7. Сохранить ведомость по студенту в файл")
    print("8. Сохранить ведомость по дисциплине в файл")
    print("0. Выход")

    choice = input("Выбор: ").strip()

    if choice == "0":
        break
    try:
        if choice == "1":
            id_stud = input("ID студента: ").strip()
            fio = input("ФИО: ").strip()
            spec = input("Специальность (РФ, ПИ, КБ, ИнтЭЛ): ").strip()
            kurs = int(input("Курс (1-4): ").strip())
            semestr = int(input("Семестр (1-2): ").strip())
            s = fac.zachislit(id_stud, fio, spec, kurs, semestr)
            print(f"Студент {s.fio} зачислен на {s.kurs} курс, {s.semestr_v_kurse} семестр, специальность {s.spec}")
        elif choice == "2":
            id_stud = input("ID студента: ").strip()
            s = fac.otchislit(id_stud)
            print(f"Студент {s.fio} отчислен")
        elif choice == "3":
            id_stud = input("ID студента: ").strip()
            st = fac._stud(id_stud)
            if not st:
                raise LookupError("Студент не найден")
            pokazat_disc_studenta(st)
            nazv_disc = input("Название дисциплины: ").strip()
            d = fac.dobavit_na_disciplinu(id_stud, nazv_disc)
            print(f"Студент добавлен на дисциплину {d.nazvanie}")
        elif choice == "4":
            id_stud = input("ID студента: ").strip()
            st = fac._stud(id_stud)
            if not st:
                raise LookupError("Студент не найден")
            pokazat_disc_studenta(st)
            nazv_disc = input("Название дисциплины: ").strip()
            d = fac.ubrat_s_discipliny(id_stud, nazv_disc)
            print(f"Студент удален с дисциплины {d.nazvanie}")
        elif choice == "5":
            id_stud = input("ID студента: ").strip()
            st = fac._stud(id_stud)
            if not st:
                raise LookupError("Студент не найден")
            pokazat_disc_studenta(st)
            nazv_disc = input("Название дисциплины: ").strip()
            ocenka = int(input("Оценка (4-10): ").strip())
            fac.postavit_ocenku(id_stud, nazv_disc, ocenka)
            print(f"Оценка {ocenka} выставлена")
        elif choice == "6":
            id_stud = input("ID студента: ").strip()
            fac.perevesti(id_stud)
            st = fac._stud(id_stud)
            if st:
                print(f"Студент {st.fio} переведен на {st.kurs} курс, {st.semestr_v_kurse} семестр")
            else:
                print("Студент завершил обучение")
        elif choice == "7":
            id_stud = input("ID студента: ").strip()
            filename = input(f"Имя файла ({FAIL_VEDOMOSTI}): ").strip() or FAIL_VEDOMOSTI
            fac.vedomost_studenta(id_stud, filename)
            print(f"Ведомость сохранена в {filename}")
        elif choice == "8":
            nazv_disc = input("Название дисциплины: ").strip()
            filename = input(f"Имя файла ({FAIL_VEDOMOSTI_DISC}): ").strip() or FAIL_VEDOMOSTI_DISC
            fac.vedomost_discipliny(nazv_disc, filename)
            print(f"Ведомость сохранена в {filename}")
        else:
            print("Неверный выбор, попробуйте снова.")
    except (ValueError, LookupError) as e:
        print("Ошибка:", e)
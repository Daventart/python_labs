from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa) -> dict:
    """Собирает запись о студенте, проверяя каждое поле.

    Принимает ФИО, дату рождения (YYYY-MM-DD), группу и средний балл.
    При неверных данных вызывает ValueError с понятным сообщением.
    Возвращает запись в виде словаря с ключами STUDENT_FIELDS
    """
    # Валидация ФИО
    if not isinstance(fio, str):
        raise ValueError(f"FIO должно быть строкой, получено {type(fio).__name__}")
    fio = fio.strip()
    if not fio:
        raise ValueError("Поле FIO пустое")

    # Валидация даты рождения
    if not isinstance(birthdate, str):
        raise ValueError(
            f"BIRTHDATE должно быть строкой 'YYYY-MM-DD', получено {type(birthdate).__name__}"
        )
    birthdate = birthdate.strip()
    try:
        birth = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError(f"Неверная дата '{birthdate}'. Ожидается существующая дата 'YYYY-MM-DD'")
    if birth.isoformat() != birthdate:
        raise ValueError(f"BIRTHDATE должна быть строго в формате 'YYYY-MM-DD', получено '{birthdate}'")
    if birth > date.today():
        raise ValueError("Дата рождения не может быть в будущем")
    # Валидация группы
    if not isinstance(group, str):
        raise ValueError(f"GROUP должно быть строкой, получено {type(group).__name__}")
    group = group.strip()
    if not group:
        raise ValueError("Поле GROUP пустое")

    # Валидация GPA
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError(f"GPA должно быть int или float, получено {type(gpa).__name__}")
    gpa = float(gpa)
    if not 0 <= gpa <= 5:
        raise ValueError(f"GPA должно быть в диапазоне от 0 до 5, получено {gpa}")

    return {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}


def validate_student(rec) -> None:
    """Проверяет готовую запись: набор ключей и значения полей.

    Ничего не возвращает и не меняет запись. При ошибке вызывает ValueError.
    """
    if not isinstance(rec, dict):
        raise ValueError(f"Запись должна быть словарём, получено {type(rec).__name__}")

    got = set(rec)
    need = set(STUDENT_FIELDS)
    if got != need:
        raise ValueError(
            f"Неверный набор полей. Пропущены: {sorted(need - got)}. Лишние: {sorted(got - need)}"
        )

    # Значения проверяем тем же кодом, что и в конструкторе
    make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])


def student_age(rec, today=None) -> int:
    """Возвращает количество полных лет студента на дату today (по умолчанию сегодня)."""
    if today is None:
        today = date.today()
    if type(today) is not date:
        raise ValueError(f"today должен быть датой datetime.date, получено {type(today).__name__}")
    birth = date.fromisoformat(rec["birthdate"])
    if birth > today:
        raise ValueError("Дата рождения не может быть позже даты расчёта")

    had_birthday = (today.month, today.day) >= (birth.month, birth.day)
    return today.year - birth.year - (0 if had_birthday else 1)


def format_student(rec) -> str:
    """Формирует строку вида: Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    parts = rec["fio"].split()
    initials = "".join(p[0].upper() + "." for p in parts[1:])
    name = f"{parts[0]} {initials}".strip()

    return f"{name} ({rec['group']}), {student_age(rec)} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec) -> dict:
    """Проверяет запись и возвращает её копию (не тот же самый объект)."""
    validate_student(rec)
    return dict(rec)


def student_from_dict(d) -> dict:
    """Десериализация: берёт из словаря нужные ключи, приводит gpa к float, валидирует."""
    if not isinstance(d, dict):
        raise ValueError(f"Ожидался словарь, получено {type(d).__name__}")

    missing = [k for k in STUDENT_FIELDS if k not in d]
    if missing:
        raise ValueError(f"Отсутствуют поля: {missing}")

    gpa = d["gpa"]
    if isinstance(gpa, int) and not isinstance(gpa, bool):
        gpa = float(gpa)

    return make_student(d["fio"], d["birthdate"], d["group"], gpa)


if __name__ == "__main__":
    student = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    print("Создан студент:", student)
    print("Форматирование:", format_student(student))
    print("Возраст на 2026-05-13:", student_age(student, date(2026, 5, 13)))
    print("Возраст на 2026-05-14:", student_age(student, date(2026, 5, 14)))

    for label, args in [
        ("неверная дата", ("Иванов Иван", "2003-02-30", "ИУ-5", 4.0)),
        ("GPA = 7", ("Иванов Иван", "2006-01-01", "ИУ-5", 7)),
    ]:
        try:
            make_student(*args)
        except ValueError as e:
            print(f"Ожидаемая ошибка ({label}): {e}")
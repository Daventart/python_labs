# Лабораторная работа №8

## Лисёнков Алексей Сергеевич

## БИВТ-26-6-1

# models.py

## 1. Функция **make_student**
### Основная информация
    Собирает запись о студенте, проверяя каждое поле.

    Принимает ФИО, дату рождения (YYYY-MM-DD), группу и средний балл.
    При неверных данных вызывает ValueError с понятным сообщением.
    Возвращает запись в виде словаря с ключами STUDENT_FIELDS


### Код для функции
```python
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
```



## 1. Функция **validate_student**
### Основная информация
    Проверяет готовую запись: набор ключей и значения полей.

    Ничего не возвращает и не меняет запись. При ошибке вызывает ValueError.


### Код для функции
```python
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
```



## 2. Функция **student_age**
### Основная информация
    возвращает количество полных лет студента на дату today (по умолчанию сегодня)

### Код для функции
```python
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
```



## 3. Функция **format_student**
### Основная информация
    Формирует строку вида: Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30

### Код для функции
```python
def format_student(rec) -> str:
    """Формирует строку вида: Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    parts = rec["fio"].split()
    initials = "".join(p[0].upper() + "." for p in parts[1:])
    name = f"{parts[0]} {initials}".strip()

    return f"{name} ({rec['group']}), {student_age(rec)} лет, GPA {rec['gpa']:.2f}"
```



## 4. Функция **student_to_dict**
### Основная информация
    Проверяет запись и возвращает её копию (не тот же самый объект).

### Код для функции
```python
def student_to_dict(rec) -> dict:
    """Проверяет запись и возвращает её копию (не тот же самый объект)."""
    validate_student(rec)
    return dict(rec)
```
 


## 5. Функция **student_from_dict**
### Основная информация
    Десериализация: берёт из словаря нужные ключи, приводит gpa к float, валидирует

### Код для функции
```python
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
```

#### Запуск 
```bash
python -m src.lab08.models
```
![](../../images/lab08/first.png)



# serialize.py


## Код для функции students_to_json
```python
def students_to_json(students, path):
    """Сериализует список студентов и сохраняет его в JSON-файл.

    Принимает список записей о студентах и путь к файлу.
    Проверяет расширение файла, при необходимости создаёт родительские директории.
    Каждую запись проверяет и копирует через student_to_dict.
    Использует UTF-8, сохраняет кириллицу и форматирует JSON с отступами.
    """
    _check_json_path(path)

    data = []
    for num, student in enumerate(students, start=1):
        try:
            data.append(student_to_dict(student))
        except ValueError as e:
            raise ValueError(f"Запись №{num}: {e}") from e

    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)

    with open(file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
```



## Код для функции students_from_json
```python
def students_from_json(path) -> list[dict]:
    """Десериализует JSON-файл и возвращает список записей о студентах.

    Политика обработки битых записей: STRICT.
    Первая же ошибка прерывает чтение и вызывает ValueError
    с номером записи (считая с 1) и причиной.
    Возвращает список проверенных словарей с данными студентов.
    """
    _check_json_path(path)

    raw = read_text(path).strip()

    if not raw:
        raise ValueError("Получен пустой файл")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"Ошибка десериализации из файла {path}: {e}") from e

    if not isinstance(data, list):
        raise ValueError(f"Содержимое файла должно быть списком. Получено - {type(data)}")

    result = []
    for num, item in enumerate(data, start=1):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Запись №{num}: {e}") from e

    return result
```

#### Запуск 
Загрузил 2 файла. students_input адекватно прочитался и сохранился т.к данные были в нужном формате. students_bad не записался т.к имеет ошибку в дате и gpa
![](../../images/lab08/second.png)
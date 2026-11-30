import json
from pathlib import Path

from src.lab08.models import student_to_dict, student_from_dict
from src.lab04.io_txt_csv import read_text


def _check_json_path(path):
    """Проверяет, что путь указывает на файл с расширением .json."""
    if Path(path).suffix.lower() != ".json":
        raise ValueError(f"Ожидался файл с расширением .json, получено: {path}")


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


if __name__ == "__main__":
    input_json = "data/lab08/students_input.json"
    output_json = "data/lab08/students_output.json"
    bad_json = "data/lab08/students_bad.json"

    print(f"Чтение из {input_json} и сохранение в {output_json}:")
    try:
        students_list = students_from_json(input_json)
        print(f"Успешно загружено записей: {len(students_list)}")
        students_to_json(students_list, output_json)
    except Exception as e:
        print(f"Ошибка: {e}")

    print(f"Попытка загрузить файл с ошибками ({bad_json}):")
    try:
        students_from_json(bad_json)
    except ValueError as e:
        print(f"Ошибка: {e}")
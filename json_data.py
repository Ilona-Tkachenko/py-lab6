import json


def main():
    people = {
        "Шевченко": ["Тарас", "Григорович", 1814],
        "Франко": ["Іван", "Якович", 1856],
        "Костенко": ["Ліна", "Василівна", 1930],
        "Сковорода": ["Григорій", "Савич", 1722],
        "Гончар": ["Олесь", "Терентійович", 1918],
        "Довженко": ["Олександр", "Петрович", 1894],
        "Стус": ["Василь", "Семенович", 1938],
        "Симоненко": ["Василь", "Андрійович", 1935],
        "Тичина": ["Павло", "Григорович", 1891],
        "Рильський": ["Максим", "Тадейович", 1895]
    }

    with open("people.json", "w", encoding="utf-8") as file:
        json.dump(people, file, ensure_ascii=False, indent=4)

    print("Дані записано у файл people.json\n")

    with open("people.json", "r", encoding="utf-8") as file:
        loaded_people = json.load(file)

    print("Зчитані дані з JSON:\n")
    for surname, data in loaded_people.items():
        print(f"{surname}: {data[0]} {data[1]}, {data[2]} р.н.")


if __name__ == "__main__":
    main()
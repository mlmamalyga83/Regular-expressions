import csv
import re
from pprint import pprint


def read_csv(filename):
    with open(filename, encoding="utf-8", newline="") as f:
        rows = csv.reader(f, delimiter=",")
        return list(rows)


def clean_names(contacts):
    result = []
    for row in contacts:
        full_name = " ".join(row[:3])
        parts = full_name.split()

        if len(parts) >= 3:
            row[0] = parts[0]
            row[1] = parts[1]
            row[2] = " ".join(parts[2:])
        elif len(parts) == 2:
            row[0] = parts[0]
            row[1] = parts[1]
            row[2] = ""
        elif len(parts) == 1:
            row[0] = parts[0]
            row[1] = ""
            row[2] = ""
        result.append(row)
    return result


def clean_phones(contacts):
    pattern = (
        r"(\+7|8)?[\s-]*"
        r"\(?(\d{3})\)?[\s-]*"
        r"(\d{3})[\s-]*"
        r"(\d{2})[\s-]*"
        r"(\d{2})"
        r"(?:\s*(?:доб\.?|ext\.?)\s*(\d+))?"
    )

    def format_phone(m):
        code = m.group(2)
        part1 = m.group(3)
        part2 = m.group(4)
        part3 = m.group(5)
        ext = m.group(6)

        formatted = f"+7({code}){part1}-{part2}-{part3}"
        if ext:
            formatted += f" доб.{ext}"
        return formatted

    for row in contacts:
        phone = row[5].strip()
        if phone:
            row[5] = re.sub(pattern, format_phone, phone)
    return contacts


def merge_duplicates(contacts):
    seen = {}
    for row in contacts:
        key = (row[0], row[1])
        if key not in seen:
            seen[key] = row
        else:
            existing = seen[key]
            for i in range(7):
                if row[i] and not existing[i]:
                    existing[i] = row[i]
    return list(seen.values())


def write_csv(filename, contacts):
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=",")
        writer.writerows(contacts)


def main():
    contacts_list = read_csv("phonebook_raw.csv")
    pprint(contacts_list)

    contacts_list = clean_names(contacts_list)

    contacts_list = clean_phones(contacts_list)

    contacts_list = merge_duplicates(contacts_list)

    write_csv("phonebook.csv", contacts_list)

    print("\nРезультат:")
    pprint(contacts_list)


if __name__ == "__main__":
    main()
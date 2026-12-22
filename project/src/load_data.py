import csv

def parse_int(value):
    # Безопасно переводит '1' в 1, а пустую строку '' в 0
    return int(value.strip()) if value and value.strip().isdigit() else 0

def parse_range_feet(range_str):
    # Извлекает число футов из строк вида '60 Feet' (для 'Self' или 'Touch' вернёт 0)
    if not range_str:
        return 0
    parts = range_str.strip().split()
    if parts[0].isdigit():
        val = int(parts[0])
        if len(parts) > 1 and 'mile' in parts[1].lower():
            return val * 5280
        return val
    return 0

def load_spells_data(filepath):
    spells = []
    with open(filepath, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            v = parse_int(row.get('verbal'))
            s = parse_int(row.get('somatic'))
            m = parse_int(row.get('material'))
            
            spells.append({
                'name': row['name'].strip(),
                'classes': row['classes'].strip(),
                'level': parse_int(row['level']),          # Порядок (от 0 до 9 круга)
                'school': row['school'].strip(),           # Категория (школа магии)
                'range_feet': parse_range_feet(row['range']),
                'verbal': v,
                'somatic': s,
                'material': m
            })
    return spells
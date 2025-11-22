import sys
from typing import Optional


TABLE_2_7 = {
    'K': {
        40: {5: 4.76, 10: 4.08, 15: 3.62, 20: 3.15},
        45: {5: 5.26, 10: 4.58, 15: 4.07, 20: 3.66, 25: 3.34},
        50: {5: 5.60, 10: 4.92, 15: 4.33, 20: 4.08, 25: 3.61},
        56: {5: 6.12, 10: 5.22, 15: 4.86, 20: 4.42, 25: 3.95, 30: 3.51},
        63: {5: 6.46, 10: 5.77, 15: 5.22, 20: 4.85, 25: 4.36, 30: 3.86},
        71: {5: 6.80, 10: 6.10, 15: 5.55, 20: 5.10, 25: 4.70, 30: 4.18},
        80: {5: 6.87, 10: 6.93, 15: 5.89, 20: 5.44, 25: 4.97, 30: 4.48},
        90: {5: 7.30, 10: 2.78, 15: 6.62, 20: 2.35, 25: 6.10, 30: 2.00, 5.70: 1.67, 5.25: None, 4.76: None},
        100: {5: 7.48, 10: 3.00, 15: 6.80, 20: 2.66, 25: 6.35, 30: 2.91, 5.86: 1.97, 5.45: 1.61, 4.88: None},
        112: {5: 7.65, 10: 3.40, 15: 6.96, 20: 2.96, 25: 6.56, 30: 2.62, 6.11: 2.27, 5.58: 1.89, 5.15: None},
        125: {5: 7.82, 10: 3.62, 15: 7.13, 20: 3.21, 25: 7.03, 30: 2.86, 6.45: 2.52, 5.92: 2.15, 5.38: 1.75},
        140: {5: 8.10, 10: 3.80, 15: 7.26, 20: 3.40, 25: 7.03, 30: 3.00, 6.63: 2.75, 5.98: 2.37, 5.43: 1.96},
        160: {5: 8.15, 10: 4.14, 15: 7.50, 20: 3.71, 25: 7.03, 30: 3.34, 6.45: 3.00, 6.13: 2.62, 5.78: 2.21},
        180: {10: 4.32, 15: None, 20: 3.89, 25: None, 30: 3.50, None: 3.18},
        200: {10: 4.45, 15: 4.02, 20: 3.69, 25: 3.34, 30: 2.97, None: 2.55},
        224: {10: 4.61, 15: 4.17, 20: 3.83, 25: 3.49, 30: 3.11, None: 2.70},
        250: {10: 4.76, 15: 4.33, 20: 3.96, 25: 3.62, 30: 3.24, None: 2.83}
    },
    'Л': {
        100: {10: 2.78, 15: 6.62, 20: 2.35, 25: 6.10, 30: 2.00},
        112: {10: 3.40, 15: 6.96, 20: 2.96, 25: 6.56, 30: 2.62},
        125: {10: 3.62, 15: 7.13, 20: 3.21, 25: 7.03, 30: 2.86},
        140: {10: 3.80, 15: 7.26, 20: 3.40, 25: 7.03, 30: 3.00},
        160: {10: 4.14, 15: 7.50, 20: 3.71, 25: 7.03, 30: 3.34},
        180: {10: 4.32, 20: 3.89, 30: 3.50},
        200: {10: 4.45, 15: 4.02, 20: 3.69, 25: 3.34, 30: 2.97},
        224: {10: 4.61, 15: 4.17, 20: 3.83, 25: 3.49, 30: 3.11},
        250: {10: 4.76, 15: 4.33, 20: 3.96, 25: 3.62, 30: 3.24}
    }
}

TABLE_2_4 = {
    70: 0.56, 80: 0.62, 90: 0.68, 100: 0.74, 110: 0.79, 120: 0.83,
    130: 0.87, 140: 0.90, 150: 0.93, 160: 0.96, 170: 0.98, 180: 1.0
}

TABLE_1_8 = {
    ("Спокойная нагрузка. Пусковая нагрузка до 120% номинальной", "I"): 1.0,
    ("Спокойная нагрузка. Пусковая нагрузка до 120% номинальной", "II"): 0.9,
    ("Умеренные колебания нагрузки. Пусковая нагрузка до 150% номинальной", "I"): 0.9,
    ("Умеренные колебания нагрузки. Пусковая нагрузка до 150% номинальной", "II"): 0.8,
    ("Значительные колебания нагрузки. Пусковая нагрузка до 200% номинальной", "I"): 0.8,
    ("Значительные колебания нагрузки. Пусковая нагрузка до 200% номинальной", "II"): 0.7,
    ("Весьма неравномерная и ударная нагрузка. Пусковая нагрузка до 300% номинальной", "I"): 0.7,
    ("Весьма неравномерная и ударная нагрузка. Пусковая нагрузка до 300% номинальной", "II"): 0.6
}


TABLE_2_9 = {
    ('K', 750): {1: 1.0, 1.5: 1.05, 2: 1.10, 2.5: 1.15, 3: 1.20, 3.5: 1.25},
    ('Л', 1500): {1: 1.0, 1.5: 1.05, 2: 1.10, 2.5: 1.15, 3: 1.20, 3.5: 1.25}
}


DELTA_TABLE = {
    'K': {1.05: 0.05, 1.2: 0.13, 1.5: 0.17, 3.0: 0.24},
    'Л': {1.05: 0.06, 1.2: 0.18, 1.5: 0.28, 3.0: 0.35}
}


class Colors:
    """ANSI цвета для терминала"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


def print_header(text: str):
    """Печать заголовка"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(80)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 80}{Colors.END}\n")


def print_step(step_num: int, text: str):
    """Печать шага расчета"""
    print(f"{Colors.BOLD}{Colors.BLUE}[Шаг {step_num}]{Colors.END} {Colors.YELLOW}{text}{Colors.END}")


def print_result(text: str, value: any, unit: str = ""):
    """Печать результата"""
    print(f"  {Colors.GREEN}→{Colors.END} {text}: {Colors.BOLD}{value}{Colors.END} {unit}")


def print_error(text: str):
    """Печать ошибки"""
    print(f"{Colors.RED}✗ Ошибка:{Colors.END} {text}")


def get_float_input(prompt: str, min_val: Optional[float] = None, max_val: Optional[float] = None) -> float:
    """Получение float ввода с валидацией"""
    while True:
        try:
            value = float(input(f"{Colors.CYAN}{prompt}:{Colors.END} "))
            if min_val is not None and value < min_val:
                print_error(f"Значение должно быть >= {min_val}")
                continue
            if max_val is not None and value > max_val:
                print_error(f"Значение должно быть <= {max_val}")
                continue
            return value
        except ValueError:
            print_error("Пожалуйста, введите корректное число")


def get_choice_input(prompt: str, choices: list) -> str:
    """Получение выбора из списка"""
    while True:
        print(f"{Colors.CYAN}{prompt}:{Colors.END}")
        for i, choice in enumerate(choices, 1):
            print(f"  {i}. {choice}")
        try:
            choice_num = int(input(f"{Colors.CYAN}Выберите номер:{Colors.END} "))
            if 1 <= choice_num <= len(choices):
                return choices[choice_num - 1]
            print_error(f"Выберите число от 1 до {len(choices)}")
        except ValueError:
            print_error("Пожалуйста, введите корректное число")


def find_closest_value(target: float, values: list) -> float:
    """Найти ближайшее значение из списка"""
    return min(values, key=lambda x: abs(x - target))


def interpolate_table_2_7(shifr: str, dp1: float, v: float) -> float:
    """Интерполяция значения из таблицы 2.7"""
    table = TABLE_2_7[shifr]
    

    dp_values = sorted(table.keys())
    dp_lower = max([d for d in dp_values if d <= dp1], default=dp_values[0])
    dp_upper = min([d for d in dp_values if d >= dp1], default=dp_values[-1])
    

    v_values = sorted([v for v in table[dp_lower].keys() if v is not None])
    v_lower = max([vel for vel in v_values if vel <= v], default=v_values[0])
    v_upper = min([vel for vel in v_values if vel >= v], default=v_values[-1])
    

    val_ll = table.get(dp_lower, {}).get(v_lower, 0)
    val_lu = table.get(dp_lower, {}).get(v_upper, val_ll)
    val_ul = table.get(dp_upper, {}).get(v_lower, val_ll)
    val_uu = table.get(dp_upper, {}).get(v_upper, val_ll)
    

    if dp_upper == dp_lower:
        if v_upper == v_lower:
            return val_ll
        return val_ll + (val_lu - val_ll) * (v - v_lower) / (v_upper - v_lower)
    
    if v_upper == v_lower:
        return val_ll + (val_ul - val_ll) * (dp1 - dp_lower) / (dp_upper - dp_lower)
    

    val_lower = val_ll + (val_lu - val_ll) * (v - v_lower) / (v_upper - v_lower)
    val_upper = val_ul + (val_uu - val_ul) * (v - v_lower) / (v_upper - v_lower)
    
    return val_lower + (val_upper - val_lower) * (dp1 - dp_lower) / (dp_upper - dp_lower)


def calculate_c1(a1: float) -> float:
    """Расчет коэффициента C1 по таблице 2.4"""
    angles = sorted(TABLE_2_4.keys())
    

    if a1 in TABLE_2_4:
        return TABLE_2_4[a1]
    

    a_lower = max([a for a in angles if a <= a1], default=angles[0])
    a_upper = min([a for a in angles if a >= a1], default=angles[-1])
    
    if a_upper == a_lower:
        return TABLE_2_4[a_lower]
    
    c1_lower = TABLE_2_4[a_lower]
    c1_upper = TABLE_2_4[a_upper]
    
    return c1_lower + (c1_upper - c1_lower) * (a1 - a_lower) / (a_upper - a_lower)


def calculate_c3(load_type: str, engine_type: str) -> float:
    """Расчет коэффициента C3 по таблице 1.8"""
    return TABLE_1_8.get((load_type, engine_type), 1.0)


def calculate_cl(shifr: str, l0: float, l: float) -> float:
    """Расчет коэффициента CL по таблице 2.9"""
    ratio = l / l0
    
    key = (shifr, l0)
    if key not in TABLE_2_9:
        print_error(f"Некорректная комбинация шифра ({shifr}) и исходной длины ({l0})")
        return 1.0
    
    ratios = TABLE_2_9[key]
    ratio_values = sorted(ratios.keys())
    

    if ratio in ratios:
        return ratios[ratio]
    

    r_lower = max([r for r in ratio_values if r <= ratio], default=ratio_values[0])
    r_upper = min([r for r in ratio_values if r >= ratio], default=ratio_values[-1])
    
    if r_upper == r_lower:
        return ratios[r_lower]
    
    cl_lower = ratios[r_lower]
    cl_upper = ratios[r_upper]
    
    return cl_lower + (cl_upper - cl_lower) * (ratio - r_lower) / (r_upper - r_lower)


def calculate_delta_fi(shifr: str, u: float) -> float:
    """Расчет поправки delta_fi"""
    deltas = DELTA_TABLE[shifr]
    u_values = sorted(deltas.keys())
    

    if u >= 3.0:
        return deltas[3.0]
    

    if u in deltas:
        return deltas[u]
    

    u_lower = max([uv for uv in u_values if uv <= u], default=u_values[0])
    u_upper = min([uv for uv in u_values if uv >= u], default=u_values[-1])
    
    if u_upper == u_lower:
        return deltas[u_lower]
    
    delta_lower = deltas[u_lower]
    delta_upper = deltas[u_upper]
    
    return delta_lower + (delta_upper - delta_lower) * (u - u_lower) / (u_upper - u_lower)


def main():
    """Основная функция расчета"""
    print_header("РАСЧЕТ ПОЛИКЛИНОВЫХ РЕМНЕЙ ПЛОСКОРЕМЕННОЙ ПЕРЕДАЧИ")
    
    print(f"{Colors.BOLD}Введите исходные данные:{Colors.END}\n")
    

    F = get_float_input("Окружная сила F (Н)", min_val=0)
    S10 = get_float_input("Площадь сечения десяти ребер S10 (мм²)", min_val=0)
    
    print()
    shifr_remnya = get_choice_input("Шифр ремня", ['K', 'Л'])
    
    Dp1 = get_float_input("Диаметр внешнего шкива Dp1 (мм)", min_val=0)
    v = get_float_input("Скорость ремня v (м/с)", min_val=0)
    

    print_step(1, "Определение приведенного полезного напряжения [σT]0")
    Of0 = interpolate_table_2_7(shifr_remnya, Dp1, v)
    print_result("[σT]0", f"{Of0:.2f}", "МПа")
    

    print()
    print_step(2, "Определение поправки Δ[σT]0")
    u = get_float_input("Передаточное число u", min_val=1.0)
    
    delta_fi = calculate_delta_fi(shifr_remnya, u)
    print_result("δfi", f"{delta_fi:.3f}", "")
    
    delta_0_f_0 = 100 * delta_fi / Dp1
    print_result("Δ[σT]0", f"{delta_0_f_0:.4f}", "МПа")
    

    print()
    print_step(3, "Определение коэффициента C1 (влияние угла обхвата)")
    a1 = get_float_input("Угол обхвата α1 (град)", min_val=70, max_val=180)
    C1 = calculate_c1(a1)
    print_result("C1", f"{C1:.3f}", "")
    

    print()
    print_step(4, "Определение коэффициента C3 (влияние режима работы)")
    
    load_types = [
        "Спокойная нагрузка. Пусковая нагрузка до 120% номинальной",
        "Умеренные колебания нагрузки. Пусковая нагрузка до 150% номинальной",
        "Значительные колебания нагрузки. Пусковая нагрузка до 200% номинальной",
        "Весьма неравномерная и ударная нагрузка. Пусковая нагрузка до 300% номинальной"
    ]
    load_type = get_choice_input("Характер нагрузки", load_types)
    
    engine_type = get_choice_input("Тип приводного двигателя", ['I', 'II'])
    
    C3 = calculate_c3(load_type, engine_type)
    print_result("C3", f"{C3:.2f}", "")
    

    print()
    print_step(5, "Определение коэффициента CL (влияние длины ремня)")
    
    if shifr_remnya == 'K':
        L0 = 750
    else:  # Л
        L0 = 1500
    
    print_result("Исходная длина L0", L0, "мм")
    L = get_float_input("Длина ремня L (мм)", min_val=L0)
    
    CL = calculate_cl(shifr_remnya, L0, L)
    print_result("Отношение L/L0", f"{L/L0:.2f}", "")
    print_result("CL", f"{CL:.3f}", "")
    

    print()
    print_step(6, "Расчет допускаемого полезного напряжения [σT]")
    Of = (Of0 + delta_0_f_0) * C1 * C3 * CL
    print_result("[σT]", f"{Of:.4f}", "МПа")
    

    print()
    print_step(7, "Расчет количества поликлиновых ремней")
    Z = 10 * F / (S10 * Of)
    Z_rounded = int(Z) + (1 if Z % 1 > 0 else 0) 
    
    print_result("Расчетное значение Z", f"{Z:.2f}", "")
    print_result("Принимаем Z", Z_rounded, "шт.")
    

    print()
    print_header("РЕЗУЛЬТАТ РАСЧЕТА")
    print(f"{Colors.BOLD}{Colors.GREEN}Количество поликлиновых ремней: {Z_rounded} шт.{Colors.END}\n")
    
    print(f"{Colors.CYAN}Параметры передачи:{Colors.END}")
    print(f"  • Шифр ремня: {shifr_remnya}")
    print(f"  • Окружная сила: {F} Н")
    print(f"  • Диаметр шкива: {Dp1} мм")
    print(f"  • Скорость ремня: {v} м/с")
    print(f"  • Угол обхвата: {a1}°")
    print(f"  • Допускаемое напряжение: {Of:.4f} МПа")
    print()


if __name__ == "__main__":
    try:
        main()
        input()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Расчет прерван пользователем{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print_error(f"Непредвиденная ошибка: {e}")
        sys.exit(1)

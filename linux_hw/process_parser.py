import subprocess
import re
from collections import Counter
from datetime import datetime


def get_processes_info():
    """Выполняет команду ps aux и возвращает список строк с процессами."""
    try:
        # Выполняем команду ps aux
        result = subprocess.run(['ps', 'aux'], stdout=subprocess.PIPE, text=True, check=True)
        # Разбиваем вывод на строки, пропускаем заголовок (первую строку)
        return result.stdout.strip().split('\n')[1:]
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении команды: {e}")
        return []


def parse_processes(process_lines):
    """Парсит строки процессов и собирает статистику."""
    users = set()
    user_process_counts = Counter()
    total_mem = 0.0
    total_cpu = 0.0
    max_mem_proc = ("", 0.0)
    max_cpu_proc = ("", 0.0)

    # Регулярное выражение для парсинга строки ps aux
    # Формат: USER PID %CPU %MEM VSZ RSS TTY STAT START TIME COMMAND
    pattern = re.compile(r'^(\S+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+\d+\s+\d+\s+\S+\s+\S+\s+\S+\s+\S+\s+(.+)$')

    for line in process_lines:
        match = pattern.match(line)
        if not match:
            continue

        user, pid, cpu, mem, command = match.groups()
        user = user.strip()
        cpu = float(cpu)
        mem = float(mem)
        # Берем первые 20 символов команды, как просили в задании
        command_short = command.strip()[:20]

        # 1. Собираем уникальных пользователей
        users.add(user)

        # 2. Считаем процессы каждого пользователя
        user_process_counts[user] += 1

        # 3. Суммируем память и CPU
        total_mem += mem
        total_cpu += cpu

        # 4. Ищем максимумы
        if mem > max_mem_proc[1]:
            max_mem_proc = (command_short, mem)
        if cpu > max_cpu_proc[1]:
            max_cpu_proc = (command_short, cpu)

    return {
        "users": list(users),
        "total_processes": len(process_lines),
        "user_counts": user_process_counts,
        "total_mem": total_mem,
        "total_cpu": total_cpu,
        "max_mem_proc": max_mem_proc,
        "max_cpu_proc": max_cpu_proc
    }


def generate_report(stats):
    """Формирует текстовый отчет."""
    report_lines = []
    report_lines.append("Отчёт о состоянии системы:")

    # Пользователи (выводим первые 5 для красоты, чтобы не было полотна)
    users_str = ", ".join(f"'{u}'" for u in stats['users'][:5])
    if len(stats['users']) > 5:
        users_str += ", ..."
    report_lines.append(f"Пользователи системы: {users_str}")
    report_lines.append(f"Процессов запущено: {stats['total_processes']}")
    report_lines.append("")

    report_lines.append("Пользовательских процессов:")
    for user, count in stats['user_counts'].most_common():
        report_lines.append(f"{user}: {count}")
    report_lines.append("")

    report_lines.append(f"Всего памяти используется: {stats['total_mem']:.1f}%")
    report_lines.append(f"Всего CPU используется: {stats['total_cpu']:.1f}%")

    mem_cmd, mem_val = stats['max_mem_proc']
    cpu_cmd, cpu_val = stats['max_cpu_proc']

    report_lines.append(f"Больше всего памяти использует: ({mem_cmd}, {mem_val}%)")
    report_lines.append(f"Больше всего CPU использует: ({cpu_cmd}, {cpu_val}%)")

    return "\n".join(report_lines)


def main():
    # Получаем данные
    print("Сбор данных о процессах...")
    processes = get_processes_info()

    if not processes:
        print("Не удалось получить список процессов.")
        return

    # Парсим и собираем статистику
    stats = parse_processes(processes)

    # Генерируем отчет
    report_text = generate_report(stats)

    # Выводим в консоль.
    print("\n" + report_text)

    # Сохраняем в файл.
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{timestamp}-scan.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(report_text)

    print(f"\nОтчет сохранен в файл: {filename}")

if __name__ == "__main__":
    main()


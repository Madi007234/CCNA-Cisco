# 05. Автоматизация, API и SDN

## Практика без сети и учетных данных

Сверьте ожидаемую и фактическую конфигурацию портов. Фактические данные ниже - учебная выписка. Это не прямой вывод IOS и не внешний API.

Файл ports.json:

~~~json
{
  "expected": {"Fa0/10": {"vlan": 10, "up": true}, "Fa0/11": {"vlan": 20, "up": true}},
  "observed": {"Fa0/10": {"vlan": 10, "up": true}, "Fa0/11": {"vlan": 10, "up": true}}
}
~~~

Файл check_ports.py:

~~~python
import json
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: python check_ports.py ports.json")

data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
issues = 0
for port, expected in sorted(data["expected"].items()):
    actual = data["observed"].get(port)
    if actual is None:
        print(f"CHECK {port}: no record")
        issues += 1
    elif actual != expected:
        print(f"CHECK {port}: expected {expected}, observed {actual}")
        issues += 1
    else:
        print(f"OK {port}")
sys.exit(1 if issues else 0)
~~~

Запустите python check_ports.py ports.json в каталоге с двумя файлами. В macOS или Linux команда часто называется python3. В Windows код завершения можно увидеть через $LASTEXITCODE в PowerShell, в POSIX-оболочке через echo $?. Начальный результат: Fa0/10 OK, Fa0/11 CHECK из-за VLAN 10 вместо 20, код 1. Если в observed поменять VLAN Fa0/11 на 20, оба порта OK, код 0. Удалите запись Fa0/11 из observed и убедитесь, что скрипт сообщает no record. Скрипт не применяет настройки.

## Свяжите отчет со своей топологией

1. Снимите show interfaces status в стенде и сопоставьте строки с портами. Для недостающих данных запишите «не наблюдалось», а не false.
2. Сделайте expected из своего плана VLAN. Используйте JSON-числа для VLAN и логические true/false для состояния.
3. Дайте напарнику тот же снимок и свой отчет. Он должен воспроизвести тот же результат без доступа к устройству.

Опционально на разрешенном устройстве с доступом по SSH проведите сбор только для чтения. Для Ansible задайте свой inventory с группой lab_ios, платформой cisco.ios.ios и подключением ansible.netcommon.network_cli. Используйте хранилище секретов или ручной ввод, не кладите пароль в Git:

~~~yaml
- name: Capture lab status
  hosts: lab_ios
  gather_facts: false
  tasks:
    - name: Read interface status
      cisco.ios.ios_command:
        commands:
          - show ip interface brief
      register: result
    - name: Display the captured result
      ansible.builtin.debug:
        var: result.stdout_lines
~~~

На среде, где установлены коллекции cisco.ios и ansible.netcommon, выполните ansible-playbook -i inventory.yml status.yml. Показанная команда только читает. ANSI-вывод и поддерживаемые команды зависят от модели. Packet Tracer не гарантирует внешний SSH/API-доступ к симулированному IOS. Если Ansible не может достичь устройства, сдайте офлайн-вариант со снимком и не называйте его живой автоматизацией. Справочник: [модуль cisco.ios.ios_command](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_command_module.html).

## Модель SDN и API

Underlay дает IP-достижимость между сетевыми узлами. Overlay строит логические сегменты поверх нее. Data plane передает уже классифицированные пакеты. Control plane определяет, как передавать. Контроллер может централизовать политику, но физические устройства по-прежнему обрабатывают трафик. Northbound API связывает приложения с контроллером, southbound интерфейс связывает контроллер с инфраструктурой.

Сравните три операции для учебной API-модели:

| Запрос | Ожидаемое назначение | Что важно проверить |
| --- | --- | --- |
| GET /inventory | Прочитать инвентарь | Код ответа, контекст авторизации и формат JSON |
| POST /jobs | Создать задание | Точные входные данные, код ответа и ID задания |
| PATCH /ports/Fa0%2F10 | Изменить часть записи модельного API | Нужны разрешение, проверка состояния и обратимость изменения |

Пути вымышленные. Не пробуйте их против чужих сервисов. При подготовке к v2.0 дополнительно отработайте проверку подсказок ИИ: используйте обезличенный снимок, задайте допустимые источники и требуйте команды проверки. Не отправляйте ключи, пароли и внутреннюю конфигурацию в неутвержденный сервис. Сравните предложенный next hop с собственным show ip route, а не только с ответом модели.

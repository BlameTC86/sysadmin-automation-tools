# Инструменты автоматизации системного администратора

Коллекция скриптов и утилит для автоматизации задач системного администрирования.

[Read in English](README.md)

## Содержимое

### Windows Diagnostics
- `network_diagnostic.bat` - Комплексная диагностика сети с таблицей маршрутизации и списком открытых портов
- `system_report.bat` - Полный отчет о системе с драйверами и деталями сетевых адаптеров
- `resource_monitor.bat` - Мониторинг использования ЦП и ОЗУ в реальном времени
- `disk_smart_check.bat` - Проверка статуса S.M.A.R.T. здоровья дисков
- `cleanup_temp_dns.bat` - Очистка временных файлов и сброс DNS кэша
- `disable_telemetry.bat` - Блокировка телеметрии Windows через hosts файл (требует прав администратора)

### SD Card Deployer
- `sd_cleaner.py` - Безопасная очистка SD карт

### LED Display Tools
- `display_test.py` - Тестирование функциональности LED дисплеев

### Backup Scripts
- `incremental_backup.py` - Система инкрементного резервного копирования

## Использование

Каждый инструмент включает собственную документацию. Общее использование:

```bash
# Диагностика Windows
cd windows-diagnostics
network_diagnostic.bat
system_report.bat
resource_monitor.bat
disk_smart_check.bat
cleanup_temp_dns.bat
disable_telemetry.bat

# Очистка SD карт
cd ..
python sd-card-deployer/sd_cleaner.py --dry-run --target /путь/к/sd

# Тестирование дисплеев
python led-display-tools/display_test.py --pattern scrolling --delay 0.5

# Инкрементное резервное копирование
python backup-scripts/incremental_backup.py --source /данные --dest /резервные_копии
```

## Требования

- Python 3.8+ (для Python скриптов)
- Windows (для batch скриптов)
- Соответствующие разрешения для системных операций

## Примечания по безопасности

1. **Всегда сначала тестируйте в режиме dry-run**
2. **Проверяйте цели перед деструктивными операциями**
3. **Сохраняйте резервные копии важных данных**
4. **Используйте в тестовых средах перед внедрением в продакшн**

## Лицензия

MIT License
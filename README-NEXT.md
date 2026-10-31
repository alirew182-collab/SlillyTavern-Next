# SillyTavern Next — Windows + Android

SillyTavern Next — это SillyTavern 1.19 в виде приложений для Windows и Android с новой оболочкой для новичков. Ядро SillyTavern не переписано: сервер, форматы данных, API и расширения — оригинальные.

| Что | Где |
|---|---|
| Новый интерфейс (оболочка, мастер, каталог, режимы) | `public/scripts/extensions/next-ui/` — встроенное расширение, можно отключить |
| Windows-приложение (Electron) | `desktop/` |
| Android-приложение (WebView + Node.js 24 из Termux) | `android/` |
| Скрипты сборки | `scripts/` |
| Тесты | `tests/next/`, `scripts/test-desktop.mjs`, `scripts/check-secrets.mjs` |
| Документация | `docs/` |
| CI/CD | `.github/workflows/next-build.yml` |
| Готовые файлы (не хранятся в git) | `releases/windows/`, `releases/android/` |

## Быстрый старт

- Пользователям: [docs/FIRST-START.md](docs/FIRST-START.md), установка — [docs/WINDOWS.md](docs/WINDOWS.md), [docs/ANDROID.md](docs/ANDROID.md).
- Резервные копии: [docs/BACKUP-RESTORE.md](docs/BACKUP-RESTORE.md). Проблемы: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).
- Браузер персонажей (поиск и импорт с Chub, Character Tavern, RisuRealm): [docs/CHARACTER-BROWSER.md](docs/CHARACTER-BROWSER.md).

## Команды

```bash
npm ci                    # зависимости SillyTavern
npm start                 # оригинальный SillyTavern в браузере (как раньше)
npm run test:next         # интеграционные тесты с реальным сервером

npm run desktop:install   # зависимости Electron-оболочки
npm run desktop:dev       # запуск оболочки из исходников
npm run desktop:build     # releases/windows/SillyTavern-Setup.exe и SillyTavern-win-x64.zip
npm run desktop:test      # запуск собранного SillyTavern.exe и проверка

npm run android:prepare   # подготовка сервера и Node.js для Android
npm run android:release   # releases/android/SillyTavern-Android.apk (нужен ключ подписи, см. docs/ANDROID.md)
npm run android:debug     # build/android/SillyTavern-Android-debug.apk (тестовая сборка)

npm run check:secrets     # поиск ключей/секретов в поставляемых файлах
```

## Лицензия

SillyTavern распространяется по AGPL-3.0; SillyTavern Next — производная работа под той же лицензией. Исходный код всех изменений находится в этом репозитории. Сторонние компоненты: Electron (MIT), Node.js (MIT), для Android — пакеты Termux (Node.js, ICU, OpenSSL, c-ares, sqlite, zlib, libc++; тексты лицензий внутри APK в `assets/THIRD-PARTY-*.txt`), AndroidX (Apache-2.0).

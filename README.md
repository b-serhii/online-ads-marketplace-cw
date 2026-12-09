# Онлайн-біржа оголошень
Демонстраційна версія другого модуля. Гість шукає оголошення в каталозі, автор керує публікаціями, адміністратор видаляє неприйнятний вміст. Форма пропонує категорію за словником українських слів. Автор підтверджує вибір.

## Запуск локального стенда
Потрібні запущений PostgreSQL 16, Python 3.12 і Node.js 24 з npm. На чистій машині створіть окрему базу командою `createdb module2_demo` під локальною роллю з правом створення баз. Усі команди далі виконуються з вихідного архіву або робочої копії.

1. У backend створіть нове середовище: `python3.12 -m venv .venv-demo`. Активуйте його: `source .venv-demo/bin/activate` (Windows PowerShell: `.venv-demo\\Scripts\\Activate.ps1`). Виконайте `python -m pip install -r requirements.txt`.
2. У чистому каталозі backend скопіюйте .env.demo.example у .env. У робочій копії, де файл уже існує, використовуйте окрему копію каталогу. Вкажіть DATABASE_URL у формі postgresql+asyncpg://LOGIN:PASSWORD@localhost:5432/module2_demo та власне випадкове значення JWT_SECRET.
3. Виконайте `python demo_seed.py`, потім `python -m uvicorn app.main:app --port 8000`. Перевірте http://localhost:8000/health і відкрийте http://localhost:8000/docs.
4. В іншому терміналі перейдіть у frontend: `npm ci`, потім `npm run dev -- --port 5173 --strictPort`. Відкрийте http://localhost:5173/marketplace. За іншої адреси API задайте VITE_API_URL перед запуском Vite і додайте адресу клієнта до CORS_ORIGINS.
5. Облікові записи стенда seller@example.org і admin@example.org мають пароль DemoMarket2026. Обидва підтверджені. Початкові пропозиції: «Ноутбук Оріон» (9000 грн) і «Настільна лампа» (450 грн). Створюйте оголошення без фото. Для перевірки пошти потрібні GMAIL_USER та GMAIL_APP_PASSWORD, для зовнішнього зберігання зображень — CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY і CLOUDINARY_API_SECRET.

## Перевірка
З кореня: `python3 checks/acceptance.py` (потрібен API з демоданими), `node checks/category.mjs`. Для перевірки збірки виконайте `npm run build` у frontend. У каталозі введіть ОРІОН і верхню межу ціни 9000: лишиться один ноутбук. Зменште межу до 8999: результатів нуль.

## Межі версії
Обране, коментарі, окреме блокування користувачів і керований довідник категорій залишаються вимогами наступних ітерацій. Поточна підказка спирається на точні слова. Стан товару відсутній у моделі Ad.

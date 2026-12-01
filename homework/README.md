# Домашні завдання з Python

Кожне домашнє завдання лежить в окремій теці `hw01` … `hw16`. Підзавдання всередині пронумеровані з 01.
Запуск: зайти в теку і виконати `python 01_....py`

## 1. Анотації типів, замикання, декоратори (`hw01_types_closures_decorators`)
Основні:
01 сума двох чисел з типами · 02 замикання-генератор послідовності · 03 декоратор-логер ·
04 лічильник викликів · 05 декоратор-таймер · 06 перевірка типів аргументів · 07 список +1 · 08 довжина рядка

Додаткові:
09 функція вищого порядку · 10 декоратор кешування · 11 кешування замиканням · 12 доступ за паролем ·
13 Singleton · 14 повтор при винятку · 15 рівні доступу · 16 Union/Optional · 17 словник сум · 18 клас Circle

## 2. Модулі, Matplotlib, NumPy (`hw02_modules_matplotlib_numpy`)
01 графік X від Y (дані беруться з модуля `data_module.py`) · 02 знайомство з NumPy

## 3. Ітератори (`hw03_iterators`)
01 ланцюжок: числа → парні → квадрати · 02 ітератор по вкладених списках ·
03 *(дод.)* арифметична прогресія · 04 *(дод.)* Observer · 05 *(дод.)* перемішування

## 4. Генератори (`hw04_generators`)
01 прості числа · 02 паролі довжиною 4 · 03 *(дод.)* спільні елементи ·
04 *(дод.)* кумулятивна сума · 05 *(дод.)* CSV → словники

## 5. all() і sorted() (`hw05_all_sorted`)
## 6. Файловий менеджер на os і sys (`hw06_os_sys_file_manager`)
## 7. Симулятор випадкових подій на random (`hw07_random_simulator`)



## 8. Оптимізація роботи з великими даними (`hw08_big_data`)
Ноутбук `hw08_big_data.ipynb`: chunksize (середнє по 10 млн рядків), оптимізація dtype, Parquet.
Файл `homework.csv` (250 МБ) в архів не входить: завантажте його з Google Drive і покладіть у теку.

## 9–10. Аналіз продажів (географія, жанри, час) + notebook і стратегії росту
Чекають на датасет: у завданні не вказано, з якими даними працювати.

## 11. ETL (`hw11_etl`)
* `task1_basic_etl.py`: CSV → новий стовпець ×2 → Parquet
* `task2_api_extract.py`: API → JSON (проміжні файли) → перевірка обов'язкових полів
* `extract.py`, `transform.py`, `load.py` + `task3_pipeline.py`: ETL у трьох модулях, завантаження в SQLite

## 12. Plotly: 3D та карти (`hw12_plotly_3d`)
3D Scatter за категоріями, 3D-гістограма (Blues), ще один 3D Scatter, карта продажів `px.scatter_geo` (Viridis).

## 13. Розділення та кодування для ML (`hw13_ml_split_encoding`)
`train_test_split(..., stratify=y)` для `credit_data.csv`; LabelEncoder vs OneHotEncoder на `iris.csv`.

## 14. House Prices: оптимізація гіперпараметрів (`hw14_house_prices_tuning`)
SVM + Grid Search (C, gamma, 5 фолдів), конфузійна матриця; Random Forest: Grid vs Random vs Bayesian, звіт.

## 15. Метрики регресії (`hw15_regression_metrics`)
Порівняння моделей A і B; MSE/RMSE/MAE/R² для оцінок студентів і вплив аномалії.

## 16. COVID-19 (`hw16_covid`)
ETL → `covid_clean.csv`, кореляційна матриця 12 змінних, хвилі в 5 країнах, інтерактивна вакцинація (Plotly).
Сирі дані завантажуються автоматично під час запуску ноутбука.

---
Встановлення всіх бібліотек:
`pip install pandas numpy matplotlib seaborn plotly pyarrow scikit-learn scikit-optimize scipy requests jupyter`

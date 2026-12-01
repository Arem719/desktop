import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from seaborn import boxplot

df = pd.read_csv('covid_data.csv')

print(df.head(5))
print(df.info())
print(df.columns)

df_clean = df.isnull().sum()
df_clean = df_clean[df_clean > 0].sort_values(ascending=False)
print(('Нульові значення'), df_clean)
print(('Дублікати'), df.duplicated().sum())

cols = ['total_cases', 'new_cases', 'total_deaths', 'new_deaths']
print(('Статистика по колонках'), df[cols].describe())
print(('Медіана по колонках'), df[cols].median())

plt.figure(figsize=(10, 6))

df['date'] = pd.to_datetime(df['date'], format='%Y-%m-%d')
ua = df[df['location'] == 'Ukraine'].sort_values('date')

plt.subplot(1, 2, 1)
plt.plot(ua['date'], ua['total_cases'], label='Total Cases')
plt.title('Total COVID-19 Cases — Ukraine')
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(ua['date'], ua['total_deaths'], color='orange', label='Total Deaths')
plt.title('Total COVID-19 Deaths — Ukraine')
plt.xlabel('Date')
plt.ylabel('Total Deaths')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

regions = ['Ukraine', 'United States', 'India', 'Brazil', 'Russia', 'United Kingdom', 'France', 'Germany', 'Italy', 'Spain']
plt.figure(figsize=(12, 8))
for region in regions:
    region_data = df[df['location'] == region].sort_values('date')
    plt.bar(region_data['date'], region_data['total_cases'], label=region)
plt.title('Total COVID-19 Cases by Region')
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 8))
sns.boxplot(x='continent', y='total_deaths_per_million', data=df)
plt.title('Total COVID-19 Deaths per Region')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

target_countries = ['United States', 'Ukraine', 'Germany']
df_trends = df[df['location'].isin(target_countries)]

print("Дати з найвищими та найнижчими значеннями:")
for country in target_countries:
    c_data = df_trends[df_trends['location'] == country]
    if not c_data.empty:
        max_c = c_data.loc[c_data['new_cases'].idxmax(), 'date'].date()
        min_c = c_data.loc[c_data['new_cases'].idxmin(), 'date'].date()
        max_d = c_data.loc[c_data['new_deaths'].idxmax(), 'date'].date()
        min_d = c_data.loc[c_data['new_deaths'].idxmin(), 'date'].date()
        print(
            f"\n{country}:\n  new_cases:  макс -> {max_c}, мін -> {min_c}\n  new_deaths: макс -> {max_d}, мін -> {min_d}")


# =====================================================================
#                ДРУГА ПОЛОВИНА: ДОМАШНЄ ЗАВДАННЯ
# =====================================================================
import numpy as np
from scipy.signal import find_peaks
import plotly.graph_objects as go

# ---------------------------------------------------------------------
# 1. Завершення ETL: повне очищення і збереження у covid_clean.csv
# ---------------------------------------------------------------------
clean = df.copy()

# 1.1 Лишаємо тільки країни: прибираємо агрегати World, Europe, High income...
#     (їхній iso_code починається з "OWID_", і в них немає континенту)
clean = clean[~clean['iso_code'].astype(str).str.startswith('OWID_')]
clean = clean.dropna(subset=['continent'])

# 1.2 Дублікати: для кожної пари країна + дата має бути один рядок
clean = clean.drop_duplicates(subset=['location', 'date'])
clean = clean.sort_values(['location', 'date'])

# 1.3 Від'ємні щоденні значення (виправлення статистики) замінюємо на пропуск
daily_cols = [c for c in clean.columns if c.startswith('new_')]
clean[daily_cols] = clean[daily_cols].mask(clean[daily_cols] < 0)

# 1.4 Накопичувальні показники (total_*, people_*) тільки ростуть,
#     тому пропуск заповнюємо попереднім значенням тієї ж країни
cum_cols = [c for c in clean.columns if c.startswith(('total_', 'people_'))]
clean[cum_cols] = clean.groupby('location')[cum_cols].ffill()

# 1.5 Демографія й економіка однакові для всіх днів країни: заповнюємо вперед і назад
static_cols = ['population', 'population_density', 'median_age', 'aged_65_older', 'aged_70_older',
               'gdp_per_capita', 'extreme_poverty', 'cardiovasc_death_rate', 'diabetes_prevalence',
               'hospital_beds_per_thousand', 'life_expectancy', 'human_development_index']
static_cols = [c for c in static_cols if c in clean.columns]
clean[static_cols] = clean.groupby('location')[static_cols].transform(lambda s: s.ffill().bfill())

# 1.6 Колонки, де понад 90% пропусків, майже порожні: видаляємо
missing = clean.isnull().mean()
drop_cols = missing[missing > 0.9].index.tolist()
clean = clean.drop(columns=drop_cols)

clean.to_csv('covid_clean.csv', index=False)
print('\n=== 1. ETL ===')
print('Було рядків:', len(df), '| стало:', len(clean), '| країн:', clean['location'].nunique())
print('Видалено колонок (>90% пропусків):', drop_cols)
print('Збережено covid_clean.csv')

# ---------------------------------------------------------------------
# 2. Розширений кореляційний аналіз: 12 змінних
#    Для кожної країни беремо останнє відоме значення показника.
# ---------------------------------------------------------------------
corr_cols = ['total_cases_per_million', 'total_deaths_per_million', 'people_fully_vaccinated_per_hundred',
             'gdp_per_capita', 'median_age', 'aged_65_older', 'life_expectancy', 'human_development_index',
             'hospital_beds_per_thousand', 'population_density', 'diabetes_prevalence', 'extreme_poverty']

countries_last = clean.groupby('location')[corr_cols].last()
countries_last = countries_last[countries_last.notna().sum(axis=1) >= 9]
corr = countries_last.corr()

plt.figure(figsize=(12, 10))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, vmin=-1, vmax=1)
plt.title('Кореляційна матриця (по країнах)')
plt.tight_layout()
plt.show()

# Кожну пару беремо один раз (верхній трикутник матриці без діагоналі)
pairs = corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1)).stack().reset_index()
pairs.columns = ['var1', 'var2', 'r']
pairs['abs_r'] = pairs['r'].abs()

print('\n=== 2. Кореляції ===')
print('Країн в аналізі:', len(countries_last))
print('3 найсильніші:\n', pairs.nlargest(3, 'abs_r')[['var1', 'var2', 'r']].round(3).to_string(index=False))
print('3 найслабші:\n', pairs.nsmallest(3, 'abs_r')[['var1', 'var2', 'r']].round(3).to_string(index=False))
# Чому так:
#  Найсильніші:
#  * median_age ↔ aged_65_older: майже одна й та сама ознака (старше населення = більше людей 65+).
#  * life_expectancy ↔ human_development_index: тривалість життя входить у формулу ІЛР.
#  * median_age ↔ human_development_index: у розвинених країнах низька народжуваність і довге життя,
#    тому населення старіє.
#  Найслабші (майже 0):
#  * hospital_beds ↔ population_density: кількість ліжок залежить від бюджету медицини, а не від того,
#    наскільки щільно живуть люди.
#  * total_deaths_per_million ↔ diabetes_prevalence: на рівні країн ефект діабету тоне серед сильніших
#    чинників (вік, якість обліку смертей).
#  * population_density ↔ extreme_poverty: бідні країни бувають і дуже щільні (Бангладеш), і порожні (Чад).

# ---------------------------------------------------------------------
# 3. Порівняльний аналіз 5 країн з різних континентів
# ---------------------------------------------------------------------
five = ['Ukraine', 'United States', 'Brazil', 'India', 'South Africa']   # Європа, Пн. Америка, Пд. Америка, Азія, Африка
df5 = clean[clean['location'].isin(five)]
df5 = df5[(df5['date'] >= '2020-02-01') & (df5['date'] <= '2023-06-30')]

for col, color, title in [('new_cases_smoothed', 'tab:blue', 'Нові випадки (згладжено, 7 днів)'),
                          ('new_deaths_smoothed', 'tab:red', 'Нові смерті (згладжено, 7 днів)')]:
    plt.figure(figsize=(12, 12))
    for i, country in enumerate(five, start=1):
        c = df5[df5['location'] == country]
        plt.subplot(5, 1, i)
        plt.plot(c['date'], c[col], color=color)
        plt.title(f'{country}: {title}', loc='left', fontsize=10)
        plt.grid(True)
    plt.tight_layout()
    plt.show()

# Хвилі: шукаємо піки new_cases_smoothed_per_million (на млн, щоб країни були порівнянні)
print('\n=== 3. Хвилі пандемії ===')
for country in five:
    c = df5[df5['location'] == country].reset_index(drop=True)
    cases = c['new_cases_smoothed_per_million'].fillna(0)
    peaks, _ = find_peaks(cases, height=cases.max() * 0.08, distance=60, prominence=cases.max() * 0.05)
    print(f'\n{country}: хвиль {len(peaks)}')
    for p in peaks:
        window = c.loc[max(p - 10, 0): p + 30, 'new_deaths_smoothed_per_million']
        print(f"  {c.loc[p, 'date'].date()}  випадків на млн/день: {cases[p]:7.1f}   смертей на млн/день: {window.max():5.2f}")

# ---------------------------------------------------------------------
# 4. Інтерактивна візуалізація (Plotly): вакцинація 5 країн
#    Клік на країну в легенді вмикає або вимикає її
# ---------------------------------------------------------------------
fig = go.Figure()
for country in five:
    c = df5[df5['location'] == country].dropna(subset=['people_fully_vaccinated_per_hundred'])
    fig.add_trace(go.Scatter(x=c['date'], y=c['people_fully_vaccinated_per_hundred'], mode='lines', name=country))
fig.update_layout(title='Повна вакцинація, % населення', xaxis_title='Дата',
                  yaxis_title='% населення', legend_title='Країна (клік — вкл/викл)', hovermode='x unified')
fig.update_xaxes(rangeslider_visible=True)
fig.write_html('vaccination_5_countries.html')
fig.show()

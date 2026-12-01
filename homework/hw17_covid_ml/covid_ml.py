import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV, RandomizedSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder, PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, HistGradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (mean_squared_error, mean_absolute_error, r2_score,
                             accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix)
from sklearn.feature_selection import SelectKBest, f_classif
from imblearn.over_sampling import SMOTE

df = pd.read_csv('covid_data.csv')

df['total_vaccinations'] = df['total_vaccinations'].fillna(0)
df = pd.get_dummies(df, columns=['continent'], drop_first=True)

le = LabelEncoder()
df['iso_code'] = le.fit_transform(df['iso_code'].astype(str))

sc = StandardScaler()
df[['total_deaths', 'total_vaccinations', 'total_cases']] = sc.fit_transform(df[['total_deaths', 'total_vaccinations', 'total_cases']])
df = df.fillna(0)

df['high_cases'] = (df['new_cases'] > 1000).astype(int)

X_reg = df.drop(['high_cases', 'new_cases','date','location'], axis=1)
y_reg = df['new_cases']

X_clf = df.drop(['high_cases', 'new_cases','date','location'], axis=1)
y_clf = df['high_cases']

X_reg = X_reg.select_dtypes(include=[np.number])
X_clf = X_clf.select_dtypes(include=[np.number])

X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(X_reg, y_reg, test_size=0.2, random_state=42)
X_train_clf,X_test_clf, y_train_clf, y_test_clf = train_test_split(X_clf, y_clf, test_size=0.2, random_state=42)

smote = SMOTE(random_state=42)
X_train_clf_smote, y_train_clf_smote = smote.fit_resample(X_train_clf, y_train_clf)

print("До SMOTE:   ", dict(zip(*np.unique(y_train_clf, return_counts=True))))
print("Після SMOTE:", dict(zip(*np.unique(y_train_clf_smote, return_counts=True))))


# =====================================================================
#                   ДРУГА ПОЛОВИНА: МОДЕЛІ
# =====================================================================
warnings.filterwarnings('ignore')

# ---------------------------------------------------------------------
# 0. ВАЖЛИВО: прибираємо "витік" цілі (data leakage)
#    new_cases_per_million = new_cases / population * 1e6, тобто це та сама ціль, тільки
#    поділена на населення. Згладжені колонки (new_cases_smoothed*) рахуються з new_cases.
#    Якщо їх залишити, модель "підглядає" відповідь і показує майже 100% точності.
# ---------------------------------------------------------------------
leak_cols = ['new_cases_smoothed', 'new_cases_per_million', 'new_cases_smoothed_per_million']
X_train_reg = X_train_reg.drop(columns=leak_cols)
X_test_reg = X_test_reg.drop(columns=leak_cols)
X_train_clf = X_train_clf.drop(columns=leak_cols)
X_test_clf = X_test_clf.drop(columns=leak_cols)
X_train_clf_smote = X_train_clf_smote.drop(columns=leak_cols)
print('Ознак після прибирання витоку:', X_train_clf.shape[1])

# Дані великі (~430 тис. рядків), тому повільні моделі (KNN, GradientBoosting, пошук
# гіперпараметрів) вчимо на випадковій вибірці. Тестуємо завжди на повному тестовому наборі.
rng = np.random.RandomState(42)
idx = rng.choice(len(X_train_clf_smote), size=60_000, replace=False)
X_small, y_small = X_train_clf_smote.iloc[idx], y_train_clf_smote.iloc[idx]

# ---------------------------------------------------------------------
# 1. РЕГРЕСІЯ: прогноз кількості нових випадків (new_cases)
# ---------------------------------------------------------------------
scaler_reg = StandardScaler()
Xtr_r = scaler_reg.fit_transform(X_train_reg)
Xte_r = scaler_reg.transform(X_test_reg)

reg_models = {
    'Linear Regression': LinearRegression(),
    'Ridge (alpha=10)': Ridge(alpha=10),
    'Lasso (alpha=10)': Lasso(alpha=10, max_iter=5000),
}
reg_results = []
for name, model in reg_models.items():
    model.fit(Xtr_r, y_train_reg)
    pred = model.predict(Xte_r)
    reg_results.append({'Модель': name,
                        'MSE': mean_squared_error(y_test_reg, pred),
                        'RMSE': np.sqrt(mean_squared_error(y_test_reg, pred)),
                        'MAE': mean_absolute_error(y_test_reg, pred),
                        'R2': r2_score(y_test_reg, pred)})

# Поліноміальна регресія (ступінь 2) на 5 найважливіших ознаках:
# на всіх 59 ознаках вийшло б ~1800 колонок, а це занадто важко
top5 = X_train_reg.corrwith(y_train_reg).abs().sort_values(ascending=False).head(5).index.tolist()
poly = PolynomialFeatures(degree=2, include_bias=False)
Xtr_p = poly.fit_transform(X_train_reg[top5])
Xte_p = poly.transform(X_test_reg[top5])
poly_model = Ridge(alpha=1).fit(Xtr_p, y_train_reg)
pred = poly_model.predict(Xte_p)
reg_results.append({'Модель': 'Polynomial (deg=2, top-5)',
                    'MSE': mean_squared_error(y_test_reg, pred),
                    'RMSE': np.sqrt(mean_squared_error(y_test_reg, pred)),
                    'MAE': mean_absolute_error(y_test_reg, pred),
                    'R2': r2_score(y_test_reg, pred)})

reg_table = pd.DataFrame(reg_results).set_index('Модель')
print('\n=== 1. Регресія (new_cases) ===')
print('Ознаки для поліноміальної моделі:', top5)
print(reg_table.round(3))

# Перехресна валідація для Ridge (5 фолдів)
cv_r2 = cross_val_score(Ridge(alpha=10), Xtr_r, y_train_reg, cv=5, scoring='r2')
print('Ridge, R2 на 5 фолдах:', cv_r2.round(3), '| середнє:', cv_r2.mean().round(3))

# ---------------------------------------------------------------------
# 2. КЛАСИФІКАЦІЯ: чи буде за день > 1000 нових випадків (high_cases)
#    Вчимо на збалансованих SMOTE-даних, тестуємо на реальних (незбалансованих)
# ---------------------------------------------------------------------
scaler_clf = StandardScaler()
scaler_clf.fit(X_train_clf_smote)

clf_models = {
    'Logistic Regression': (LogisticRegression(max_iter=1000), True, False),
    'Decision Tree': (DecisionTreeClassifier(max_depth=10, random_state=42), False, False),
    'Random Forest': (RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=42), False, False),
    'Gradient Boosting': (GradientBoostingClassifier(random_state=42), False, True),
    'HistGradientBoosting': (HistGradientBoostingClassifier(random_state=42), False, False),
    'KNN (k=5)': (KNeighborsClassifier(n_neighbors=5, n_jobs=-1), True, True),
}
# (модель, чи потрібне масштабування, чи вчити на вибірці 60 тис.)
clf_results, fitted = [], {}
for name, (model, need_scale, small) in clf_models.items():
    Xtr, ytr = (X_small, y_small) if small else (X_train_clf_smote, y_train_clf_smote)
    Xte = X_test_clf
    if need_scale:
        Xtr, Xte = scaler_clf.transform(Xtr), scaler_clf.transform(Xte)
    model.fit(Xtr, ytr)
    pred = model.predict(Xte)
    fitted[name] = (model, need_scale)
    clf_results.append({'Модель': name,
                        'Accuracy': accuracy_score(y_test_clf, pred),
                        'Precision': precision_score(y_test_clf, pred),
                        'Recall': recall_score(y_test_clf, pred),
                        'F1': f1_score(y_test_clf, pred)})
    print(f'{name}: готово')

clf_table = pd.DataFrame(clf_results).set_index('Модель').sort_values('F1', ascending=False)
print('\n=== 2. Класифікація (high_cases) ===')
print(clf_table.round(3))

clf_table[['Precision', 'Recall', 'F1']].plot(kind='bar', figsize=(11, 5))
plt.title('Порівняння класифікаторів на тестових даних')
plt.xticks(rotation=30, ha='right')
plt.ylim(0, 1)
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# ---------------------------------------------------------------------
# 3. ВІДБІР ОЗНАК: SelectKBest (ANOVA F-тест)
# ---------------------------------------------------------------------
selector = SelectKBest(score_func=f_classif, k=10)
selector.fit(X_small, y_small)
scores = pd.Series(selector.scores_, index=X_small.columns).sort_values(ascending=False)
print('\n=== 3. Топ-10 ознак (SelectKBest) ===')
print(scores.head(10).round(1))

plt.figure(figsize=(9, 5))
sns.barplot(x=scores.head(10).values, y=scores.head(10).index)
plt.title('Топ-10 ознак за F-тестом')
plt.tight_layout()
plt.show()

# Чи гірша модель лише на 10 ознаках?
best10 = scores.head(10).index.tolist()
rf10 = RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=42).fit(X_small[best10], y_small)
print('Random Forest на 10 ознаках, F1 =', round(f1_score(y_test_clf, rf10.predict(X_test_clf[best10])), 3))

# ---------------------------------------------------------------------
# 4. ПІДБІР ГІПЕРПАРАМЕТРІВ (на вибірці 20 тис., 3 фолди, метрика F1)
# ---------------------------------------------------------------------
X_tune, y_tune = X_small.iloc[:20_000], y_small.iloc[:20_000]

grid = GridSearchCV(RandomForestClassifier(random_state=42, n_jobs=-1),
                    {'n_estimators': [100, 200], 'max_depth': [10, 20, None], 'min_samples_leaf': [1, 5]},
                    cv=3, scoring='f1')
grid.fit(X_tune, y_tune)
print('\n=== 4. Підбір гіперпараметрів ===')
print('GridSearch (Random Forest):', grid.best_params_, '| F1 на CV =', round(grid.best_score_, 3))

rand = RandomizedSearchCV(HistGradientBoostingClassifier(random_state=42),
                          {'learning_rate': [0.03, 0.05, 0.1, 0.2], 'max_depth': [3, 5, 8, None],
                           'max_iter': [100, 200, 300], 'min_samples_leaf': [10, 20, 50]},
                          n_iter=12, cv=3, scoring='f1', random_state=42)
rand.fit(X_tune, y_tune)
print('RandomizedSearch (HistGB):', rand.best_params_, '| F1 на CV =', round(rand.best_score_, 3))

# Переучуємо найкращу модель на всіх SMOTE-даних і перевіряємо на тесті
best_model = HistGradientBoostingClassifier(random_state=42, **rand.best_params_)
best_model.fit(X_train_clf_smote, y_train_clf_smote)
best_pred = best_model.predict(X_test_clf)
print('Тюнінгований HistGB на тесті: F1 =', round(f1_score(y_test_clf, best_pred), 3),
      '| Precision =', round(precision_score(y_test_clf, best_pred), 3),
      '| Recall =', round(recall_score(y_test_clf, best_pred), 3))

# ---------------------------------------------------------------------
# 5. МАТРИЦЯ ПОМИЛОК найкращої моделі
# ---------------------------------------------------------------------
cm = confusion_matrix(y_test_clf, best_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['≤1000', '>1000'], yticklabels=['≤1000', '>1000'])
plt.xlabel('Прогноз')
plt.ylabel('Факт')
plt.title('Матриця помилок: HistGradientBoosting (після тюнінгу)')
plt.tight_layout()
plt.show()

# ---------------------------------------------------------------------
# ВИСНОВКИ (за результатами запуску на owid-covid-data.csv)
# ---------------------------------------------------------------------
# * Регресія: лінійні моделі (Linear / Ridge / Lasso) майже однакові, R2 ≈ 0.22.
#   new_cases дуже нерівномірні (75% днів = 0, бо багато країн звітують раз на тиждень,
#   плюс агрегати World/Asia з мільйонами), і лінійна модель погано їх описує.
#   Поліноміальна модель (ступінь 2) на 5 ознаках краща: R2 ≈ 0.40, MAE менша на ~30%.
# * Класифікація: найкраща Random Forest (F1 ≈ 0.93, Precision ≈ 0.91, Recall ≈ 0.95).
#   Accuracy тут малоінформативна: класу "1" лише ~4%, тому навіть 96% accuracy
#   у логістичної регресії означає багато хибних тривог (Precision ≈ 0.52).
#   SMOTE підняв Recall (усі моделі знаходять 90%+ справжніх "високих" днів).
# * SelectKBest: найінформативніші смертність на млн, reproduction_rate, надлишкова
#   смертність, жорсткість карантину та вікова структура. RF лише на 10 ознаках дає F1 ≈ 0.81:
#   решта ознак теж додає користь.
# * Підбір гіперпараметрів: F1 на CV ≈ 0.99, але на тесті ≈ 0.87. CV рахувався на SMOTE-даних
#   (синтетичні точки легше класифікувати), тому чесна оцінка завжди на реальному тесті.

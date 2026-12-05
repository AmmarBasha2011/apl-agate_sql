# مكتبة agate_sql للغة APL

مكتبة agatesql للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agatesql`.

## التثبيت

```
عمار مكتبة تحميل agate_sql
```

أو من داخل مشروعك:

```apl
استورد agatesql
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agatesql`، فلازم تكون متسطبة:

```
pip install agate-sql
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 8، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجاتيسقل_تابل_إلى_سقل` | `agatesql.table.to_sql` | دالة |
| `اجاتيسقل_تابل_إلى_سقل_إنشاء_ستاتيمينت` | `agatesql.table.to_sql_create_statement` | دالة |
| `اجاتيسقل_تابل_جلب_ينجين_اند_كونيكتيون` | `agatesql.table.get_engine_and_connection` | دالة |
| `اجاتيسقل_تابل_سقل_كويري` | `agatesql.table.sql_query` | دالة |
| `اجاتيسقل_تابل_فروم_سقل` | `agatesql.table.from_sql` | دالة |
| `اجاتيسقل_تابل_فروم_سقل_كويري` | `agatesql.table.from_sql_query` | دالة |
| `اجاتيسقل_تابل_ماك_سقل_تابل` | `agatesql.table.make_sql_table` | دالة |
| `اجاتيسقل_تابل_ماك_سقل_كولومن` | `agatesql.table.make_sql_column` | دالة |

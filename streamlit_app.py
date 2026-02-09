import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import arabic_reshaper
from bidi.algorithm import get_display

def ar(text):
    return get_display(arabic_reshaper.reshape(text))

st.title("تحليل البيانات وعرض الرسوم البيانية للآثار")

column_mapping = {
    "Site_ID": "Site_ID / رقم معرف الموقع",
    "Monument_Name": "Monument_Name / اسم الأثر",
    "Monument_Type": "Monument_Type / نوع الأثر",
    "Religion": "Religion / الديانة",
    "City": "City / المدينة",
    "Historical_Period": "Historical_Period / الفترة التاريخية",
    "Construction_Date": "Construction_Date / تاريخ الإنشاء",
    "Registration_Status": "Registration_Status / حالة التسجيل",
    "Current_Use": "Current_Use / الاستخدام الحالي",
    "Has_Mihrab": "Has_Mihrab / يحتوي على محراب",
    "Has_Minaret": "Has_Minaret / يحتوي على مئذنة",
    "Has_Dome": "Has_Dome / يحتوي على قبة",
    "Has_Sahn": "Has_Sahn / يحتوي على صحن",
    "Has_Iwan": "Has_Iwan / يحتوي على إيوان",
    "Structural_System": "Structural_System / النظام الإنشائي",
    "Main_Material": "Main_Material / المادة الأساسية",
    "Mortar_Type": "Mortar_Type / نوع الملاط",
    "Surface_Finishes": "Surface_Finishes / التشطيبات السطحية",
    "Cracks_Type": "Cracks_Type / نوع الشروخ",
    "Salts_Type": "Salts_Type / نوع الأملاح",
    "Moisture_Source": "Moisture_Source / مصدر الرطوبة",
    "Biological_Deterioration": "Biological_Deterioration / تدهور بيولوجي",
    "Stone_Decay": "Stone_Decay / تآكل الحجر",
    "Structural_Failure": "Structural_Failure / فشل إنشائي",
    "Damage_Severity_Level": "Damage_Severity_Level / مستوى شدة الضرر",
    "Structural_Risk_Score": "Structural_Risk_Score / مؤشر الخطر الإنشائي",
    "Material_Deterioration_Score": "Material_Deterioration_Score / مؤشر تدهور المواد",
    "Urgency_Intervention_Score": "Urgency_Intervention_Score / مؤشر التدخل العاجل",
    "Last_Restoration_Year": "Last_Restoration_Year / سنة آخر ترميم",
    "Number_of_Previous_Interventions": "Number_of_Previous_Interventions / عدد التدخلات السابقة",
    "Type_of_Last_Intervention": "Type_of_Last_Intervention / نوع آخر تدخل",
    "Groundwater_Level_Risk": "Groundwater_Level_Risk / خطر مستوى المياه الجوفية",
    "Air_Pollution_Level": "Air_Pollution_Level / مستوى تلوث الهواء",
    "Average_Humidity_Percent": "Average_Humidity_Percent / متوسط الرطوبة %",
    "Average_Temperature_C": "Average_Temperature_C / متوسط درجة الحرارة °C",
    "Rainwater_Exposure": "Rainwater_Exposure / تعرض لمياه الأمطار",
    "Daily_Visitors_Estimated": "Daily_Visitors_Estimated / عدد الزوار اليومي المتوقع",
    "Religious_Use_Intensity": "Religious_Use_Intensity / كثافة الاستخدام الديني",
    "Urban_Encroachment_Level": "Urban_Encroachment_Level / مستوى التعدي العمراني",
    "Vibrations_Exposure": "Vibrations_Exposure / التعرض للاهتزازات",
    "Minaret_Height_m": "Minaret_Height_m / ارتفاع المئذنة م",
    "Minaret_Base_Diameter_m": "Minaret_Base_Diameter_m / قطر قاعدة المئذنة م",
    "Minaret_Tilt_Degree": "Minaret_Tilt_Degree / ميل المئذنة °",
    "Minaret_Tilt_Change_Rate": "Minaret_Tilt_Change_Rate / معدل تغير ميل المئذنة",
    "Minaret_Crack_Density": "Minaret_Crack_Density / كثافة شروخ المئذنة",
    "Minaret_Material_Weathering_Level": "Minaret_Material_Weathering_Level / تآكل مواد المئذنة",
    "Minaret_Historical_Interventions": "Minaret_Historical_Interventions / التدخلات التاريخية على المئذنة",
    "Dome_Span_m": "Dome_Span_m / امتداد القبة م",
    "Dome_Thickness_cm": "Dome_Thickness_cm / سمك القبة سم",
    "Dome_Crack_Pattern": "Dome_Crack_Pattern / نمط شروخ القبة",
    "Dome_Deformation_Level": "Dome_Deformation_Level / مستوى تشوه القبة",
    "Dome_Material_Loss_Percent": "Dome_Material_Loss_Percent / فقدان مادة القبة %",
    "Inspection_Year": "Inspection_Year / سنة الفحص",
    "Crack_Width_Change_mm": "Crack_Width_Change_mm / تغير عرض الشروخ مم",
    "Settlement_Change_mm": "Settlement_Change_mm / تغير الهبوط مم",
    "Moisture_Level_Change": "Moisture_Level_Change / تغير مستوى الرطوبة",
    "Partial_Collapse_History": "Partial_Collapse_History / تاريخ الانهيار الجزئي",
    "Emergency_Shoring_Used": "Emergency_Shoring_Used / استخدام دعم الطوارئ",
    "Closure_Due_To_Risk": "Closure_Due_To_Risk / الإغلاق بسبب الخطر",
    "Tourism_Enabled": "Tourism_Enabled / السياحة ممكنة",
    "Tourism_Entrance_Exists": "Tourism_Entrance_Exists / وجود مدخل سياحي",
    "Tourism_Entrance_Location": "Tourism_Entrance_Location / موقع المدخل السياحي",
    "Tourism_Entrance_Condition": "Tourism_Entrance_Condition / حالة المدخل السياحي",
    "Visitor_Path_Clarity": "Visitor_Path_Clarity / وضوح مسار الزوار",
    "Interpretive_Signage_Exists": "Interpretive_Signage_Exists / وجود لافتات تفسيرية",
    "Accessibility_For_Disabled": "Accessibility_For_Disabled / سهولة الوصول لذوي الإعاقة",
    "Tourism_Impact_On_Fabric": "Tourism_Impact_On_Fabric / تأثير السياحة على المبنى",
    "Overcrowding_Risk_Level": "Overcrowding_Risk_Level / مستوى خطر الازدحام",
    "Overall_Deterioration_Index": "Overall_Deterioration_Index / مؤشر التدهور الكلي",
    "Minaret_Failure_Risk_5Y": "Minaret_Failure_Risk_5Y / خطر انهيار المئذنة خلال 5 سنوات",
    "Dome_Failure_Risk_5Y": "Dome_Failure_Risk_5Y / خطر انهيار القبة خلال 5 سنوات"
}

df_new = pd.DataFrame({
    "Historical_Period / الفترة التاريخية": ["عصر إسلامي", "عصر فرعوني", "عصر إسلامي"],
    "Overall_Deterioration_Index / مؤشر التدهور الكلي": [75, 60, 85],
    "Monument_Name / اسم الأثر": ["جامع الأزهر", "الأهرامات", "مسجد الحسين"],
    "City / المدينة": ["القاهرة", "الجيزة", "القاهرة"],
    "Tourism_Enabled / السياحة ممكنة": [True, True, False],
    "Urgency_Intervention_Score / مؤشر التدخل العاجل": [90, 80, 70],
    "Dome_Failure_Risk_5Y / خطر انهيار القبة خلال 5 سنوات": [30, 50, 40],
    "Minaret_Failure_Risk_5Y / خطر انهيار المئذنة خلال 5 سنوات": [20, 70, 60],
    "Overcrowding_Risk_Level / مستوى خطر الازدحام": [40, 30, 50]
})

df_new.rename(columns=column_mapping, inplace=True)

data = df_new.groupby('Historical_Period / الفترة التاريخية')["Overall_Deterioration_Index / مؤشر التدهور الكلي"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10,6))
ax.bar([ar(i) for i in data.index], data.values)
ax.set_xlabel(ar('الفترة التاريخية'))
ax.set_ylabel(ar('مؤشر التدهور الكلي'))
ax.set_title(ar('متوسط مؤشر التدهور الكلي حسب الفترة التاريخية'))
plt.xticks(rotation=45, ha='right')
st.pyplot(fig)

top_10_risky = df_new[['Monument_Name / اسم الأثر', 'City / المدينة', 'Overall_Deterioration_Index / مؤشر التدهور الكلي']].sort_values(by='Overall_Deterioration_Index / مؤشر التدهور الكلي', ascending=False).head(10)
fig, ax = plt.subplots(figsize=(11,6))
ax.bar([ar(name) for name in top_10_risky['Monument_Name / اسم الأثر']], top_10_risky['Overall_Deterioration_Index / مؤشر التدهور الكلي'], color='firebrick')
ax.set_xlabel(ar('اسم الأثر'))
ax.set_ylabel(ar('مؤشر التدهور الكلي'))
ax.set_title(ar('أخطر ١٠ آثار في مصر من حيث التدهور'))
plt.xticks(rotation=45, ha='right')
st.pyplot(fig)

analysis_tourism = df_new.groupby('Tourism_Enabled / السياحة ممكنة')["Overall_Deterioration_Index / مؤشر التدهور الكلي"].mean()
st.subheader("تحليل التدهور حسب السياحة")
st.write(analysis_tourism)

top_10_urgent = df_new.sort_values('Urgency_Intervention_Score / مؤشر التدخل العاجل', ascending=False).head(10)[['Monument_Name / اسم الأثر', 'Urgency_Intervention_Score / مؤشر التدخل العاجل']]
fig, ax = plt.subplots(figsize=(11,6))
ax.barh([ar(name) for name in top_10_urgent['Monument_Name / اسم الأثر']], top_10_urgent['Urgency_Intervention_Score / مؤشر التدخل العاجل'], color='firebrick')
ax.set_xlabel(ar('مؤشر التدخل العاجل'))
ax.set_title(ar('أكثر ١٠ آثار احتياجًا للتدخل العاجل'))
ax.invert_yaxis()
plt.grid(axis='x', linestyle='--', alpha=0.4)
st.pyplot(fig)

top_10_dome_risk = df_new.sort_values('Dome_Failure_Risk_5Y / خطر انهيار القبة خلال 5 سنوات', ascending=False).head(10)
fig, ax = plt.subplots(figsize=(12,7))
ax.barh([ar(name) for name in top_10_dome_risk['Monument_Name / اسم الأثر']], top_10_dome_risk['Dome_Failure_Risk_5Y / خطر انهيار القبة خلال 5 سنوات'], color='red')
ax.invert_yaxis()
ax.set_xlabel(ar('خطر انهيار القبة خلال 5 سنوات'))
ax.set_ylabel(ar('الأثر'))
ax.set_title(ar('أخطر ١٠ آثار من حيث خطر انهيار القبة في مصر'))
plt.xticks(rotation=45)
st.pyplot(fig)


top_minaret_risk2 = df_new.sort_values('Minaret_Failure_Risk_5Y / خطر انهيار المئذنة خلال 5 سنوات', ascending=False).head(5)
names = [ar(n) for n in top_minaret_risk2['Monument_Name / اسم الأثر']]
values = top_minaret_risk2['Minaret_Failure_Risk_5Y / خطر انهيار المئذنة خلال 5 سنوات']
fig, ax = plt.subplots(figsize=(10,6))
ax.scatter(values, range(len(names)), s=120)
ax.set_yticks(range(len(names)))
ax.set_yticklabels(names)
ax.set_xlabel(ar('خطر انهيار المئذنة خلال ٥ سنوات'))
ax.set_title(ar('أخطر ٥ مآذن مهددة بالانهيار خلال خمس سنوات'))
ax.grid(axis='x', linestyle='--', alpha=0.4)
st.pyplot(fig)

top5 = df_new.head(5)
colors = sns.color_palette("Set2", n_colors=2)
fig, ax = plt.subplots(figsize=(12,7))
bars1 = ax.barh([ar(name) for name in top5['Monument_Name / اسم الأثر']], top5['Dome_Failure_Risk_5Y / خطر انهيار القبة خلال 5 سنوات'], color=colors[0], label=ar("خطر انهيار القبة"))
bars2 = ax.barh([ar(name) for name in top5['Monument_Name / اسم الأثر']], top5['Overcrowding_Risk_Level / مستوى خطر الازدحام'], color=colors[1], left=top5['Dome_Failure_Risk_5Y / خطر انهيار القبة خلال 5 سنوات'], label=ar("خطر الازدحام"))
ax.invert_yaxis()
ax.set_xlabel(ar('مستوى الخطر'))
ax.set_ylabel(ar('اسم الأثر'))
ax.set_title(ar('Top 5 خطر انهيار القبة مقابل خطر الازدحام'))
ax.legend(fontsize=12)
plt.xticks(rotation=0)
st.pyplot(fig)

import io
import base64
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import streamlit as st

# ==============================================================================
# لوحة تحكم احترافية وعصرية لمشروع: Fe3O4@SiO2 - Humic Acid
# - خلفية متدرجة جميلة وهادئة (تدرج أزرق سماوي وبنفسجي ناعم)
# - علامة مائية واضحة في الخلفية باسم "صفا"
# - بطاقات أوزان تفاعلية ورسوم بيانية تفاعلية (Plotly)
# ==============================================================================

st.set_page_config(
    page_title="Fe3O4@SiO2-HA | مختبر المحاكاة الذكي - صفا",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# إنشاء صورة SVG للعلامة المائية "صفا" وتشفيرها كـ Base64 لضمان وضوحها وثباتها في المتصفح
watermark_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="460" height="300" viewBox="0 0 460 300">
  <text x="230" y="150" font-family="Cairo, Arial, sans-serif" font-size="48" font-weight="bold"
        fill="rgba(30, 58, 138, 0.11)" text-anchor="middle" dominant-baseline="middle"
        transform="rotate(-24, 230, 150)">صفا</text>
</svg>"""
wm_b64 = base64.b64encode(watermark_svg.encode("utf-8")).decode("utf-8")

# تنسيق CSS مخصص لجمالية الخلفية والعلامة المائية ودعم العربية بالكامل
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Cairo', sans-serif !important;
    }}

    /* الخلفية المتدرجة الجميلة لكامل التطبيق */
    .stApp {{
        background: linear-gradient(135deg, #E0F2FE 0%, #EDE9FE 50%, #FCE7F3 100%) !important;
        direction: rtl;
        text-align: right;
    }}

    /* طبقة العلامة المائية المتكررة والواضحة باسم صفا فوق الخلفية وتحت المحتوى */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background-image: url("data:image/svg+xml;base64,{wm_b64}");
        background-repeat: repeat;
        pointer-events: none;
        z-index: 0;
    }}

    /* ضمان ظهور المحتوى فوق العلامة المائية بوضوح */
    .block-container {{
        position: relative;
        z-index: 1;
    }}

    /* إخفاء شريط Streamlit العلوي الافتراضي */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}

    /* الهيدر العلوي المتدرج */
    .hero-banner {{
        background: linear-gradient(135deg, #1E1B4B 0%, #312E81 55%, #4338CA 100%);
        padding: 24px 30px;
        border-radius: 18px;
        color: white;
        margin-bottom: 24px;
        box-shadow: 0 12px 28px -5px rgba(49, 46, 129, 0.30);
        border-bottom: 4px solid #38BDF8;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
    }}
    .hero-title {{
        font-size: 27px;
        font-weight: 800;
        margin: 0;
        color: #FFFFFF;
    }}
    .hero-subtitle {{
        font-size: 15px;
        color: #E0E7FF;
        margin-top: 6px;
    }}
    .researcher-badge {{
        background: rgba(255, 255, 255, 0.16);
        border: 1px solid rgba(255, 255, 255, 0.35);
        padding: 8px 18px;
        border-radius: 30px;
        font-size: 15px;
        font-weight: 700;
        color: #FFFFFF;
        backdrop-filter: blur(6px);
    }}

    /* بطاقات الأوزان الفخمة شبه الشفافة لإظهار الخلفية والعلامة المائية */
    .kpi-card {{
        background: rgba(255, 255, 255, 0.88);
        backdrop-filter: blur(8px);
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 6px 20px rgba(30, 27, 75, 0.08);
        border-right: 6px solid #2563EB;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 10px;
    }}
    .kpi-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 14px 28px rgba(30, 27, 75, 0.14);
    }}
    .kpi-card.red {{ border-right-color: #DC2626; }}
    .kpi-card.green {{ border-right-color: #059669; }}
    .kpi-title {{
        font-size: 14px;
        font-weight: 700;
        color: #334155;
        margin-bottom: 6px;
    }}
    .kpi-value {{
        font-size: 30px;
        font-weight: 800;
        color: #0F172A;
        direction: ltr;
        text-align: right;
    }}
    .kpi-badge {{
        display: inline-block;
        padding: 3px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        margin-top: 8px;
    }}
    .badge-blue {{ background: #DBEAFE; color: #1E40AF; }}
    .badge-red {{ background: #FEE2E2; color: #991B1B; }}
    .badge-green {{ background: #D1FAE5; color: #065F46; }}

    /* تحسين القائمة الجانبية */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #FFFFFF 0%, #F5F3FF 100%);
        border-left: 1px solid #DDD6FE;
        direction: rtl;
        text-align: right;
    }}

    /* تحسين أزرار التحميل */
    .stDownloadButton > button {{
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 10px 16px !important;
        border: none !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08) !important;
        transition: all 0.2s ease !important;
    }}
    .stDownloadButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 18px rgba(0,0,0,0.16) !important;
    }}
</style>
""", unsafe_allow_html=True)

# --- الهيدر العلوي ---
st.markdown("""
<div class="hero-banner">
    <div>
        <div class="hero-title">🧪 منظومة المحاكاة الذكية وحسابات التحضير المختبري</div>
        <div class="hero-subtitle">تصنيع المتراكب النانوي المغناطيسي <b>Fe₃O₄@SiO₂ - Humic Acid</b> لإزالة الملوثات الناشئة من المياه الصناعية</div>
    </div>
    <div class="researcher-badge">✨ إعداد الباحثة: صفا</div>
</div>
""", unsafe_allow_html=True)

# --- القائمة الجانبية ---
with st.sidebar:
    st.markdown("### ⚙️ إعدادات التجربة والتحضير")
    st.markdown("---")
    ratio_str = st.radio(
        "النسبة المولية (Fe²⁺ : Fe³⁺):",
        options=["1:1", "1:2"],
        format_func=lambda x: "🔹 نسبة 1 : 1 (تعويض الأكسدة)" if x == "1:1" else "🔸 نسبة 1 : 2 (النسبة القياسية)"
    )
    vol_ml = st.number_input("الحجم الكلي للمحلول (mL):", min_value=5.0, max_value=5000.0, value=100.0, step=10.0)
    total_conc = st.number_input("التركيز المولاري الكلي (M):", min_value=0.01, max_value=5.0, value=0.20, step=0.05)

    st.markdown("---")
    st.markdown("### 🔬 ظروف محاكاة الامتزاز")
    sim_time_max = st.slider("زمن التلامس الأقصى (دقيقة):", min_value=30, max_value=240, value=120, step=15)
    target_ph = st.slider("درجة الحموضة المستهدفة (pH):", min_value=2.0, max_value=11.0, value=5.5, step=0.5)

# --- الحسابات الكيميائية ---
mw_fe2, mw_fe3, mw_fe3o4 = 198.81, 270.30, 231.53
vol_L = vol_ml / 1000.0

if ratio_str == "1:1":
    conc_fe2 = total_conc * 0.5
    conc_fe3 = total_conc * 0.5
    yield_factor = 0.94
else:
    conc_fe2 = total_conc * (1.0 / 3.0)
    conc_fe3 = total_conc * (2.0 / 3.0)
    yield_factor = 1.00

mass_fe2 = conc_fe2 * vol_L * mw_fe2
mass_fe3 = conc_fe3 * vol_L * mw_fe3
theoretical_mass = min(conc_fe2 * vol_L, (conc_fe3 * vol_L) / 2.0) * mw_fe3o4

# --- بطاقات الأوزان الفخمة (KPI Cards) ---
st.markdown("### ⚖️ الأوزان المطلوبة للتحضير المختبري")
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">كلوريد الحديد الثنائي (FeCl₂·4H₂O)</div>
        <div class="kpi-value">{mass_fe2:.3f} g</div>
        <span class="kpi-badge badge-blue">التركيز المولاري: {conc_fe2:.3f} M</span>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="kpi-card red">
        <div class="kpi-title">كلوريد الحديد الثلاثي (FeCl₃·6H₂O)</div>
        <div class="kpi-value">{mass_fe3:.3f} g</div>
        <span class="kpi-badge badge-red">التركيز المولاري: {conc_fe3:.3f} M</span>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="kpi-card green">
        <div class="kpi-title">الناتج النظري المتوقع (Fe₃O₄)</div>
        <div class="kpi-value">{theoretical_mass:.3f} g</div>
        <span class="kpi-badge badge-green">النسبة المعتمدة: {ratio_str}</span>
    </div>
    """, unsafe_allow_html=True)

# --- حسابات المحاكاة ---
time = np.linspace(0, sim_time_max, sim_time_max + 1)
k2 = 0.0015
ph_efficiency_mod = np.exp(-0.5 * ((target_ph - 5.5) / 3.5) ** 2)
eff_scale = yield_factor * (0.75 + 0.25 * ph_efficiency_mod)

qt_bare = (k2 * ((45.0 * eff_scale)**2) * time) / (1 + k2 * (45.0 * eff_scale) * time)
qt_sio2 = (k2 * ((60.0 * eff_scale)**2) * time) / (1 + k2 * (60.0 * eff_scale) * time)
qt_ha = (k2 * ((135.0 * eff_scale)**2) * time) / (1 + k2 * (135.0 * eff_scale) * time)

df_kinetics = pd.DataFrame({
    "Time_min": time,
    "qt_Bare_Fe3O4_mg_g": np.round(qt_bare, 2),
    "qt_Fe3O4_SiO2_mg_g": np.round(qt_sio2, 2),
    "qt_Fe3O4_SiO2_HA_mg_g": np.round(qt_ha, 2)
})

ph_values = np.arange(2, 12, 1)
removal_ph = (96.5 * yield_factor) * np.exp(-0.5 * ((ph_values - 5.5) / 2.8) ** 2)
df_ph = pd.DataFrame({"pH": ph_values, "Removal_Efficiency_Percent": np.round(removal_ph, 2)})

ce_values = np.linspace(5, 200, 40)
q_max, k_L = 148.0 * eff_scale, 0.045
qe_langmuir = (q_max * k_L * ce_values) / (1 + k_L * ce_values)
df_isotherm = pd.DataFrame({"Equilibrium_Conc_Ce_mg_L": np.round(ce_values, 2), "Adsorption_Capacity_qe_mg_g": np.round(qe_langmuir, 2)})

# --- التبويبات التفاعلية ---
st.markdown("<br>", unsafe_allow_html=True)
tab1, tab2, tab3 = st.tabs(["📊 الرسوم البيانية التفاعلية", "📋 جداول البيانات المحسوبة", "🧪 خطوات العمل المختبري"])

with tab1:
    fig_plotly = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            f"1. مقارنة أوزان الأملاح المطلوبة (نسبة {ratio_str})",
            "2. حركية الامتزاز عبر الزمن (Pseudo-Second-Order)",
            "3. تأثير درجة الحموضة (pH) على كفاءة الإزالة",
            "4. منحنى الاتزان لانغموير (Langmuir Isotherm)"
        ),
        vertical_spacing=0.16,
        horizontal_spacing=0.10
    )

    fig_plotly.add_trace(
        go.Bar(
            x=["FeCl₂·4H₂O (ثنائي)", "FeCl₃·6H₂O (ثلاثي)"],
            y=[round(mass_fe2, 3), round(mass_fe3, 3)],
            text=[f"{mass_fe2:.3f} g", f"{mass_fe3:.3f} g"],
            textposition="outside",
            marker_color=["#2563EB", "#DC2626"],
            width=0.4,
            name="الوزن (g)"
        ),
        row=1, col=1
    )

    fig_plotly.add_trace(go.Scatter(x=df_kinetics["Time_min"], y=df_kinetics["qt_Fe3O4_SiO2_HA_mg_g"], mode="lines", name="Fe₃O₄@SiO₂-HA (النهائي)", line=dict(color="#059669", width=3)), row=1, col=2)
    fig_plotly.add_trace(go.Scatter(x=df_kinetics["Time_min"], y=df_kinetics["qt_Fe3O4_SiO2_mg_g"], mode="lines", name="Fe₃O₄@SiO₂", line=dict(color="#2563EB", width=2, dash="dash")), row=1, col=2)
    fig_plotly.add_trace(go.Scatter(x=df_kinetics["Time_min"], y=df_kinetics["qt_Bare_Fe3O4_mg_g"], mode="lines", name="Bare Fe₃O₄", line=dict(color="#7C3AED", width=2, dash="dot")), row=1, col=2)

    fig_plotly.add_trace(go.Scatter(x=df_ph["pH"], y=df_ph["Removal_Efficiency_Percent"], mode="lines+markers", name="كفاءة الإزالة (%)", line=dict(color="#D97706", width=3), marker=dict(size=8), fill="tozeroy", fillcolor="rgba(217, 119, 6, 0.12)"), row=2, col=1)

    fig_plotly.add_trace(go.Scatter(x=df_isotherm["Equilibrium_Conc_Ce_mg_L"], y=df_isotherm["Adsorption_Capacity_qe_mg_g"], mode="lines", name="سعة الامتزاز qe", line=dict(color="#4F46E5", width=3), fill="tozeroy", fillcolor="rgba(79, 70, 229, 0.12)"), row=2, col=2)

    fig_plotly.update_yaxes(title_text="الوزن (g)", range=[0, max(mass_fe2, mass_fe3)*1.3], row=1, col=1)
    fig_plotly.update_xaxes(title_text="الزمن (دقيقة)", row=1, col=2)
    fig_plotly.update_yaxes(title_text="السعة qt (mg/g)", row=1, col=2)
    fig_plotly.update_xaxes(title_text="pH المحلول", row=2, col=1)
    fig_plotly.update_yaxes(title_text="الإزالة (%)", range=[0, 110], row=2, col=1)
    fig_plotly.update_xaxes(title_text="التركيز Ce (mg/L)", row=2, col=2)
    fig_plotly.update_yaxes(title_text="السعة qe (mg/g)", row=2, col=2)

    # إضافة علامة مائية خفيفة داخل المخطط التفاعلي باسم صفا
    fig_plotly.add_annotation(
        text="صفا",
        xref="paper", yref="paper",
        x=0.5, y=0.5,
        showarrow=False,
        font=dict(size=54, color="rgba(30, 58, 138, 0.08)", family="Cairo, sans-serif"),
        textangle=-20
    )

    fig_plotly.update_layout(
        height=720,
        template="plotly_white",
        paper_bgcolor="rgba(255,255,255,0.88)",
        plot_bgcolor="rgba(248,250,252,0.85)",
        font=dict(family="Cairo, sans-serif", size=12),
        legend=dict(orientation="h", yanchor="bottom", y=1.04, xanchor="center", x=0.5),
        margin=dict(t=80, b=40, l=40, r=40)
    )
    st.plotly_chart(fig_plotly, use_container_width=True)

with tab2:
    st.markdown("#### جدول حركية الامتزاز عبر الزمن")
    st.dataframe(df_kinetics, use_container_width=True, height=260)
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        st.markdown("#### تأثير درجة الحموضة (pH)")
        st.dataframe(df_ph, use_container_width=True, height=240)
    with col_t2:
        st.markdown("#### بيانات اتزان لانغموير (Langmuir)")
        st.dataframe(df_isotherm, use_container_width=True, height=240)

with tab3:
    st.info(f"""
    **وصفة التحضير السريعة حسب مدخلاتك الحالية (نسبة {ratio_str} | حجم {vol_ml} mL):**
    1. اوزن بدقة **{mass_fe2:.3f} غرام** من كلوريد الحديد الثنائي ($\text{{FeCl}}_2 \cdot 4\text{{H}}_2\text{{O}}$) و **{mass_fe3:.3f} غرام** من كلوريد الحديد الثلاثي ($\text{{FeCl}}_3 \cdot 6\text{{H}}_2\text{{O}}$).
    2. أذب الملحين في نصف كمية الماء المقطر منزوع الأكسجين مع التحريك المستمر والتسخين إلى **$75^\circ\text{{C}}$**.
    3. أضف محلول الأمونيا المركز ($\text{{NH}}_4\text{{OH}}$) بالتنقيط حتى يتكون راسب أسود كثيف عند $\text{{pH}} \approx 10.5$.
    4. افصل الراسب بالمغناطيس، اغسله 4 مرات بالماء المقطر ومرة بالإيثانول، ثم جففه لتحصل على حوالي **{theoretical_mass:.3f} غرام** من $\text{{Fe}}_3\text{{O}}_4$.
    """)

# --- قسم التحميل والحفظ ---
st.markdown("---")
st.markdown("### 💾 تصدير وحفظ نتائج البحث")

# توليد صورة عالية الدقة للتنزيل عبر Matplotlib
fig_static, axes = plt.subplots(2, 2, figsize=(11, 7.5), dpi=200)
fig_static.subplots_adjust(hspace=0.42, wspace=0.28)
bars = axes[0, 0].bar(["FeCl2·4H2O\n(Fe2+)", "FeCl3·6H2O\n(Fe3+)"], [mass_fe2, mass_fe3], color=["#2563EB", "#DC2626"], width=0.4)
axes[0, 0].set_title(f"1. Required Salt Masses (Ratio {ratio_str})", fontweight="bold")
axes[0, 0].set_ylabel("Mass (g)")
axes[0, 0].set_ylim(0, max(mass_fe2, mass_fe3) * 1.28)
for bar in bars:
    yval = bar.get_height()
    axes[0, 0].text(bar.get_x() + bar.get_width()/2, yval + max(mass_fe2, mass_fe3)*0.03, f"{yval:.3f} g", ha="center", fontweight="bold")

axes[0, 1].plot(df_kinetics["Time_min"], df_kinetics["qt_Fe3O4_SiO2_HA_mg_g"], label="Fe3O4@SiO2-HA (Final)", color="#059669", lw=2.3)
axes[0, 1].plot(df_kinetics["Time_min"], df_kinetics["qt_Fe3O4_SiO2_mg_g"], label="Fe3O4@SiO2", color="#2563EB", ls="--")
axes[0, 1].plot(df_kinetics["Time_min"], df_kinetics["qt_Bare_Fe3O4_mg_g"], label="Bare Fe3O4", color="#7C3AED", ls=":")
axes[0, 1].set_title("2. Adsorption Kinetics (Contact Time)", fontweight="bold")
axes[0, 1].set_xlabel("Time (min)")
axes[0, 1].set_ylabel("Capacity qt (mg/g)")
axes[0, 1].legend()

axes[1, 0].plot(df_ph["pH"], df_ph["Removal_Efficiency_Percent"], marker="o", color="#D97706", lw=2)
axes[1, 0].set_title("3. Effect of Solution pH", fontweight="bold")
axes[1, 0].set_xlabel("Solution pH")
axes[1, 0].set_ylabel("Removal Efficiency (%)")
axes[1, 0].set_ylim(0, 108)

axes[1, 1].plot(df_isotherm["Equilibrium_Conc_Ce_mg_L"], df_isotherm["Adsorption_Capacity_qe_mg_g"], color="#4F46E5", lw=2.3)
axes[1, 1].set_title("4. Langmuir Adsorption Isotherm", fontweight="bold")
axes[1, 1].set_xlabel("Equilibrium Conc. Ce (mg/L)")
axes[1, 1].set_ylabel("Capacity qe (mg/g)")
for ax in axes.flat:
    ax.grid(True, ls="--", alpha=0.4)

dcol1, dcol2, dcol3 = st.columns(3)
img_buf = io.BytesIO()
fig_static.savefig(img_buf, format="png", dpi=300, bbox_inches="tight")
plt.close(fig_static)

dcol1.download_button(
    "🖼️ تحميل المخططات كصورة عالية الدقة (PNG)",
    data=img_buf.getvalue(),
    file_name=f"Charts_Safa_{ratio_str.replace(':', '-')}.png",
    mime="image/png",
    use_container_width=True
)

excel_buf = io.BytesIO()
with pd.ExcelWriter(excel_buf, engine="openpyxl") as writer:
    pd.DataFrame([{"Researcher": "صفا", "Ratio": ratio_str, "Volume_mL": vol_ml, "Total_Conc_M": total_conc, "FeCl2_4H2O_g": round(mass_fe2, 3), "FeCl3_6H2O_g": round(mass_fe3, 3), "Theoretical_Fe3O4_g": round(theoretical_mass, 3)}]).to_excel(writer, sheet_name="Lab_Prep", index=False)
    df_kinetics.to_excel(writer, sheet_name="Kinetics", index=False)
    df_ph.to_excel(writer, sheet_name="pH_Effect", index=False)
    df_isotherm.to_excel(writer, sheet_name="Langmuir", index=False)

dcol2.download_button(
    "📊 تصدير جميع الجداول إلى Excel (.xlsx)",
    data=excel_buf.getvalue(),
    file_name=f"Research_Data_Safa_{ratio_str.replace(':', '-')}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    use_container_width=True
)

report_txt = (
    "==============================================================\n"
    "إعداد الباحثة: صفا\n"
    f"تقرير حسابات تحضير Fe3O4 (النسبة {ratio_str})\n"
    "==============================================================\n"
    f"الحجم الكلي: {vol_ml} mL | التركيز الكلي: {total_conc} M\n"
    f"1. وزن كلوريد الحديد الثنائي (FeCl2.4H2O): {mass_fe2:.3f} g\n"
    f"2. وزن كلوريد الحديد الثلاثي (FeCl3.6H2O): {mass_fe3:.3f} g\n"
    f"3. الناتج النظري المتوقع من Fe3O4: {theoretical_mass:.3f} g\n"
    "==============================================================\n"
)
dcol3.download_button(
    "📄 حفظ تقرير الأوزان المختبرية (.txt)",
    data=report_txt.encode("utf-8"),
    file_name=f"Lab_Recipe_Safa_{ratio_str.replace(':', '-')}.txt",
    mime="text/plain",
    use_container_width=True
)

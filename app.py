import streamlit as st
import pandas as pd
import json
from data import STUDENTS

# ─── Page config ───────────────────────────────────────────
st.set_page_config(
    page_title="探究大図鑑 | みんなの探究を探そう",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS ───────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&family=Noto+Serif+JP:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Noto Sans JP', sans-serif;
}

/* Hide default header */
#MainMenu, header, footer { visibility: hidden; }
.block-container { padding-top: 1.5rem; max-width: 1200px; }

/* Hero banner */
.hero-banner {
    background: linear-gradient(135deg, #05705a 0%, #0a9e7e 50%, #1db89a 100%);
    color: white;
    padding: 40px 48px 36px;
    border-radius: 12px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '🔬';
    position: absolute;
    right: 40px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 96px;
    opacity: 0.12;
}
.hero-title {
    font-family: 'Noto Serif JP', serif;
    font-size: 32px;
    font-weight: 600;
    margin: 0 0 8px;
    letter-spacing: 0.05em;
}
.hero-sub {
    font-size: 14px;
    opacity: 0.88;
    line-height: 1.7;
    max-width: 580px;
    margin: 0;
}
.hero-stats {
    display: flex;
    gap: 36px;
    margin-top: 24px;
}
.hero-stat-num { font-size: 28px; font-weight: 700; line-height: 1; }
.hero-stat-lbl { font-size: 11px; opacity: 0.72; letter-spacing: 0.06em; margin-top: 3px; }

/* Student card */
.student-card {
    background: white;
    border: 1px solid #e8e6e1;
    border-radius: 10px;
    padding: 20px 22px;
    margin-bottom: 14px;
    cursor: pointer;
    transition: box-shadow 0.18s, transform 0.18s;
    position: relative;
}
.student-card:hover {
    box-shadow: 0 4px 20px rgba(10,158,126,0.12);
    transform: translateY(-2px);
}
.card-top { display: flex; justify-content: space-between; align-items: flex-start; }
.card-nickname {
    font-family: 'Noto Serif JP', serif;
    font-size: 18px;
    font-weight: 600;
    color: #18181a;
    margin-bottom: 4px;
}
.card-grade {
    font-size: 11px;
    background: #e8f7f3;
    color: #05705a;
    padding: 3px 10px;
    border-radius: 20px;
    font-weight: 500;
}
.card-theme {
    font-size: 14px;
    font-weight: 500;
    color: #18181a;
    margin: 8px 0 6px;
    line-height: 1.5;
}
.card-fields { display: flex; flex-wrap: wrap; gap: 5px; margin: 10px 0 8px; }
.tag-field {
    font-size: 11px;
    background: #e8f7f3;
    color: #034d3e;
    padding: 2px 9px;
    border-radius: 20px;
    border: 1px solid #b8e8da;
}
.tag-org {
    font-size: 11px;
    background: #e8f1fb;
    color: #0c447c;
    padding: 2px 9px;
    border-radius: 20px;
    border: 1px solid #b5d4f4;
}
.tag-kw {
    font-size: 11px;
    background: #f8f7f3;
    color: #48484e;
    padding: 2px 9px;
    border-radius: 20px;
    border: 1px solid #e2e0db;
}
.card-excerpt {
    font-size: 12.5px;
    color: #78787e;
    line-height: 1.7;
    margin-top: 8px;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}
.card-updated { font-size: 11px; color: #aeaeb5; margin-top: 10px; }

/* Detail view */
.detail-header {
    background: #f8f7f3;
    border: 1px solid #e2e0db;
    border-radius: 10px;
    padding: 28px 32px;
    margin-bottom: 20px;
}
.detail-title {
    font-family: 'Noto Serif JP', serif;
    font-size: 22px;
    font-weight: 600;
    color: #18181a;
    margin: 10px 0 16px;
    line-height: 1.4;
}
.detail-section {
    background: white;
    border: 1px solid #e2e0db;
    border-radius: 8px;
    padding: 20px 24px;
    margin-bottom: 14px;
}
.detail-section h4 {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #0a9e7e;
    margin-bottom: 10px;
    border-bottom: 1px solid #e8f7f3;
    padding-bottom: 8px;
}
.detail-section p {
    font-size: 14px;
    color: #48484e;
    line-height: 1.85;
}
.advice-box {
    background: #fffbf0;
    border-left: 4px solid #f59e0b;
    border-radius: 0 8px 8px 0;
    padding: 18px 22px;
    margin-bottom: 14px;
}
.advice-box h4 {
    font-size: 13px;
    font-weight: 700;
    color: #92400e;
    margin-bottom: 8px;
}
.advice-box p { font-size: 14px; color: #78350f; line-height: 1.85; }

/* Org badge */
.org-row { display: flex; flex-direction: column; gap: 4px; margin-top: 6px; }
.org-item {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    font-size: 13px;
    color: #48484e;
    padding: 4px 0;
    border-bottom: 1px solid #f0ede6;
}
.org-item:last-child { border-bottom: none; }
.org-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #0a9e7e;
    margin-top: 6px;
    flex-shrink: 0;
}

/* Sidebar tweaks */
.sidebar-section-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #78787e;
    margin: 18px 0 6px;
}

/* count badge */
.count-badge {
    display: inline-flex; align-items: center;
    background: #0a9e7e; color: white;
    font-size: 12px; font-weight: 500;
    padding: 3px 10px; border-radius: 20px;
    margin-left: 8px;
}

/* empty state */
.empty-state {
    text-align: center;
    padding: 60px 20px;
    color: #aeaeb5;
}
.empty-state .emoji { font-size: 48px; margin-bottom: 12px; }
.empty-state p { font-size: 14px; }
</style>
""", unsafe_allow_html=True)


# ─── State ─────────────────────────────────────────────────
if "selected_id" not in st.session_state:
    st.session_state.selected_id = None


# ─── Helpers ───────────────────────────────────────────────
def all_fields():
    out = set()
    for s in STUDENTS:
        out.update(s["fields"])
    return sorted(out)

def all_orgs():
    out = set()
    for s in STUDENTS:
        for o in s["orgs"]:
            out.add(o["name"].split("（")[0].split("/")[0].strip())
    return sorted(out)

def all_keywords():
    out = set()
    for s in STUDENTS:
        out.update(s.get("keywords", []))
    return sorted(out)

def filter_students(query, fields, keywords, grade):
    results = []
    for s in STUDENTS:
        if grade != "すべて" and s["grade"] != grade:
            continue
        if fields:
            if not any(f in s["fields"] for f in fields):
                continue
        if keywords:
            if not any(k in s.get("keywords", []) for k in keywords):
                continue
        if query:
            q = query.lower()
            blob = " ".join([
                s["nickname"], s["theme"],
                " ".join(s["fields"]),
                s.get("content", ""),
                s.get("motivation", ""),
                s.get("advice", ""),
                " ".join(s.get("keywords", [])),
            ]).lower()
            if q not in blob:
                continue
        results.append(s)
    return results


# ─── Sidebar ───────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 12px 0 18px;">
        <div style="font-size:36px;">🔬</div>
        <div style="font-family:'Noto Serif JP',serif; font-size:17px; font-weight:600; color:#05705a; margin-top:4px;">探究大図鑑</div>
        <div style="font-size:11px; color:#78787e; margin-top:2px;">みんなの探究を探そう</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">🔍 キーワード検索</div>', unsafe_allow_html=True)
    query = st.text_input("", placeholder="例：AED、看護、広島...", label_visibility="collapsed")

    st.markdown('<div class="sidebar-section-label">📚 探究分野</div>', unsafe_allow_html=True)
    sel_fields = st.multiselect("", all_fields(), label_visibility="collapsed", placeholder="分野を選択...")

    st.markdown('<div class="sidebar-section-label">🏷️ キーワード・タグ</div>', unsafe_allow_html=True)
    sel_keywords = st.multiselect("", all_keywords(), label_visibility="collapsed", placeholder="タグを選択...")

    st.markdown('<div class="sidebar-section-label">🎓 学年</div>', unsafe_allow_html=True)
    sel_grade = st.selectbox("", ["すべて", "高校1年生", "高校2年生", "高校3年生"], label_visibility="collapsed")

    st.markdown("---")
    if st.button("🔄 フィルターをリセット", use_container_width=True):
        st.rerun()

    if st.session_state.selected_id:
        st.markdown("---")
        if st.button("← 一覧に戻る", use_container_width=True, type="primary"):
            st.session_state.selected_id = None
            st.rerun()


# ─── Detail View ───────────────────────────────────────────
if st.session_state.selected_id:
    student = next((s for s in STUDENTS if s["id"] == st.session_state.selected_id), None)
    if student:
        st.markdown(f"""
        <div class="detail-header">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:10px;">
                <div>
                    <span class="card-grade">{student['grade']}</span>
                    <div class="detail-title">「{student['theme']}」</div>
                    <div style="font-family:'Noto Serif JP',serif; font-size:22px; color:#05705a; font-weight:600; margin-bottom:12px;">{student['nickname']}</div>
                </div>
                <div style="text-align:right; font-size:11px; color:#aeaeb5; line-height:1.8;">
                    初回執筆日：{student.get('created', '—')}<br>
                    最終更新日：{student.get('updated', '—')}
                </div>
            </div>
            <div style="display:flex; flex-wrap:wrap; gap:5px; margin-top:4px;">
                {''.join(f'<span class="tag-field">{f}</span>' for f in student["fields"])}
                {''.join(f'<span class="tag-kw">{k}</span>' for k in student.get("keywords", []))}
            </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns([3, 2])

        with col1:
            # 探究内容
            st.markdown(f"""
            <div class="detail-section">
                <h4>📌 探究テーマ・内容</h4>
                <p>{student.get('content', '')}</p>
            </div>
            """, unsafe_allow_html=True)

            # 動機
            st.markdown(f"""
            <div class="detail-section">
                <h4>💡 探究を始めた動機</h4>
                <p>{student.get('motivation', '')}</p>
            </div>
            """, unsafe_allow_html=True)

            # 成果
            if student.get('results'):
                st.markdown(f"""
                <div class="detail-section">
                    <h4>🏆 成果</h4>
                    <p>{student['results']}</p>
                </div>
                """, unsafe_allow_html=True)

            # 展望
            if student.get('future'):
                st.markdown(f"""
                <div class="detail-section">
                    <h4>🔭 今後の展望</h4>
                    <p>{student['future']}</p>
                </div>
                """, unsafe_allow_html=True)

        with col2:
            # 協力機関
            orgs_html = "".join(
                f'<div class="org-item"><div class="org-dot"></div><div><b>{o["name"]}</b><br>'
                f'<span style="font-size:11px;color:#aeaeb5;">{o.get("place","")}</span></div></div>'
                for o in student["orgs"]
            )
            st.markdown(f"""
            <div class="detail-section">
                <h4>🤝 探究協力機関・協力者</h4>
                <div class="org-row">{orgs_html}</div>
            </div>
            """, unsafe_allow_html=True)

            # アドバイス
            if student.get('advice'):
                st.markdown(f"""
                <div class="advice-box">
                    <h4>💬 こんな悩みをこう解決！</h4>
                    <p>{student['advice']}</p>
                </div>
                """, unsafe_allow_html=True)

            # 探究考えている方へ
            if student.get('message'):
                st.markdown(f"""
                <div class="advice-box" style="background:#f0f9ff; border-left-color:#0a9e7e;">
                    <h4 style="color:#05705a;">📣 探究を考えている方へ</h4>
                    <p style="color:#034d3e;">{student['message']}</p>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("---")
        if st.button("← 一覧に戻る", key="back_bottom"):
            st.session_state.selected_id = None
            st.rerun()

# ─── List View ─────────────────────────────────────────────
else:
    # Hero
    total = len(STUDENTS)
    fields_count = len(all_fields())
    orgs_count = sum(len(s["orgs"]) for s in STUDENTS)
    st.markdown(f"""
    <div class="hero-banner">
        <div class="hero-title">探究大図鑑</div>
        <div class="hero-sub">みんなの探究活動を探そう。分野・協力機関・キーワードから気になる探究を見つけて、自分の探究のヒントに。</div>
        <div class="hero-stats">
            <div>
                <div class="hero-stat-num">{total}</div>
                <div class="hero-stat-lbl">掲載件数</div>
            </div>
            <div>
                <div class="hero-stat-num">{fields_count}</div>
                <div class="hero-stat-lbl">探究分野</div>
            </div>
            <div>
                <div class="hero-stat-num">{orgs_count}</div>
                <div class="hero-stat-lbl">協力機関・協力者</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Filter
    results = filter_students(query, sel_fields, sel_keywords, sel_grade)

    st.markdown(
        f'<div style="font-size:14px; color:#48484e; margin-bottom:16px;">'
        f'検索結果<span class="count-badge">{len(results)} 件</span></div>',
        unsafe_allow_html=True
    )

    if not results:
        st.markdown("""
        <div class="empty-state">
            <div class="emoji">🔍</div>
            <p>条件に一致する探究が見つかりませんでした。<br>フィルターを変更してみてください。</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        cols = st.columns(2)
        for i, s in enumerate(results):
            col = cols[i % 2]
            with col:
                fields_tags = "".join(f'<span class="tag-field">{f}</span>' for f in s["fields"][:4])
                org_tags = "".join(
                    f'<span class="tag-org">{o["name"].split("（")[0][:16]}</span>'
                    for o in s["orgs"][:2]
                )
                kw_tags = "".join(f'<span class="tag-kw">{k}</span>' for k in s.get("keywords", [])[:3])

                card_html = f"""
                <div class="student-card">
                    <div class="card-top">
                        <div class="card-nickname">{s['nickname']}</div>
                        <span class="card-grade">{s['grade']}</span>
                    </div>
                    <div class="card-theme">「{s['theme']}」</div>
                    <div class="card-fields">{fields_tags}{org_tags}{kw_tags}</div>
                    <div class="card-excerpt">{s.get('content','')[:100]}…</div>
                    <div class="card-updated">更新：{s.get('updated','—')}</div>
                </div>
                """
                st.markdown(card_html, unsafe_allow_html=True)
                if st.button(f"詳細を見る →", key=f"btn_{s['id']}", use_container_width=True):
                    st.session_state.selected_id = s["id"]
                    st.rerun()

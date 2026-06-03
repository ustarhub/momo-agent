# -*- coding: utf-8 -*-
"""Momo 多代理人後台"""
import streamlit as st
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generator import produce, list_agents, load_agent, LENGTH_MODES
from trainer import train_agent, DB_AVAILABLE

st.set_page_config(page_title='Momo v16', page_icon='🔥', layout='wide')

# ─── 密碼保護(可選)─────────────
APP_PASSWORD = st.secrets.get('APP_PASSWORD', '') if hasattr(st, 'secrets') else ''
try:
    APP_PASSWORD = st.secrets.get('APP_PASSWORD', '')
except Exception:
    APP_PASSWORD = ''

if APP_PASSWORD:
    if 'authed' not in st.session_state:
        st.session_state['authed'] = False
    if not st.session_state['authed']:
        pwd = st.text_input('密碼', type='password')
        if st.button('進入'):
            if pwd == APP_PASSWORD:
                st.session_state['authed'] = True
                st.rerun()
            else:
                st.error('密碼錯誤')
        st.stop()

# 自訂 CSS — 主文 vs 留言視覺
st.markdown("""
<style>
.main-post {
    background: linear-gradient(135deg, #fff5f5 0%, #ffe0e0 100%);
    border-left: 6px solid #ff4757;
    padding: 20px 24px;
    border-radius: 8px;
    font-size: 16px;
    line-height: 1.8;
    margin: 8px 0;
    white-space: pre-wrap;
    font-family: "PingFang TC", "Microsoft JhengHei", sans-serif;
}
.self-comment {
    background: #fff8e1;
    border-left: 4px solid #ff9800;
    padding: 10px 16px;
    border-radius: 6px;
    margin: 4px 0;
    font-size: 14px;
    color: #5d4037;
}
.others-wrap {
    background: #f5f5f5;
    border-radius: 6px;
    padding: 8px 12px;
    margin: 4px 0;
}
.others-item {
    padding: 6px 10px;
    margin: 4px 0;
    background: white;
    border-radius: 4px;
    font-size: 13px;
    color: #555;
    border-left: 3px solid #bdbdbd;
}
.variant-header {
    color: #ff4757;
    font-weight: 700;
    font-size: 18px;
    margin-bottom: 6px;
}
</style>
""", unsafe_allow_html=True)

st.title('🔥 Momo v16 — 敘事收尾 vs 真 CTA 分清')

agents = list_agents()
col_a, col_b = st.columns([3, 1])
with col_a:
    selected = st.selectbox('代理人',
        agents,
        format_func=lambda n: (f"{n} — {(load_agent(n) or {}).get('niche','')}"
                                f" ({(load_agent(n) or {}).get('sample_count',0)} 則語料)"))
with col_b:
    if st.button('📊 看 corpus', use_container_width=True):
        st.session_state['show_corpus'] = not st.session_state.get('show_corpus', False)

if st.session_state.get('show_corpus'):
    with st.expander(f'{selected} 的 corpus', expanded=True):
        st.json(load_agent(selected))

st.divider()
tab_gen, tab_train = st.tabs(['🎯 產出文案', '🧠 訓練新領域'])

with tab_gen:
    with st.sidebar:
        st.header('產出設定')
        product = st.text_input('產品名稱', placeholder='例:○○育髮液')
        link = st.text_input('連結', placeholder='https://...')

        agent_data = load_agent(selected) or {}
        buckets = agent_data.get('painpoint_buckets', ['基本痛點'])
        painpoint = st.selectbox('痛點主軸', buckets)
        feature = st.text_input('特色 / 賣點', placeholder='例:涼感不黏')

        st.divider()
        st.subheader('字數')
        length_mode = st.radio(
            '字數選擇',
            ['random', 'tiny', 'short', 'medium', 'long', 'xlong', 'custom'],
            format_func=lambda x: {
                'random': '🎲 完全隨機',
                'tiny': 'Tiny 20-50',
                'short': 'Short 50-100',
                'medium': 'Medium 100-200',
                'long': 'Long 200-350',
                'xlong': 'XLong 350-600',
                'custom': '✏️ 自訂目標字數',
            }[x],
            horizontal=False
        )
        custom_target = None
        if length_mode == 'custom':
            custom_target = st.slider('目標字數', 20, 800, 200, step=20)

        st.divider()
        st.subheader('✍️ 敘事收尾(主文最後一段)')
        st.caption('這是主文的「結尾敘事」,不是 CTA。CTA 在下面那欄')
        closing_style = st.selectbox(
            '收尾敘事風格',
            ['random', 'narrative_soft', 'narrative_punch', 'narrative_action', 'narrative_meta',
             'pickup', 'dare', 'regret', 'destiny', 'identity',
             'provoke', 'reverse_question', 'disclaimer', 'inner_dialogue',
             'silent', 'hashtag', 'thank', 'invite', 'promise', 'data',
             'personal', 'meme', 'minimal', 'callback', 'postscript'],
            format_func=lambda x: {
                'random': '🎲 隨機混合',
                'narrative_soft':   '🌱 抒情類(感謝/個人/postscript)',
                'narrative_punch':  '💎 金句類(身分認同/命運/後悔)',
                'narrative_action': '⚔️ 行動類(挑戰/激將/反問)',
                'narrative_meta':   '🔁 詮釋類(呼應開頭/反業配/內心戲/梗)',
                'pickup': '💎 單選 - 金句 pickup line',
                'dare':   '💎 單選 - 挑戰式',
                'regret': '💎 單選 - 後悔感',
                'destiny':'💎 單選 - 命運感',
                'identity':'💎 單選 - 身分認同',
                'provoke':'⚔️ 單選 - 激將',
                'reverse_question':'⚔️ 單選 - 反問',
                'disclaimer':'⚔️ 單選 - 反業配',
                'inner_dialogue':'⚔️ 單選 - 內心戲',
                'silent': '🪶 單選 - 沉默式',
                'hashtag': '🪶 單選 - hashtag',
                'thank': '🪶 單選 - 感謝',
                'invite': '🪶 單選 - 邀請',
                'promise': '🪶 單選 - 承諾',
                'data': '🪶 單選 - 數據',
                'personal':'🪶 單選 - 個人化',
                'meme': '🪶 單選 - 梗式',
                'minimal':'🪶 單選 - 極簡',
                'callback':'🪶 單選 - 呼應開頭',
                'postscript':'🪶 單選 - P.S 追加',
            }.get(x, x)
        )

        st.divider()
        st.subheader('🎯 真 CTA + Hashtag(主文後獨立區塊)')
        st.caption('這才是真正的 Call to Action — 行動指令 + 連結 + tag')
        force_cta = st.checkbox(
            '加上「行動 CTA + Hashtag」獨立區塊',
            value=True,
            help='主文之後加一段:🛒 立即查看 → link + 5-8 個 hashtag'
        )
        cta_style = st.selectbox(
            'CTA 風格',
            ['random', 'hot_sale', 'sincere', 'reference', 'neutral'],
            format_func=lambda x: {
                'random': '🎲 隨機混合',
                'hot_sale': '💥 Hot Sale 促購型(限時/還在猶豫/快沒貨)',
                'sincere':  '💛 真心推薦型(用過/推給你/相見恨晚)',
                'reference':'📌 參考看看型(給你參考/自己決定)',
                'neutral':  '📝 中性分享型(分享心得/希望有幫到你)',
            }[x],
            disabled=not force_cta,
        )

        st.divider()
        st.subheader('熵度')
        count = st.slider('變體數', 1, 10, 5)
        seed_use = st.checkbox('固定 seed', value=False)
        seed = st.number_input('Seed', value=42, disabled=not seed_use) if seed_use else None

        generate = st.button('🚀 產出', type='primary', use_container_width=True)

    if generate:
        if not product:
            st.error('產品名稱必填')
        else:
            if not link: link = '[請貼連結]'
            results = produce(
                selected, product, link, painpoint, feature or '溫和有感',
                structure='random', count=count, seed=seed,
                length=length_mode, custom_target=custom_target,
                closing_style=closing_style,
                force_cta_block=force_cta,
                cta_style=cta_style,
            )

            for i, r in enumerate(results, 1):
                if 'error' in r:
                    st.error(r['error'])
                    continue
                st.divider()
                col_h1, col_h2, col_h3 = st.columns([4, 1, 1])
                with col_h1:
                    st.markdown(f'<div class="variant-header">變體 {i}</div>', unsafe_allow_html=True)
                with col_h2:
                    st.metric('字數', r['char_count'])
                with col_h3:
                    st.caption(f'mode: {r["length_mode"]}')

                # 主文(大框 + 紅色強調)
                st.markdown('### 📝 主文')
                st.markdown(f'<div class="main-post">{r["post"]}</div>', unsafe_allow_html=True)
                with st.expander('📋 純文字版(複製用)'):
                    st.code(r['post'], language=None)

                # 自發補充(中等框 + 橘色)
                st.markdown('#### 🔁 自發補充(原 po 自己留)')
                st.markdown(f'<div class="self-comment">{r["self_comment"]}</div>', unsafe_allow_html=True)

                # 5 路人留言(小框 + 灰色)
                st.markdown('#### 👥 模擬路人留言 ×5')
                others_html = '<div class="others-wrap">'
                for j, c in enumerate(r['others'], 1):
                    others_html += f'<div class="others-item">👤 {j}. {c}</div>'
                others_html += '</div>'
                st.markdown(others_html, unsafe_allow_html=True)
    else:
        st.info('👈 左側填產品 + 連結,選字數,點「產出」')
        with st.expander('💡 v13 升級'):
            st.markdown("""
- ✅ **主文紅色大框** / 自發補充橘色 / 路人留言灰小框 — 視覺一眼分得開
- ✅ **字數可選**:Tiny 20-50 / Short / Medium / Long / XLong 350-600 / 完全隨機 / **自訂(滑桿 20-800)**
- ✅ **重藥鉤子** 15 種:髒話腔 / 反向激將 / 極端身體狀態 / 錢的衝擊 / 對話鉤 / 數字鉤 / 警告鉤 / 場景鉤 …
- ✅ **同義詞庫加重口味**:掉髮→禿→禿到光、油→臭油→腥油、癢→癢到出血、推薦→推爆→我用命推
- ✅ **內心戲段落**:「我:再買最後一支就好。」「腦:不要買。手:已下單。」
- ✅ 段落順序真洗牌
- ✅ 連結 8 位置隨機
""")

with tab_train:
    if not DB_AVAILABLE:
        st.warning('⚠️ 訓練新領域僅本機可用 — 雲端版連不到 threads.db。請在本機跑 trainer.py 訓練後重新部署。')
        st.stop()
    st.subheader('訓練新領域')
    st.caption('從 Threads DB 抽該 niche 素人推薦,提煉成 corpus 寫進指定 agent。')

    new_niche = st.text_input('領域名', placeholder='例:保健食品 / 母嬰用品 / 3C')
    new_kws = st.text_area('關鍵字(每行一個)', placeholder='B群\n葉黃素\n益生菌\n保健食品')
    new_voice = st.selectbox('腔調', ['自嘲共鳴型','痛點救星型','PTSD 系自嘲','貓奴自嘲腔','品牌觀察家','權威專家','可愛萌系'])
    target_agent = st.selectbox('寫入哪個 agent', ['Momo','Mom1','Mom2','Mom3'])

    if st.button('🧠 開始訓練', type='primary'):
        if not new_niche or not new_kws.strip():
            st.error('領域名 + 關鍵字必填')
        else:
            kws = [k.strip() for k in new_kws.strip().split('\n') if k.strip()]
            with st.spinner(f'訓練 {target_agent}({new_niche})'):
                try:
                    agent = train_agent(target_agent, new_niche, kws, voice_style=new_voice)
                    st.success(f'[OK] {target_agent} 訓練完成')
                    st.json({
                        'niche': agent['niche'],
                        'sample_count': agent['sample_count'],
                        'corpus_size': {k: len(v) for k,v in agent['corpus'].items()},
                    })
                    st.balloons()
                except Exception as e:
                    st.error(f'訓練失敗: {e}')

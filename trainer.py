# -*- coding: utf-8 -*-
"""動態訓練器 — 從 Threads DB 抽某 niche 的素人推薦,提煉 corpus 寫進 agent JSON"""
import sqlite3, json, re, os
from collections import Counter

_DEFAULT_DB = r'C:\Users\Albert\Archive\Projects\threads-crawler\data\threads.db'
DB = os.environ.get('THREADS_DB', _DEFAULT_DB)
AGENTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'agents')
DB_AVAILABLE = os.path.exists(DB)

POS_WORDS = [
    '推薦','好用','有效','有感','終於','回購','救星','改善','變好','變蓬',
    '舒服','爽','必買','用了','太愛','超推','超讚','回不去','大推','激推','安麗',
    '相見恨晚','感動','滿意','值得','驚艷','神救援','改變','救命',
]
NEG_WORDS = [
    '雷','地雷','踩雷','難用','沒效','無效','失敗','後悔','智商稅','勸退','超雷','千萬不要',
]
BIZ_USERNAME_RE = re.compile(r'(_tw$|\.tw$|official|shop|store|brand|biz)', re.I)
BIZ_CONTENT_RE = re.compile(r'(原價|特價|限時|優惠碼|折扣碼|滿\d+|現省|加碼|連結在|私訊|蝦皮|momo)')


def fetch_recommendations(keywords, min_engagement=10):
    """從 DB 撈 keywords 對應的素人推薦"""
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    qs = ','.join('?'*len(keywords))
    rows = cur.execute(f"""
    SELECT p.id, p.username, p.content,
           COALESCE(p.likes,0), COALESCE(p.replies,0), COALESCE(p.reposts,0)
    FROM posts p JOIN discoveries d ON d.post_id=p.id
    WHERE d.source_value IN ({qs}) AND p.username != 'meta.ai'
    GROUP BY p.id
    """, keywords).fetchall()
    conn.close()

    out = []
    for r in rows:
        pid, u, c, lk, rp, rs = r
        if not c: continue
        if BIZ_USERNAME_RE.search(u or ''): continue
        if BIZ_CONTENT_RE.search(c): continue
        if not any(w in c for w in POS_WORDS): continue
        if any(w in c for w in NEG_WORDS): continue
        eng = lk + rp*2 + rs*3
        if eng < min_engagement: continue
        out.append({'username': u, 'content': c, 'engagement': eng, 'lk': lk, 'rp': rp, 'rs': rs})
    return out


def extract_phrases(posts, max_per_bucket=120):
    """從 posts 提煉 corpus 元素"""
    # 把所有內容拆句
    sentences = []
    for p in posts:
        c = p['content']
        # 拆句:用標點切
        sents = re.split(r'[。!?\n,!?,…]', c)
        for s in sents:
            s = s.strip()
            if 3 <= len(s) <= 50:
                sentences.append(s)

    # 痛點場景
    pain_keywords = ['掉','落','油','屑','癢','臭','塌','乾','脫','少','變','怕','受不了','崩潰','PTSD','發瘋','一直']
    pain_neg = ['🫳','🧴','×1','本人沒','分享一個','請問','問一下']
    painpoints = []
    for s in sentences:
        if any(k in s for k in pain_keywords) and not any(p in s for p in POS_WORDS):
            if any(n in s for n in pain_neg): continue
            if 5 <= len(s) <= 50:
                painpoints.append(s)
    painpoints = list(Counter(painpoints).keys())[:max_per_bucket]

    # 使用感(質地/感官)
    sensory_kw = ['擠','塗','按','噴','涼','清爽','濃','稀','水水','油油','香味','質地','吸收','搓','起泡','觸感','綿密','滑']
    # 排除:條列、emoji 圖案、明顯求救
    sensory_neg = ['🫳','🧴','×1','推薦我','有人有','嗎','希望','拜託']
    sensory = []
    for s in sentences:
        if any(k in s for k in sensory_kw) and not any(n in s for n in sensory_neg):
            if 5 <= len(s) <= 50:
                sensory.append(s)
    sensory = list(Counter(sensory).keys())[:max_per_bucket]

    # 效果(看見改善 — 必含「變/沒/少/停/長/空/終於」之一 + 不能是求救句)
    effect_kw_strong = ['變','沒在掉','少很多','停止','長出','空的','終於','嚇到','差距','明顯','變不','變好']
    effect_neg = ['有人','拜託','希望','嗎?','求推薦','沒時間','梳完']
    effects = []
    for s in sentences:
        if any(k in s for k in effect_kw_strong) and not any(n in s for n in effect_neg):
            if 5 <= len(s) <= 50:
                effects.append(s)
    effects = list(Counter(effects).keys())[:max_per_bucket]

    # 結尾呼籲(必含 行動詞 + 長度 + 排除過短)
    cta_kw = ['推薦','拜託','歡迎','分享','救救','回購','大推','值得','試試','安麗','力推','激推','我說','回不去','必買']
    cta_neg = ['🫳','×1','本人沒','沒時間版本','分享一個我']
    ctas = []
    for s in sentences:
        if any(k in s for k in cta_kw):
            if any(n in s for n in cta_neg): continue
            if 8 <= len(s) <= 60:
                ctas.append(s)
    ctas = list(Counter(ctas).keys())[:max_per_bucket]

    return {
        'painpoints': painpoints,
        'sensory': sensory,
        'effects': effects,
        'ctas': ctas,
    }


def detect_painpoint_buckets(corpus_phrases, niche):
    """根據 niche 預設一些痛點分類"""
    NICHE_BUCKETS = {
        '頭皮髮品': ['掉髮','油頭','頭皮屑','頭皮癢','頭臭','扁塌'],
        '貓砂寵物': ['粉塵','除臭','沖馬桶','黏底','果蠅','凝結','吸水','顆粒'],
        '醫美抗老': ['鬆弛','皺紋','法令紋','凍齡','音波','電波','拉提','下垂'],
        '通用':     ['基本痛點','使用感','改善效果'],
    }
    return NICHE_BUCKETS.get(niche, NICHE_BUCKETS['通用'])


def train_agent(agent_name, niche, keywords, voice_style='自嘲共鳴型'):
    """從 keywords 訓練一個 agent"""
    print(f'訓練 {agent_name} ({niche}) — 關鍵字: {keywords}', flush=True)
    posts = fetch_recommendations(keywords)
    print(f'  撈到 {len(posts)} 則素人推薦', flush=True)
    phrases = extract_phrases(posts)
    print(f'  提煉:痛點 {len(phrases["painpoints"])} / 使用感 {len(phrases["sensory"])} / 效果 {len(phrases["effects"])} / CTA {len(phrases["ctas"])}', flush=True)

    agent = {
        'name': agent_name,
        'niche': niche,
        'voice_style': voice_style,
        'keywords': keywords,
        'sample_count': len(posts),
        'painpoint_buckets': detect_painpoint_buckets(phrases, niche),
        'corpus': phrases,
    }

    os.makedirs(AGENTS_DIR, exist_ok=True)
    path = os.path.join(AGENTS_DIR, f'{agent_name}.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(agent, f, ensure_ascii=False, indent=2)
    print(f'  [OK] 寫入 {path}', flush=True)
    return agent


if __name__ == '__main__':
    # 預先訓練 Mom1 / Mom2 / Mom3
    train_agent('Mom1', '頭皮髮品',
        ['掉髮','落髮','髮量變少','頭皮癢','頭皮屑','油頭','頭皮油','養髮液','育髮液','防掉髮洗髮精'],
        voice_style='PTSD 系自嘲')

    train_agent('Mom2', '貓砂寵物',
        ['貓砂','貓砂推薦','豆腐砂','礦砂','水晶砂','凝結砂','Pidan','毛商行','貓砂盆'],
        voice_style='貓奴自嘲腔')

    train_agent('Mom3', '醫美抗老',
        ['孫淑媚','孫淑媚 醫美','孫淑媚 醫生','孫淑媚 索夫波'],
        voice_style='品牌觀察家')

    # Momo 空白(等用戶動態訓練)
    momo = {
        'name': 'Momo',
        'niche': '通用 / 待訓練',
        'voice_style': '隨領域動態',
        'keywords': [],
        'sample_count': 0,
        'painpoint_buckets': ['基本痛點','使用感','改善效果'],
        'corpus': {'painpoints':[], 'sensory':[], 'effects':[], 'ctas':[]},
    }
    os.makedirs(AGENTS_DIR, exist_ok=True)
    with open(os.path.join(AGENTS_DIR, 'Momo.json'), 'w', encoding='utf-8') as f:
        json.dump(momo, f, ensure_ascii=False, indent=2)
    print('[OK] Momo (blank) saved')
    print('\nAll done, 4 agents ready')

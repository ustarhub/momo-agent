# -*- coding: utf-8 -*-
"""Momo v7 — 30 鉤子 × 12 結構 × 5 腔調 + 避撞機制"""
import json, os, random, time as _time, re

AGENTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'agents')

def list_agents():
    if not os.path.exists(AGENTS_DIR): return []
    return sorted([f.replace('.json','') for f in os.listdir(AGENTS_DIR) if f.endswith('.json')])

def load_agent(name):
    path = os.path.join(AGENTS_DIR, f'{name}.json')
    if not os.path.exists(path): return None
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def _rng(seed=None):
    if seed is None: seed = int(_time.time() * 1000000) % 10000000
    return random.Random(seed)

def pick(rng, lst, fallback=''):
    return rng.choice(lst) if lst else fallback

EMOJI = {
    'despair': ['🥹','😱','🫠','🫣','😭','😣','💔','🥺','😩'],
    'happy': ['✨','🫶','🥰','💞','🌟','🩷','💛'],
    'shock': ['😳','🫨','🤯','‼️'],
    'sigh': ['⋯','⋯⋯','…','...'],
    'angry': ['😤','💢','🙄','😠'],
}

def e_grp(rng, group_name='happy', n=None):
    g = EMOJI.get(group_name, EMOJI['happy'])
    if n is None: n = rng.choices([0,1,2], weights=[5,4,2])[0]
    return ''.join(rng.sample(g, min(n, len(g)))) if n > 0 else ''


SYNONYMS = {
    '推薦': ['推','推坑','推爆','大推','激推','力推','安麗'],
    '真的': ['真的','真心','說真的','不誇張','老實講','坦白說','不騙你'],
    '居然': ['居然','沒想到','竟然','我傻眼'],
    '崩潰': ['崩潰','發瘋','受不了','哭爆','直接擺爛'],
    '有效': ['有用','有感','救到我','拉回來','見效'],
    '回購': ['回購','回鍋','再買','二刷','三刷'],
    '一直': ['一直','從以前','超久','長期','總是'],
    '討厭': ['討厭','受不了','受夠','煩'],
}

def syn(rng, word):
    return pick(rng, SYNONYMS.get(word, [word]), word)

def _dollar(rng): return rng.choice([299, 399, 499, 599, 699, 799, 999, 1280, 1580])
def _days(rng): return rng.randint(14, 90)
def _ml(rng): return rng.choice([50, 100, 150, 200])
def _weeks(rng): return rng.randint(2, 8)
def _push_times(rng): return rng.randint(3, 8)
def _scene(rng): return pick(rng, ['上班前','下班後','睡前','洗完澡','約會前','運動完','吹完頭','加班後'])
def _season(rng): return pick(rng, ['春天','夏天','秋天','冬天','換季','梅雨','回南天','冷氣房整天'])
def _person(rng): return pick(rng, ['我媽','閨蜜','男友','女友','同事','妹妹','姐姐','髮型師','美容師','室友','學妹','學姐'])


# ─── 30 種鉤子 ─────────────

def h_number(rng, a, p, pp, f):
    return pick(rng, [
        f'{_days(rng)} 天 {rng.randint(3,7)} 罐 我終於不換了',
        f'第 {rng.randint(3,12)} 罐 {pp} 商品。第 {rng.randint(3,12)} 次失望',
        f'用了 {_days(rng)} 天才確定不是錯覺',
        f'我這顆頭撐過 {rng.randint(4,15)} 個品牌',
    ])

def h_question(rng, a, p, pp, f):
    return pick(rng, [
        f'你有沒有過一個瞬間 — {pp} 直接擊垮你',
        f'只有我覺得 {pp} 一直找不到救嗎',
        f'問認真的 — 你們 {pp} 用什麼解決',
        f'到底還有多少人 {pp} 卻不敢說',
    ])

def h_contrast(rng, a, p, pp, f):
    return pick(rng, [
        f'以前我笑別人說「換 X 就好」直到我自己 {pp}',
        f'本來覺得「不可能那麼神」結果真的就那麼神',
        f'我發誓我以前一定不會買這種東西',
        f'說來慚愧 我以前覺得這是智商稅',
    ])

def h_confession(rng, a, p, pp, f):
    return pick(rng, [
        '我必須先說 — 我不寫推薦文',
        '寫這篇之前我猶豫很久',
        '不接業配的我 今天破例',
        '從來不在 Threads 推產品 寫這篇是因為太爽',
        '寫給跟我一樣被坑過的人',
    ])

def h_diary(rng, a, p, pp, f):
    return pick(rng, [
        f'昨天又洗了一次 {pp} 還是回來',
        f'今天買了 {p}',
        f'寫一下這兩個月用 {p} 的記錄',
        f'剛收到 {p} 的補貨',
        f'發 {p} 的單純心得',
    ])

def h_zero(rng, a, p, pp, f):
    return pick(rng, [p, f'{p} 自用心得', f'{p} 我寫快文', f'{p} 50 天使用紀錄'])

def h_self_mock(rng, a, p, pp, f):
    return pick(rng, [
        f'資深 {pp} 仙子又來了',
        '又一篇來自不死心的人',
        f'我這個 {pp} 老靈魂',
    ])

def h_money(rng, a, p, pp, f):
    return pick(rng, [
        f'用 NT${_dollar(rng)} 解決 {rng.randint(2,5)} 年問題',
        f'省下半年的醫美錢',
        f'這 NT${_dollar(rng)} 我終於花得不冤',
    ])

def h_warning(rng, a, p, pp, f):
    return pick(rng, [
        f'寫給跟我一樣 {pp} 卻假裝沒事的人',
        f'這篇可能不好聽 但你需要看',
        f'{pp} 的人 先放下手機',
    ])

def h_dialogue(rng, a, p, pp, f):
    who = _person(rng)
    return pick(rng, [
        f'{who} 前天跟我說 —— 「你 {pp} 怎麼還沒處理」',
        f'{who} 盯著我頭看 5 秒 ——',
        f'昨天 {who} 問我:「{pp} 多久了」我答不出來',
    ])

def h_season(rng, a, p, pp, f):
    """季節鉤"""
    s = _season(rng)
    return pick(rng, [
        f'{s} 又開始 {pp},去年同期我也是',
        f'每到 {s} {pp} 就回來,今年我終於有解',
        f'{s} 進來,皮膚跟頭皮都在崩',
    ])

def h_borrow_fame(rng, a, p, pp, f):
    """借勢鉤"""
    return pick(rng, [
        f'最近 {pp} 話題又紅,我也想試試',
        f'看到網路又在討論 {pp},分享我用 {p} 的經驗',
        f'前陣子明星又被問 {pp},我這顆頭也有故事',
    ])

def h_failure(rng, a, p, pp, f):
    """失敗自爆鉤"""
    return pick(rng, [
        f'我這顆頭被坑過 {rng.randint(3,10)} 次,寫給跟我一樣的',
        f'我列一下踩過的雷,看看你中幾條',
        f'我以為這輩子 {pp} 就這樣了',
    ])

def h_lesson(rng, a, p, pp, f):
    """教訓型"""
    return pick(rng, [
        f'我跟你說,真的不要再相信 X X 那一套',
        f'用過 {rng.randint(5,15)} 罐才搞懂的事',
        f'貴的不一定好 我用過 ${rng.randint(1500,3000)} 的也沒救',
    ])

def h_reverse(rng, a, p, pp, f):
    """倒敘鉤"""
    return pick(rng, [
        f'結論先寫:{p} 我會繼續用',
        f'三個月後的我:回購了',
        f'先說結果 — 排水孔現在是乾淨的',
    ])

def h_scene(rng, a, p, pp, f):
    s = _scene(rng)
    return pick(rng, [
        f'{s},我又看了一眼鏡子',
        f'{s} 是我發瘋的高峰',
        f'每天 {s} 都在挣扎',
    ])

def h_compare_self(rng, a, p, pp, f):
    """自我對照"""
    return pick(rng, [
        f'拍了 {rng.randint(3,8)} 個月的對比照,我自己嚇到',
        f'去年同期跟現在 簡直不同人',
        f'頭頂從 {pp} 到正常,只用了 {_weeks(rng)} 週',
    ])

def h_anti_ad(rng, a, p, pp, f):
    """反業配揭穿"""
    return pick(rng, [
        f'業配腔都這樣寫:「相見恨晚」我說我的真話 —',
        f'網紅推的我都試過 我說哪個是真的',
        f'我不寫業配,但這個 {p} 真的要講',
    ])

def h_one_word(rng, a, p, pp, f):
    """單字鉤"""
    return pick(rng, [
        '崩潰。',
        '靠。',
        '哭了。',
        '終於。',
        '救命。',
        '我死了。',
    ])

def h_imperative(rng, a, p, pp, f):
    """命令式"""
    return pick(rng, [
        f'立刻停手,先看 {p}',
        f'看到這篇先收藏',
        f'你買洗髮精之前 先讀這篇',
    ])

def h_storytell(rng, a, p, pp, f):
    """故事感"""
    who = _person(rng)
    return pick(rng, [
        f'{who} 跟我去逛開架,看到 {p}',
        f'認識 {rng.randint(3,15)} 年的朋友推了 {p}',
        f'前同事跟我說:你還在用 X X?',
    ])

def h_status(rng, a, p, pp, f):
    """狀態貼"""
    return pick(rng, [
        f'狀態:剛洗完頭,排水孔乾淨到嚇人',
        f'狀態:用 {p} 第 {_weeks(rng)} 週',
        f'狀態:又一次回購',
    ])

def h_meme(rng, a, p, pp, f):
    """梗式"""
    return pick(rng, [
        f'別人:{pp} 嗎? 我:對',
        f'治療 {pp} 的人 vs 沒治療的人',
        f'2024 的我 vs 2026 的我',
    ])

def h_complaint(rng, a, p, pp, f):
    """純抱怨"""
    return pick(rng, [
        f'幹 {pp} 又回來了',
        f'又洗頭又掉,煩死',
        f'到底什麼時候要好',
    ])

def h_curious(rng, a, p, pp, f):
    """好奇"""
    return pick(rng, [
        f'有沒有人也試過 {p}',
        f'問一下用 {p} 的姐妹',
        f'這款 {p} 在脆上紅嗎',
    ])

def h_announcement(rng, a, p, pp, f):
    """宣告"""
    return pick(rng, [
        f'公告:我退出 {pp} 戰場',
        f'宣布:本人不再 {pp}',
        f'分享:我找到救星 {p}',
    ])

def h_letter(rng, a, p, pp, f):
    """信件感"""
    return pick(rng, [
        f'寫給三年前的我:不要再買 X 了',
        f'親愛的 {pp} 戰友',
        f'這封是給跟我一樣的人 ——',
    ])

def h_data(rng, a, p, pp, f):
    """數據型"""
    return pick(rng, [
        f'用過 {rng.randint(8,20)} 款,只有 {rng.randint(1,3)} 款撐下去',
        f'花了 NT${rng.randint(8000,30000):,} 才找到真愛',
        f'{pp} 已經 {rng.randint(3,36)} 個月',
    ])

def h_review_marker(rng, a, p, pp, f):
    """評測標籤"""
    return pick(rng, [
        f'[{pp} 心得] {p} {_weeks(rng)} 週實測',
        f'#{pp}救星實測',
        f'【{p}】我寫一篇',
    ])

def h_late_night(rng, a, p, pp, f):
    """深夜鉤"""
    return pick(rng, [
        f'凌晨睡不著想到要寫 {p}',
        f'兩點多了 來分享 {p}',
        f'失眠順便發 — {p}',
    ])

HOOKS = [
    h_number, h_question, h_contrast, h_confession, h_diary, h_zero,
    h_self_mock, h_money, h_warning, h_dialogue, h_season, h_borrow_fame,
    h_failure, h_lesson, h_reverse, h_scene, h_compare_self, h_anti_ad,
    h_one_word, h_imperative, h_storytell, h_status, h_meme, h_complaint,
    h_curious, h_announcement, h_letter, h_data, h_review_marker, h_late_night,
]


# ─── 中段段落 ─────────────

def p_pain(rng, a, p, pp, f):
    pains = a.get('corpus', {}).get('painpoints', [])
    if pains and rng.random() < 0.5: return pick(rng, pains)
    return pick(rng, [
        f'每次洗完都 {pp},一摸頭皮就 {syn(rng,"崩潰")}',
        f'吹頭髮像在掃地,地上全是',
        f'{_scene(rng)} {pp} 就回來',
        f'已經不敢綁頭髮',
        f'拍照都選側面',
    ])

def p_routine(rng, a, p, pp, f):
    return pick(rng, [
        f'用法:洗完吹半乾,按 {_push_times(rng)} 下到頭頂,輕揉吸收',
        f'我是早晚各一次,每次 {_push_times(rng)} 下',
        f'流程很簡單 — 洗髮 → 吹半乾 → 按 {_push_times(rng)} 下 → 不沖洗',
        f'我建議晚上用,睡覺前最後一道',
    ])

def p_specific(rng, a, p, pp, f):
    return pick(rng, [
        f'{p} 一瓶 ${_dollar(rng)},{_ml(rng)}ml 用 {_days(rng)} 天',
        f'按 4 下,我用了 {rng.randint(20,60)} 次',
        f'{p} {_ml(rng)}ml 我大概 {_days(rng)} 天用完',
        f'平均每天成本 NT${rng.randint(8,30)}',
    ])

def p_turning(rng, a, p, pp, f):
    return pick(rng, [
        f'直到上週遇到 {p}',
        f'朋友硬塞了一瓶 {p}',
        f'某天結帳前隨手加的 {p}',
        f'{p} 是看脆友安麗才買的',
        f'剛買 {p} 心情是「最後一次了真的」',
        f'閒逛架上拿了 {p}',
        f'然後 —— {p} 出現',
    ])

def p_sensory(rng, a, p, pp, f):
    texture = pick(rng, ['像水','像精華液','像化妝水','偏稀','偏濃'])
    smell = pick(rng, ['草本','木質','茶香','薄荷','果香','幾乎沒味道'])
    feel = pick(rng, ['涼涼的','溫和不刺','不黏','吸收快','一下就乾'])
    return pick(rng, [
        f'{p} 的質地 {texture},味道是 {smell}',
        f'擠出來 {texture},塗頭皮 {feel}',
        f'{p} {smell} 香味很低調',
        f'{feel},第一次用就不討厭',
    ])

def p_effect(rng, a, p, pp, f):
    w = _weeks(rng)
    e = a.get('corpus', {}).get('effects', [])
    if e and rng.random() < 0.4: return pick(rng, e)
    return pick(rng, [
        f'第 {w} 週洗完,排水孔幾乎沒掉',
        f'第 {w} 週同事問我換什麼',
        f'第 {w} 週拍照才發現髮縫變窄',
        f'{w} 週後我自己嚇到',
    ])

def p_timeline(rng, a, p, pp, f):
    return pick(rng, [
        f'第 1 週還沒感覺',
        f'撐到第 {rng.randint(3,5)} 週才有感',
        f'用滿一瓶才確定不是錯覺',
        f'六週後拍對比照',
    ])

def p_compare_blind(rng, a, p, pp, f):
    return pick(rng, [
        f'之前用的 {rng.choice(["大牌","沙龍款","網紅推的","同類產品"])} 真的沒救',
        f'試過 {rng.randint(3,8)} 支,只有這支撐下去',
        f'別家貴 3 倍效果反而輸',
        f'之前用一個藥房推的,沒感覺',
    ])

def p_qa(rng, a, p, pp, f):
    return pick(rng, [
        f'「貴嗎?」\n還好,一支 NT${_dollar(rng)} 用 {_days(rng)} 天',
        f'「適合誰?」\n{pp} 嚴重的、試過很多沒效的',
        f'「會不會掉回去?」\n停 2 週試過,穩的',
        f'「敏感肌可以?」\n我是敏感肌,洗完不會更乾',
    ])

def p_diary(rng, a, p, pp, f):
    return pick(rng, [
        f'今天早上洗頭排水孔少很多',
        f'剛剛拍了對比照',
        f'用完一瓶 {p} 了,下訂第二瓶',
        f'這禮拜睡前都有用',
    ])

def p_inner_voice(rng, a, p, pp, f):
    return pick(rng, [
        f'我:「再買最後一支就好。」\n（{rng.choice(["三個月後","上週","半年後"])}）\n我:「再買最後一支就好。」',
        '腦:不要買。\n手:已下單。',
        f'閨蜜:「這真的有用嗎?」\n我:「你自己試。」',
    ])

def p_cta_general(rng, a, p, pp, f):
    return pick(rng, [
        f'已經 {syn(rng,"回購")} 第 {rng.randint(2,5)} 瓶',
        f'回不去其他款', f'值得試', f'不是業配 自己掏錢',
        f'想試的去看吧', f'我用命推 {p}',
    ])

def p_cta_question(rng, a, p, pp, f):
    return pick(rng, [
        '有人也在用嗎','還有更好的求推薦','脆友救救我','加 1 求心得',
    ])

# ─── 20 種收尾(金句級,每個都要狠)─────────────

def close_silent(rng, a, p, pp, f):
    return pick(rng, [
        f'寫到這 我已經用 {p} 第 {_days(rng)} 天,沒打算換。\n好東西不需要解釋,你用一次就知道我在說什麼',
        f'{pp} 這條路我繞了 {rng.randint(3,7)} 年,終於有一支讓我不再焦慮。\n你問我值得嗎 — 我用沉默回答',
        f'⋯⋯先寫到這。明天早上洗完頭你會看到我的反差。\n有問題下面問,我會逐一回',
    ])

def close_hashtag(rng, a, p, pp, f):
    tags = ' '.join(['#' + x for x in rng.sample([pp, f'{pp}救星', p, '不寫業配的真心話', '脆友推', '真實使用心得', '保養日常', '頭皮再生'], rng.randint(3,5))])
    return pick(rng, [
        f'同款痛苦人請追蹤我。\n我這帳號專收 {pp} 戰士的眼淚跟解方,我們一起活下去\n{tags}',
        f'喜歡這篇 follow 我。\n下次我會寫成分拆解、用法 SOP、回購心得 — 系列文都在,免費\n{tags}',
        f'你不孤單。我這帳號是 {pp} 痛苦人的避難所,寫了 {rng.randint(30,200)} 篇真心話\n{tags}',
    ])

def close_reverse_question(rng, a, p, pp, f):
    return pick(rng, [
        f'你還在用同樣那支沒救的洗髮精嗎?\n我用過 {rng.randint(3,8)} 罐才懂 — 不是你頭皮的問題,是你沒遇到對的',
        f'你頭皮值得更好的對待。\n我繞了 {rng.randint(3,5)} 年才找到,你可以省下這幾年 — 跳過我踩過的所有雷',
        f'換我問你 —— {pp} 你還要再拖一年?\n我拖過 {rng.randint(2,5)} 年,代價是 {rng.randint(5000,15000)} 根回不來的頭髮',
    ])

def close_thank(rng, a, p, pp, f):
    return pick(rng, [
        f'謝謝你讀到這 —— 有幫到一個 {pp} 戰士,這篇就值得寫。\n寫完手在抖,因為太希望你也找到屬於你的解',
        f'希望這篇能救到你。\n我寫的目的很簡單 — 少一個人繳智商稅,多一個人活得有自信',
        f'祝你也找到那支 — 跟我一樣讓你從鏡子前不敢看,變成出門前忍不住多照一眼',
    ])

def close_disclaimer(rng, a, p, pp, f):
    return pick(rng, [
        f'PS. 不是業配,我發誓。\n自己掏 NT${_dollar(rng)} 用 {_days(rng)} 天才動筆。要看發票來私訊,我給你看',
        f'聲明 — 無業配,純分享。\n這帳號從不接合作。每一篇寫的都是用過 {rng.randint(2,4)} 瓶以上的真實心得',
        f'PS. 寫這篇沒拿一塊錢。\n寫的動機只有一個 —— 我太爽了,想讓更多人也爽',
    ])

def close_invite(rng, a, p, pp, f):
    return pick(rng, [
        f'試過的姐妹來 DM 我,我整理大家版本做成「100 人實測表」。\n你不只是讀者,你是這個 community 的一員',
        f'有試的回來打臉或謝我都可以。\n我會把每個人的反饋集結成下一篇 — 我們一起把 {pp} 的真相挖出來',
        f'用過的人請在留言區留下你的對比照(打碼也行)。\n讓更多猶豫的人看到,我們是一群活生生的證據',
    ])

def close_provoke(rng, a, p, pp, f):
    return pick(rng, [
        f'我給你 3 秒考慮。\n不買沒事 —— 但你 {pp} 拖一年,就是少 {rng.randint(5000,15000)} 根回不來的頭髮',
        f'別再花冤枉錢。\n我已經幫你燒 NT${rng.randint(8000,20000):,} 試錯,結論就在這篇。你要不要看是你的事',
        f'醒醒。\n你 {pp} 拖到第 {rng.randint(3,8)} 年,5 年後的你會回來罵今天讀完這篇還沒下單的自己',
    ])

def close_promise(rng, a, p, pp, f):
    return pick(rng, [
        f'我會繼續用下去 —— 下個月補對比照,3 個月後寫深度心得,半年後再交一次成績單。\n我綁定這支了',
        f'未來 12 個月我會每月回來更新。\n你 follow 我,等於免費請了一個 {pp} 顧問,跟我一起走完這條路',
        f'我跟 {p} 簽了一年合約 —— 每月一篇紀錄。\n你想知道 90 天、180 天、365 天會怎樣?跟著我看',
    ])

def close_data(rng, a, p, pp, f):
    return pick(rng, [
        f'今日結算:{rng.randint(1,5)} 瓶 / {_days(rng)} 天 / 1 個救星 / NT${_dollar(rng)} / 0 顆智商稅 / 1 個重生',
        f'2026 唯一不換的 {pp} 解。\n試過 {rng.randint(8,15)} 款,最後留下它 — 數字會說話',
        f'年度第 1 名。\n我每年做一次榜單,今年它榜首。沒之一,沒比較 —— 直接 K.O.',
    ])

def close_personal(rng, a, p, pp, f):
    return pick(rng, [
        f'不知道有沒有講清楚,有疑問下面留言。\n我會逐一回 —— 因為三年前我也曾經是看著這種文章不知道該不該信的人',
        f'寫到這手酸了,剛洗完頭髮還在滴水。\n下篇寫成分分析,科普向。想看的留 +1,集滿 50 個我寫',
        f'邊吃飯邊寫的,有錯字見諒。\n{p} 是我這個月最有感的購物 —— 因為它讓我每天起床都想照鏡子',
    ])

def close_meme(rng, a, p, pp, f):
    return pick(rng, [
        f'腦袋已經自動加購了。\n你看到這還沒下單?那你就是來看戲不來解決問題的人,我已經給你機會了',
        f'XDDD 我不撒謊,我朋友看完直接下單。\n然後過一週她私訊我:「靠 真的有用」 我:「我有說謊嗎」',
        f'此致,敬禮。\n{p} 是我這個月最爽的購物 —— 沒之一,沒比較,直接送 {pp} 進歷史',
    ])

def close_minimal(rng, a, p, pp, f):
    return pick(rng, [
        f'—— 完。\n下篇寫 6 個月對比,有興趣留 +1,集滿 {rng.randint(30,100)} 個我寫',
        f'寫到這收。\n能讀完感謝你 —— 送你一句:{p} 是 NT${_dollar(rng)} 解 {rng.randint(2,5)} 年問題,你算算划不划算',
        f'/end.\n這帳號專出 {pp} 內容。我寫的不藏私,因為我太懂痛',
    ])

def close_inner_dialogue(rng, a, p, pp, f):
    return pick(rng, [
        f'我:「真的不買?」\n你:「⋯」\n我:「給你 24 小時,過 24 小時你還在掉,別說我沒推 ——\n   到時你會回來找我」',
        f'心裡 OS:你看吧,我就說 {p} 有用。\n外在:對,我贏了。\n錢包:被你贏走的我也認',
        f'腦:回購回購回購。\n錢包:好啦反正才 NT${_dollar(rng)}。\n結帳鍵:已點下',
    ])

def close_callback(rng, a, p, pp, f):
    return pick(rng, [
        f'回到開頭那句 —— 我真的不寫業配。\n但 {p} 我必須講。不講對不起跟我一樣 {pp} 的人,也對不起那個三年前痛苦的自己',
        f'結論很簡單 —— 試就對了。\nNT${_dollar(rng)} 用一個月,沒救退錢,有救你謝我。這筆帳怎麼算都划算',
        f'寫到尾發現我寫太多了。\n簡單講就一句:推。\n我會繼續用,你考慮一下。讓我們各做各的決定',
    ])

def close_postscript(rng, a, p, pp, f):
    return pick(rng, [
        f'追加 PS — 價位 NT${_dollar(rng)},{_ml(rng)}ml 用 {_days(rng)} 天,每天 NT${rng.randint(8,30)}。\n你一杯飲料的錢,換頭皮一天清爽',
        f'P.S 香味我超愛 — 低調的草本,不打架。\n男生用也 ok,我老公偷拿來用 一週後跟我說「這支是不是要再買」',
        f'P.S 配按摩梳效果加倍。\n我用便宜的木質按摩梳,30 秒按完,吸收完整。一個動作 多 20% 效果',
    ])

# ─── 5 個全新狠角色 ─────────────

def close_pickup(rng, a, p, pp, f):
    """金句 / pickup line"""
    return pick(rng, [
        f'你頭皮值得一次認真的對待 —— {p} 給的不只是清爽,是讓你重新看到自己',
        f'好的洗髮精不只洗頭,它讓你願意每天早上多看自己一眼',
        f'{p} 不是奇蹟,是耐心 —— {_days(rng)} 天的耐心,換一個值得拍照的早晨',
    ])

def close_dare(rng, a, p, pp, f):
    """挑戰式"""
    return pick(rng, [
        f'我給你一個月試 {p}。\n沒救你來找我,我退你 NT${_dollar(rng)}。有救你謝我一輩子 —— 這筆我認',
        f'下訂吧。\n我給你 30 天,你不滿意 DM 我,我自己掏錢買回去。我這麼有信心',
        f'你敢試 30 天嗎?\n沒有人逼你 —— 但我相信 30 天後的你會回來謝這篇文。我等你',
    ])

def close_regret(rng, a, p, pp, f):
    """後悔感"""
    return pick(rng, [
        f'3 年前的我如果讀到這篇 —— 會少痛 3 年,少燒 NT${rng.randint(15000,40000):,},少掉 {rng.randint(8000,20000)} 根頭髮',
        f'我寫這篇是給 3 年前的自己看的。\n如果你跟那時的我一樣 {pp} —— 跳過我繞的彎,直接到目的地',
        f'我希望我 25 歲就讀到這篇。\n現在 {rng.randint(30,45)} 歲了 —— 補救還可以,但時間不再給',
    ])

def close_destiny(rng, a, p, pp, f):
    """命運感"""
    return pick(rng, [
        f'該你來的,就是要遇到。\n你會讀到這篇,不是巧合 — 是 {p} 在等你',
        f'有些東西就是要繞一圈才會遇到 —— 你今天遇到了,別再繞',
        f'演算法讓你看到這篇,是有意義的。\n相信一次 —— 你頭皮值得',
    ])

def close_identity(rng, a, p, pp, f):
    """身分自我建構"""
    return pick(rng, [
        f'我從「{pp} 戰士」變成「{pp} 退役者」。\n中間只差了一支 {p}。你的轉變,可能也只差這一步',
        f'我已經退出 {pp} 戰場。\n寫這篇是給還在戰場上的人 —— 出口在這',
        f'我曾經是 {pp} 派,現在是 {p} 派。\n你不一定要跟我同派,但你需要一個答案',
    ])

CLOSINGS = [
    close_silent, close_hashtag, close_reverse_question, close_thank,
    close_disclaimer, close_invite, close_provoke, close_promise,
    close_data, close_personal, close_meme, close_minimal,
    close_inner_dialogue, close_callback, close_postscript,
    close_pickup, close_dare, close_regret, close_destiny, close_identity,
]

# 分組:依敘事性質(不是強度)
CLOSING_GROUPS = {
    # 抒情類 — 感謝、個人化收尾、postscript、hashtag、邀請
    'narrative_soft':   [close_thank, close_personal, close_postscript, close_hashtag, close_invite, close_silent],
    # 金句類 — 身分認同、命運、後悔、pickup、minimal、data
    'narrative_punch':  [close_pickup, close_destiny, close_identity, close_regret, close_data, close_minimal],
    # 行動類 — 挑戰、激將、反問、承諾
    'narrative_action': [close_provoke, close_dare, close_reverse_question, close_promise],
    # 詮釋類 — 呼應開頭、反業配、內心戲、梗
    'narrative_meta':   [close_callback, close_disclaimer, close_inner_dialogue, close_meme],
    # 保留舊名相容
    'gentle':  [close_thank, close_personal, close_postscript, close_hashtag, close_invite],
    'medium':  [close_silent, close_promise, close_data, close_minimal, close_callback, close_meme],
    'strong':  [close_reverse_question, close_disclaimer, close_inner_dialogue, close_pickup, close_identity],
    'savage':  [close_provoke, close_dare, close_regret, close_destiny],
}

CLOSING_LABELS = {
    'random': '🎲 隨機混合',
    'gentle': '🌱 溫和(感謝/分享/邀請)',
    'medium': '⚡ 中等(承諾/數據/金句)',
    'strong': '🔥 強硬(反問/反業配/身分認同)',
    'savage': '💀 重藥(激將/挑戰/後悔/命運)',
    # 個別選類型
    'silent': close_silent.__name__,
    'hashtag': close_hashtag.__name__,
    'reverse_question': close_reverse_question.__name__,
    'thank': close_thank.__name__,
    'disclaimer': close_disclaimer.__name__,
    'invite': close_invite.__name__,
    'provoke': close_provoke.__name__,
    'promise': close_promise.__name__,
    'data': close_data.__name__,
    'personal': close_personal.__name__,
    'meme': close_meme.__name__,
    'minimal': close_minimal.__name__,
    'inner_dialogue': close_inner_dialogue.__name__,
    'callback': close_callback.__name__,
    'postscript': close_postscript.__name__,
    'pickup': close_pickup.__name__,
    'dare': close_dare.__name__,
    'regret': close_regret.__name__,
    'destiny': close_destiny.__name__,
    'identity': close_identity.__name__,
}

# ─── 強化 CTA 區(獨立 block 加在文末)— 4 種風格 ─────────────

CTA_ACTIONS_BY_STYLE = {
    'hot_sale': [  # 促購衝動
        '💥 限時優惠 點 → {link}',
        '⏰ 24 小時內下訂 → {link}',
        '🔥 還在猶豫?點 → {link}',
        '⚡ 直接下訂 不用再找 → {link}',
        '🛒 今天買最划算 → {link}',
        '🎯 限時 — 別錯過 → {link}',
        '💎 現在不買等什麼 → {link}',
        '🚀 點下去 你會感謝 → {link}',
    ],
    'sincere': [  # 真心推薦
        '💛 真心推薦給你 → {link}',
        '🫶 用過 推給你看看 → {link}',
        '✨ 相見恨晚 一定要推 → {link}',
        '🌱 想試的姐妹這邊 → {link}',
        '💗 我用了 你可以參考 → {link}',
        '🤝 我會繼續用,連結在這 → {link}',
        '✏️ 用過再來打臉我 → {link}',
    ],
    'reference': [  # 參考看看,中立
        '📌 給你參考 — {link}',
        '📎 連結放這 自己決定 → {link}',
        '🔗 不一定適合每個人 看你 → {link}',
        '📖 資訊在這 → {link}',
        '🪞 自己評估看看 → {link}',
        '🔍 想看的點 → {link}',
    ],
    'neutral': [  # 中性分享
        '📝 分享我的心得,連結附上 → {link}',
        '💼 希望這篇有幫到你 — {link}',
        '🪴 資料在這 提供參考 → {link}',
        '📄 我的版本 你可以參考 → {link}',
        '🌸 寫完了 連結在 → {link}',
    ],
}

CTA_PUSHES_BY_STYLE = {
    'hot_sale': [
        '前 100 名加贈試用包',
        '我的粉絲專屬 9 折',
        '用我推薦下單 算你更便宜',
        '限時 — 別錯過',
        '今天買最划算',
        '這價位回不去',
        '快沒貨了 抓緊',
        '官網直送 不用等',
    ],
    'sincere': [
        '我自己會繼續回購',
        '不喜歡可以來 DM 我',
        '我家人也在用',
        '是我用過最有感的',
        '寫這篇是因為我太愛',
    ],
    'reference': [
        '不同人差很多,自己試',
        '我寫得很白,自己判斷',
        '提供我的版本,你的可能不一樣',
        '建議先看成分再下手',
    ],
    'neutral': [
        '希望有幫到你',
        '不接業配,純分享',
        '我這 niche 的內容都會繼續寫',
        '看完留個讚我會開心',
    ],
}

def _force_cta_block(rng, agent, product, painpoint, feature, link, cta_style='random'):
    """強化 CTA 區 — cta_style: hot_sale / sincere / reference / neutral / random"""
    if cta_style == 'random':
        cta_style = rng.choice(['hot_sale','sincere','reference','neutral'])

    action_tmpl = pick(rng, CTA_ACTIONS_BY_STYLE.get(cta_style, CTA_ACTIONS_BY_STYLE['hot_sale']))
    action = action_tmpl.format(link=link)

    push = ''
    if rng.random() < 0.55:
        push = '\n' + pick(rng, CTA_PUSHES_BY_STYLE.get(cta_style, []))

    base_tags = [
        f'#{painpoint}', f'#{painpoint}救星', f'#{product}',
        '#真心推薦', '#脆友推', '#相見恨晚', '#不寫業配',
        '#保養日常', '#真實使用心得', '#親身實測',
    ]
    niche = agent.get('niche', '')
    if '頭皮' in niche or '髮' in niche:
        base_tags += ['#頭皮保養', '#育髮', '#掉髮救星', '#頭皮健康', '#髮量回來']
    elif '貓' in niche or '寵物' in niche:
        base_tags += ['#貓奴日常', '#貓砂推薦', '#鏟屎官必看', '#貓主子', '#寵物用品']
    elif '醫美' in niche or '抗老' in niche:
        base_tags += ['#醫美心得', '#抗老保養', '#凍齡', '#年齡是個數字', '#真實素人']

    tags = ' '.join(rng.sample(base_tags, min(rng.randint(5, 8), len(base_tags))))
    return f'{action}{push}\n\n{tags}'


CLOSING_INDIVIDUAL = {
    'silent': close_silent, 'hashtag': close_hashtag, 'reverse_question': close_reverse_question,
    'thank': close_thank, 'disclaimer': close_disclaimer, 'invite': close_invite,
    'provoke': close_provoke, 'promise': close_promise, 'data': close_data,
    'personal': close_personal, 'meme': close_meme, 'minimal': close_minimal,
    'inner_dialogue': close_inner_dialogue, 'callback': close_callback,
    'postscript': close_postscript, 'pickup': close_pickup, 'dare': close_dare,
    'regret': close_regret, 'destiny': close_destiny, 'identity': close_identity,
}

CLOSINGS = [
    close_silent, close_hashtag, close_reverse_question, close_thank,
    close_disclaimer, close_invite, close_provoke, close_promise,
    close_data, close_personal, close_meme, close_minimal,
    close_inner_dialogue, close_callback, close_postscript,
]


# ─── 18 種「切角」(切入點 — 不是鉤子,是整篇故事的角度)─────────────

def angle_flashback(rng, a, p, pp, f):
    """回憶切角"""
    return pick(rng, [
        f'三年前的我 {pp} 嚴重到不敢自拍',
        f'兩年前我頭皮 {pp} 到一個崩潰',
        f'去年我還在崩潰 {pp},今年完全是另一個人',
    ])

def angle_friend_pushed(rng, a, p, pp, f):
    """朋友硬推"""
    return pick(rng, [
        f'閨蜜半年前推 {p},我擱了三個月才買',
        f'認識十年的朋友寄了一條 {p} 給我,寫卡片:「拜託你用」',
        f'同事推 {p} 推了三次我才買,被打臉',
    ])

def angle_mistake(rng, a, p, pp, f):
    """錯誤經歷"""
    return pick(rng, [
        f'我一開始也覺得 {p} 是行銷話術',
        f'本來只試 7 天就要退貨,結果',
        f'我以為是貴的才有用,後來才發現',
    ])

def angle_third_party(rng, a, p, pp, f):
    """第三方眼光"""
    who = _person(rng)
    return pick(rng, [
        f'{who} 先發現的,問我「你頭皮怎麼變那麼乾淨」',
        f'前天 {who} 摸我頭一下:「最近沒掉了喔」',
        f'美髮設計師看到我頭皮:「你最近用什麼?狀態差超多」',
    ])

def angle_research(rng, a, p, pp, f):
    """研究型"""
    return pick(rng, [
        f'我查了 {rng.randint(3,8)} 個成分,終於懂為什麼有用',
        f'看完幾篇皮膚科文章,才知道 {pp} 的真兇',
        f'認真把成分表看完,只有 {p} 沒踩雷成分',
    ])

def angle_compare_history(rng, a, p, pp, f):
    return pick(rng, [
        f'用過 {rng.randint(8,15)} 罐 {pp} 商品,只有 {p} 留住',
        f'今年買的第 {rng.randint(5,12)} 罐,終於是對的',
        f'這幾年踩過大牌、沙龍、藥房 — 答案在開架',
    ])

def angle_cross_metaphor(rng, a, p, pp, f):
    """跨界比喻"""
    return pick(rng, [
        f'{p} 對頭皮 就像精華液對臉',
        f'這支洗髮精給我的安心感 像我的命定唇膏',
        f'第一次用就懂 — 它是頭皮的化妝水',
    ])

def angle_accidental(rng, a, p, pp, f):
    """意外發現"""
    return pick(rng, [
        f'結帳前隨手加的,結果變成我的命中款',
        f'本來要買 X,看到 {p} 滿千多送一支',
        f'撞到開架最後一支,還好沒被人搶走',
    ])

def angle_anti_recommend(rng, a, p, pp, f):
    """反推銷"""
    return pick(rng, [
        f'老實說,我不太想推 {p}',
        f'這篇可能讓店家不開心,但我必須講',
        f'我才不要推 {p}(然後寫了 200 字)',
    ])

def angle_ritual(rng, a, p, pp, f):
    """儀式感"""
    return pick(rng, [
        f'每天晚上洗完澡 用 {p} 已經是我的儀式',
        f'我家浴室就 {p} 一支,固定 {_push_times(rng)} 下',
        f'每次出差都帶 {p},不在的時候頭皮就崩',
    ])

def angle_giveup(rng, a, p, pp, f):
    """挫敗到放棄"""
    return pick(rng, [
        f'我本來放棄 {pp} 這件事',
        f'試了 {rng.randint(8,15)} 種沒效,我都認命了',
        f'放棄治療 5 年,直到上週',
    ])

def angle_third_person_view(rng, a, p, pp, f):
    """第三人視角"""
    who = _person(rng)
    return pick(rng, [
        f'我 {who} 用 {p} 後跟我說 ——',
        f'看 {who} 狀態這麼好,我才忍不住問',
        f'我 {who} 是大學同學,他從不講保養,但這次主動分享',
    ])

def angle_dont_buy(rng, a, p, pp, f):
    """不買勸退(反向)"""
    return pick(rng, [
        f'不要買 {p},除非你 {pp} 真的撐不下去',
        f'這支不適合每個人,先看完再決定',
        f'我勸你別買 {p}',
    ])

def angle_over_push(rng, a, p, pp, f):
    """過推銷(誇張到反差萌)"""
    return pick(rng, [
        f'我已經送了 {rng.randint(3,10)} 條 {p} 給朋友',
        f'我家有 {rng.randint(3,8)} 瓶 {p},送禮買的',
        f'我成了 {p} 的免費業務',
    ])

def angle_husband_skeptic(rng, a, p, pp, f):
    """質疑被打臉"""
    return pick(rng, [
        f'我老公說 {p} 是智商稅 — 結果他自己拿去用',
        f'閨蜜笑我又買保養品 — 用了一週問我哪買',
        f'我媽嫌我浪費 — 後來她自己偷用',
    ])

def angle_dark_review(rng, a, p, pp, f):
    """暗黑面評測"""
    return pick(rng, [
        f'{p} 不是完美的,我來講缺點',
        f'有人都只講優點,我來講它的雷點',
        f'這支有 1 個我不愛的地方,但還是會回購',
    ])

def angle_specific_moment(rng, a, p, pp, f):
    """特定瞬間"""
    return pick(rng, [
        f'昨天洗完頭,瀏覽到一半愣住',
        f'今早吹頭,地上沒一根',
        f'剛剛站在浴室鏡子前,差點哭出來',
    ])

def angle_data_story(rng, a, p, pp, f):
    """數據故事化"""
    return pick(rng, [
        f'8 個月。NT${rng.randint(8000,20000):,} 花費。10+ 款試錯。最後留下 {p}',
        f'我做了表格 — 試過 12 款,只有 {p} 達到我要的',
        f'我有完整記錄,從掉量到回購週期,我寫一篇',
    ])

ANGLES = [
    angle_flashback, angle_friend_pushed, angle_mistake, angle_third_party,
    angle_research, angle_compare_history, angle_cross_metaphor, angle_accidental,
    angle_anti_recommend, angle_ritual, angle_giveup, angle_third_person_view,
    angle_dont_buy, angle_over_push, angle_husband_skeptic, angle_dark_review,
    angle_specific_moment, angle_data_story,
]


# ─── 15 種轉折詞(段落間插入,製造張力)─────────────
TWISTS = [
    '直到 ——', '結果 ——', '但是 ——', '沒想到', '然後',
    '反過來說', '說來慚愧', '打臉自己', '⋯⋯然後', '不過',
    '靠', '我傻眼', '我以為 ——', '誰知道', '結果勒',
]

PARAGRAPHS = {
    'pain': p_pain, 'routine': p_routine, 'specific': p_specific,
    'turning': p_turning, 'sensory': p_sensory, 'effect': p_effect,
    'timeline': p_timeline, 'compare_blind': p_compare_blind,
    'qa': p_qa, 'diary': p_diary, 'inner_voice': p_inner_voice,
    'cta_general': p_cta_general, 'cta_question': p_cta_question,
}


# ─── 12 種結構 ─────────────

def _random_close(rng, a, p, pp, f, closing_style='random'):
    """根據 closing_style 抽收尾"""
    if closing_style == 'random':
        if rng.random() < 0.05:
            return PARAGRAPHS[rng.choice(['cta_general','cta_question'])](rng, a, p, pp, f)
        return pick(rng, CLOSINGS)(rng, a, p, pp, f)
    if closing_style in CLOSING_GROUPS:
        return pick(rng, CLOSING_GROUPS[closing_style])(rng, a, p, pp, f)
    if closing_style in CLOSING_INDIVIDUAL:
        return CLOSING_INDIVIDUAL[closing_style](rng, a, p, pp, f)
    return pick(rng, CLOSINGS)(rng, a, p, pp, f)

def asm_classic(rng, a, p, link, pp, f, n, closing_style='random'):
    out = [pick(rng, HOOKS)(rng, a, p, pp, f)]
    keys = ['pain','turning','sensory','specific','routine','effect','timeline','compare_blind','qa','diary']
    chosen = rng.sample(keys, min(n-1, len(keys)))
    if 'turning' not in chosen and 'sensory' not in chosen:
        chosen.insert(0, 'turning')
    for k in chosen: out.append(PARAGRAPHS[k](rng, a, p, pp, f))
    closing = _random_close(rng, a, p, pp, f, closing_style)
    if closing: out.append(closing)
    return out

def asm_diary(rng, a, p, link, pp, f, n, closing_style='random'):
    keys = ['diary','sensory','specific','timeline','effect','routine']
    out = [PARAGRAPHS[rng.choice(keys)](rng, a, p, pp, f) for _ in range(n)]
    closing = _random_close(rng, a, p, pp, f, closing_style)
    if closing: out.append(closing)
    return out

def asm_qa(rng, a, p, link, pp, f, n, closing_style='random'):
    out = [f'{p} 的心得,被問太多次直接寫一篇。']
    for _ in range(n-1):
        out.append(p_qa(rng, a, p, pp, f))
    closing = _random_close(rng, a, p, pp, f, closing_style)
    if closing: out.append(closing)
    return out

def asm_listicle(rng, a, p, link, pp, f, n, closing_style='random'):
    out = [f'用 {p} 一個月,寫下 {rng.randint(3,6)} 個觀察:']
    for i in range(1, min(n+1, 6)):
        k = rng.choice(['effect','sensory','specific','routine','diary'])
        line = PARAGRAPHS[k](rng, a, p, pp, f).split('\n')[0]
        out.append(f'{i}. {line}')
    closing = _random_close(rng, a, p, pp, f, closing_style)
    if closing: out.append(closing)
    return out

def asm_short_burst(rng, a, p, link, pp, f, n, closing_style='random'):
    keys = ['diary','effect','sensory','specific']
    out = []
    for _ in range(min(n, 4)):
        line = PARAGRAPHS[rng.choice(keys)](rng, a, p, pp, f)
        out.append(re.split(r'[。\n!?]', line)[0])
    closing = _random_close(rng, a, p, pp, f, closing_style)
    if closing: out.append(closing)
    return out

def asm_reverse(rng, a, p, link, pp, f, n, closing_style='random'):
    """倒敘 — 先結論後過程"""
    out = [pick(rng, [
        f'結論:{p} 是真的有救到',
        f'結果先寫:我回購第 3 瓶了',
        f'三個月後狀態:排水孔乾淨',
    ])]
    keys = ['pain','turning','sensory','timeline','effect']
    rng.shuffle(keys)
    for k in keys[:n-1]:
        out.append(PARAGRAPHS[k](rng, a, p, pp, f))
    return out

def asm_letter(rng, a, p, link, pp, f, n, closing_style='random'):
    """信件體"""
    out = [pick(rng, ['親愛的 {pp} 戰友:'.replace('{pp}',pp),
                      f'寫給三年前的自己 ——',
                      f'給跟我一樣 {pp} 的人 ——'])]
    keys = ['pain','turning','effect','timeline','sensory','specific']
    rng.shuffle(keys)
    for k in keys[:n-2]:
        out.append(PARAGRAPHS[k](rng, a, p, pp, f))
    out.append(pick(rng, [f'— 已經穩定的我', f'— 從 {pp} 戰場退役的人',
                           f'— {pp} 痊癒者', f'— 一個曾經跟你一樣的人',
                           f'— 不寫業配的脆友', f'— 你頭皮的代言人']))
    return out

def asm_drama(rng, a, p, link, pp, f, n, closing_style='random'):
    """戲劇對話"""
    who = _person(rng)
    out = [
        f'{who}:「你頭髮怎麼了?」',
        f'我:「⋯⋯」',
        f'(停 5 秒)',
        f'我:「{rng.choice([pp+"啊", "在處理了", "別問"])}」',
    ]
    keys = ['turning','effect','timeline']
    for k in keys[:max(n-4,0)]:
        out.append(PARAGRAPHS[k](rng, a, p, pp, f))
    return out

def asm_poetic(rng, a, p, link, pp, f, n, closing_style='random'):
    """詩體斷句"""
    keys = ['pain','effect','sensory','diary']
    out = []
    for _ in range(n):
        line = PARAGRAPHS[rng.choice(keys)](rng, a, p, pp, f)
        # 切碎 + 換行
        parts = re.split(r'[,、。]', line)
        for part in parts:
            part = part.strip()
            if 2 <= len(part) <= 20:
                out.append(part)
                break
    return out

def asm_anti_ad(rng, a, p, link, pp, f, n, closing_style='random'):
    """反業配揭穿"""
    out = [
        '業配腔都這樣:「擠出來像水一樣」「相見恨晚」',
        '我說我的真話 ↓',
    ]
    keys = ['specific','routine','effect','timeline','qa']
    for k in keys[:n-2]:
        out.append(PARAGRAPHS[k](rng, a, p, pp, f))
    return out

def asm_lesson(rng, a, p, link, pp, f, n, closing_style='random'):
    """教訓體"""
    out = [pick(rng, [
        f'用過 {rng.randint(10,20)} 罐才搞懂的事 ↓',
        f'{rng.randint(3,8)} 個 {pp} 的真相',
        f'別人不會告訴你的 {pp} 心得',
    ])]
    keys = ['pain','compare_blind','specific','routine','effect','qa']
    for k in keys[:n-1]:
        out.append(PARAGRAPHS[k](rng, a, p, pp, f))
    return out

def asm_passionate(rng, a, p, link, pp, f, n, closing_style='random'):
    """熱情長文型 — 500-800 字,情感豐沛,完整敘事"""
    who = _person(rng)
    out = [
        pick(rng, [
            f'寫這篇文我哭了三次。\n第一次是想到三年前的我;第二次是寫到拍對比照那段;第三次是看著現在的自己。',
            f'你會看完這篇是有原因的。\n讓我從頭好好講,從 {rng.randint(2,5)} 年前 {pp} 開始失控那天說起。',
            f'我必須好好寫一篇 {p} 的長文。\n不是因為它是產品,是因為它真的改變了我看自己的方式。',
        ]),
        f'三年前的某個早上,我洗完頭吹乾,看著鏡子裡的自己 — {p_pain(rng, a, p, pp, f)} 我那時候才 {rng.randint(25,38)} 歲。',
        f'這幾年我試過 {rng.randint(8,18)} 種洗髮精 / 養髮液 / 頭皮精華 / 偏方,你能想到的我都試過。\n{p_compare_blind(rng, a, p, pp, f)}',
        f'然後 — {p_turning(rng, a, p, pp, f)}\n剛開始我也覺得「又是一支」,沒抱期待。',
        f'{p_sensory(rng, a, p, pp, f)}\n{p_routine(rng, a, p, pp, f)}',
        f'{p_timeline(rng, a, p, pp, f)},直到某天 — {p_effect(rng, a, p, pp, f)}',
        f'我盯著鏡子看了很久。\n那一刻我才意識到 — 原來我已經很久沒有「不害怕看鏡子」這件事。',
        f'{who}也發現了。{angle_third_party(rng, a, p, pp, f)}',
        f'這個故事我寫了 {len(p)*20} 字還沒寫完,但簡單說 — {p} 對我的意義已經超過產品本身。',
        f'它讓我從「{pp} 戰士」變成「會主動拍照的人」。\n你以為這只是一支洗髮精?對我來說,是我重新喜歡自己的開始。',
    ]
    closing = _random_close(rng, a, p, pp, f, closing_style)
    if closing: out.append(closing)
    return out

def asm_status(rng, a, p, link, pp, f, n, closing_style='random'):
    """狀態貼 — 純現況,但每行不同前綴"""
    prefixes = [
        f'狀態:{p} 第 {_weeks(rng)} 週',
        f'今日:{rng.choice(["排水孔空","髮縫變窄","枕頭沒毛","清爽到底","頭皮乾爽"])}',
        f'近況:{rng.choice(["回購完成","三刷起跳","本月開銷","加價買大瓶"])}',
        f'更新:用滿一瓶,差不多 {_days(rng)} 天',
        f'結算:NT${_dollar(rng)} / {_ml(rng)}ml / 用完不換',
        f'進度:第 {rng.randint(2,5)} 罐,沒在掉了',
        f'紀錄:{rng.choice(["早晚各一次","只用晚上","運動後一定噴","出差必帶"])}',
        f'今早:{rng.choice(["洗完不油","摸不到屑","髮縫看不見","狀態超好"])}',
    ]
    rng.shuffle(prefixes)
    return prefixes[:n]

ASSEMBLERS = {
    'classic': asm_classic,
    'diary': asm_diary,
    'qa': asm_qa,
    'listicle': asm_listicle,
    'short_burst': asm_short_burst,
    'reverse': asm_reverse,
    'letter': asm_letter,
    'drama': asm_drama,
    'poetic': asm_poetic,
    'anti_ad': asm_anti_ad,
    'lesson': asm_lesson,
    'status': asm_status,
    'passionate': asm_passionate,
}


# ─── 5 種腔調 filter ─────────────

import re as _re

def _safe_replace(text, word, alt, max_times=1):
    """只在句首/標點後 或 整段獨立詞 替換,不全文亂改"""
    pattern = _re.compile(r'(^|[\n。!?,、 ])' + _re.escape(word) + r'(?=[,。!?\n、 ]|$)')
    count = [0]
    def repl(m):
        if count[0] >= max_times: return m.group(0)
        count[0] += 1
        return m.group(1) + alt
    return pattern.sub(repl, text)

def voice_mengxi(text, rng):
    """萌耍寶 — 句末加語氣,不亂改詞"""
    text = _safe_replace(text, '崩潰', '崩潰惹')
    if rng.random() < 0.4 and not text.endswith('嗚嗚'):
        text += ' 嗚嗚'
    return text

def voice_anshi(text, rng):
    """厭世 — 移除驚嘆號 + 句尾改厭世調"""
    text = text.replace('!','。')
    text = _safe_replace(text, '真的', '是啦')
    return text

def voice_baozao(text, rng):
    """暴躁 — 隨機開頭加髒話"""
    if rng.random() < 0.3 and not text.startswith('幹'):
        text = '幹 ' + text
    return text

def voice_wenqing(text, rng):
    """文青 — 用詞替換限制 1 次"""
    text = _safe_replace(text, '崩潰', '黯然')
    text = _safe_replace(text, '真的', '其實')
    return text

def voice_zhixing(text, rng):
    """知性 — 只在句首替換,不全文"""
    text = _safe_replace(text, '靠', '關於這點')
    text = _safe_replace(text, '真的', '客觀來說')
    return text

VOICES = {
    'default': lambda t, rng: t,
    'mengxi':  voice_mengxi,
    'anshi':   voice_anshi,
    'baozao':  voice_baozao,
    'wenqing': voice_wenqing,
    'zhixing': voice_zhixing,
}


# ─── 連結 12 種擺放 ─────────────
def place_link_none(rng, text, link, product): return text + '\n\n(連結我留言區放)'
def place_link_end_label(rng, text, link, product): return text + f'\n\n連結:{link}'
def place_link_end_naked(rng, text, link, product): return text + f'\n\n{link}'
def place_link_end_arrow(rng, text, link, product): return text + f'\n\n→ {link}'
def place_link_top(rng, text, link, product): return f'{link}\n先放這 ↓\n\n' + text
def place_link_embedded(rng, text, link, product):
    if product in text:
        i = text.find(product) + len(product)
        return text[:i] + f' ({link})' + text[i:]
    return text + f'\n{link}'
def place_link_dm(rng, text, link, product): return text + '\n\n(想要連結 DM 我)'
def place_link_self_only(rng, text, link, product): return text + '\n\n連結等下放留言區 ↓'
def place_link_middle(rng, text, link, product):
    """中段插入"""
    lines = text.split('\n')
    if len(lines) > 3:
        idx = rng.randint(1, len(lines)-2)
        lines.insert(idx, f'\n👉 {link}\n')
        return '\n'.join(lines)
    return text + f'\n\n👉 {link}'
def place_link_silent(rng, text, link, product):
    """安靜放,沒任何引導"""
    return text + f'\n\n{link}'
def place_link_callout(rng, text, link, product):
    """喊話式"""
    return text + f'\n\n看連結:\n{link}'
def place_link_question(rng, text, link, product):
    """問句帶連結"""
    return text + f'\n\n要看嗎? {link}'

LINK_PLACERS = [place_link_none, place_link_end_label, place_link_end_naked,
                place_link_end_arrow, place_link_top, place_link_embedded,
                place_link_dm, place_link_self_only, place_link_middle,
                place_link_silent, place_link_callout, place_link_question]


LENGTH_MODES = {
    'tiny':   (1, 2),
    'short':  (2, 3),
    'medium': (3, 5),
    'long':   (5, 8),
    'xlong':  (7, 12),
}


# ─── 避撞 + 生成 ─────────────

def gen_post(rng, agent, product, link, painpoint, feature, length='random', custom_target=None, used_signatures=None, closing_style='random', force_cta_block=True, cta_style='random'):
    if length == 'custom' and custom_target:
        if custom_target <= 50: n_low, n_high = 1, 2
        elif custom_target <= 100: n_low, n_high = 2, 3
        elif custom_target <= 200: n_low, n_high = 3, 5
        elif custom_target <= 350: n_low, n_high = 5, 8
        else: n_low, n_high = 7, 12
        actual = f'custom:{custom_target}'
    else:
        if length == 'random':
            length = rng.choices(['tiny','short','medium','long','xlong'], weights=[0,2,5,4,2])[0]
        n_low, n_high = LENGTH_MODES[length]
        actual = length

    n = rng.randint(n_low, n_high)

    # 避撞:取一組 (angle_idx, hook_idx, asm_key, voice_key) 不在 used_signatures
    asm_keys = list(ASSEMBLERS.keys())
    voice_keys = list(VOICES.keys())
    for _ in range(30):
        angle_idx = rng.randrange(len(ANGLES))
        hook_idx = rng.randrange(len(HOOKS))
        asm_key = rng.choice(asm_keys)
        voice_key = rng.choice(voice_keys)
        sig = (angle_idx, hook_idx, asm_key, voice_key)
        if used_signatures is None or sig not in used_signatures:
            if used_signatures is not None:
                used_signatures.add(sig)
            break

    assembler = ASSEMBLERS[asm_key]
    paragraphs = assembler(rng, agent, product, link, painpoint, feature, n, closing_style)

    # 60% 機率把 angle 放最前(取代或補在 hook 之前)
    if rng.random() < 0.6:
        angle_text = ANGLES[angle_idx](rng, agent, product, painpoint, feature)
        if asm_key == 'classic':
            paragraphs[0] = angle_text  # angle 取代 classic 的 hook
        else:
            paragraphs.insert(0, angle_text)
    else:
        # 否則 angle 放在中段(製造張力)
        angle_text = ANGLES[angle_idx](rng, agent, product, painpoint, feature)
        insert_pos = rng.randint(1, max(1, len(paragraphs)-1))
        paragraphs.insert(insert_pos, angle_text)

    # 30% 機率在某段落前加 TWIST(轉折詞)
    if rng.random() < 0.3 and len(paragraphs) > 2:
        twist = pick(rng, TWISTS)
        pos = rng.randint(1, len(paragraphs)-1)
        paragraphs[pos] = twist + ' ' + paragraphs[pos]

    # 拼接
    text_parts = [paragraphs[0]]
    for p in paragraphs[1:]:
        sep = rng.choices(['\n', '\n\n', ' '], weights=[3, 6, 1])[0]
        text_parts.append(sep)
        text_parts.append(p)
    text = ''.join(text_parts)

    # 同義詞替換
    for word, alts in SYNONYMS.items():
        if word in text and rng.random() < 0.25:
            text = text.replace(word, pick(rng, alts), 1)

    # 套腔調 filter
    text = VOICES[voice_key](text, rng)

    # 強化 CTA 區(獨立 block 加在文末,已含連結 + hashtag)
    if force_cta_block:
        text += '\n\n' + _force_cta_block(rng, agent, product, painpoint, feature, link, cta_style)
    else:
        placer = pick(rng, LINK_PLACERS)
        text = placer(rng, text, link, product)

    return text, actual, (hook_idx, asm_key, voice_key)


def gen_self_comment(rng, agent, product, painpoint, feature, link):
    n = rng.randint(3, 8)
    pool = [
        f'用到第 {n} 週了',
        f'用法 PS:不要過量,前 2 週沒感覺',
        f'{product} 是我目前唯一回購到第 {rng.randint(2,4)} 瓶的',
        f'連結:{link}',
        f'PS. 不是業配,我自己掏錢 {rng.randint(6,18)} 個月',
        f'忘記講價位 — NT${_dollar(rng)}',
        f'問哪買的人很多 → {link}',
        f'補一張對比照',
    ]
    return pick(rng, pool)

COMMENT_POOLS = {
    'support': ['加 1','有有有','我也試了 真的','看完直接下單','+1 求心得','姐妹+1','預定中'],
    'question': ['價位?','哪邊買?','配什麼用?','幾瓶有感?','味道接受嗎?','敏感肌可以?','成分是?'],
    'resonate': ['看到那段我哭了','原來不只我一個','PTSD 路過','同款痛苦人','我比你慘'],
    'add_info': ['我朋友也用','建議搭配按摩','吹頭髮前噴更猛','晚上洗最好','早晚各一次'],
    'skeptic': ['不是業配嗎','我用 N 週還沒感覺','個人差很多','太貴 pass','觀望中'],
    'meme': ['看完直接買 我有病','救救我我加入','XDDDD','腦袋自動加購','本來在減消費 又破功'],
}

def gen_5_comments(rng, agent, product, painpoint, feature):
    base = ['support','question','resonate']
    extras = rng.sample(['add_info','skeptic','meme'], 2)
    pools = base + extras
    rng.shuffle(pools)
    return [pick(rng, COMMENT_POOLS[p]) for p in pools[:5]]


def produce(agent_name, product, link, painpoint, feature, structure='random', count=1, seed=None,
            length='random', custom_target=None, closing_style='random', force_cta_block=True, cta_style='random'):
    agent = load_agent(agent_name)
    if not agent: return [{'error': f'agent {agent_name} not found'}]
    if agent.get('sample_count', 0) == 0 and agent_name != 'Momo':
        return [{'error': f'{agent_name} 還沒訓練'}]
    if agent.get('sample_count', 0) == 0:
        m1 = load_agent('Mom1')
        if m1: agent['corpus'] = m1.get('corpus', {})

    rng = _rng(seed)
    used_sigs = set()
    results = []
    for _ in range(count):
        try:
            post, actual, sig = gen_post(rng, agent, product, link, painpoint, feature, length, custom_target, used_sigs, closing_style, force_cta_block, cta_style)
        except Exception as e:
            post, actual, sig = f'[生成失敗: {e}]', 'error', None
        results.append({
            'agent': agent_name,
            'niche': agent.get('niche'),
            'length_mode': actual,
            'signature': str(sig),
            'post': post,
            'self_comment': gen_self_comment(rng, agent, product, painpoint, feature, link),
            'others': gen_5_comments(rng, agent, product, painpoint, feature),
            'char_count': len(post),
        })
    return results

STRUCTURES = {'random': ('🎲 隨機', None)}

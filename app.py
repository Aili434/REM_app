from datetime import datetime
import random
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# 今日の名言リスト
QUOTES = [
    {
        "text": "小さな一歩を積み重ねることが、やがて大きな景色をつくる。",
        "author": "REM Daily Note",
    },
    {
        "text": "視点を少し変えるだけで、立ち止まっていた場所が新しい出発点になる。",
        "author": "REM Mindset",
    },
    {
        "text": "完璧を目指すより、今日の自分の心地よさをひとつ選ぼう。",
        "author": "REM Relax & Enjoy",
    },
    {
        "text": "深呼吸ひとつで、心と脳の余白はいつでも取り戻せる。",
        "author": "REM Breath",
    },
]

# 整うレシピ 5種類
RECIPES = [
    {
        "id": "recipe-1",
        "tag": "リラックス・温活",
        "title": "1. 生姜と白ねぎの豆乳みそスープ",
        "time": "調理時間：10分",
        "summary": "胃腸をやさしく温め、夜の緊張をゆるめる一杯。",
        "ingredients": "無調整豆乳 200ml、だし汁 100ml、みそ 大さじ1、おろし生姜 小さじ1、白ねぎ 1/3本",
        "point_tip": "寝る前のリラックスタイムや、忙しい日の夕食におすすめです。",
    },
    {
        "id": "recipe-2",
        "tag": "集中力サポート",
        "title": "2. サーモンとアボカドの彩りポキボウル",
        "time": "調理時間：10分",
        "summary": "良質な脂質とたんぱく質を手軽にとれるバランスボウル。",
        "ingredients": "刺身用サーモン 80g、アボカド 1/2個、玄米または雑穀ご飯 1膳、醤油・ごま油 各小さじ1、白ごま",
        "point_tip": "午後のパフォーマンスを整えたいランチにぴったりです。",
    },
    {
        "id": "recipe-3",
        "tag": "腸から整える",
        "title": "3. 塩麹チキンと彩り蒸し野菜のワンプレート",
        "time": "調理時間：15分",
        "summary": "発酵調味料のうま味で満足感がありながら軽やかな一皿。",
        "ingredients": "鶏むね肉 120g、塩麹 大さじ1、ブロッコリー・パプリカ・かぼちゃ 適量、オリーブオイル 少々",
        "point_tip": "作り置きにも向いており、食事の迷いを減らせます。",
    },
    {
        "id": "recipe-4",
        "tag": "朝のスイッチ",
        "title": "4. バナナとカカオのオーツミルク・スムージー",
        "time": "調理時間：5分",
        "summary": "自然な甘みと食物繊維で、穏やかにエネルギーを満たす朝のドリンク。",
        "ingredients": "バナナ 1本、オーツミルク 180ml、純ココア 小さじ2、くるみ 3粒",
        "point_tip": "食欲がわかない朝でも無理なく栄養補給ができます。",
    },
    {
        "id": "recipe-5",
        "tag": "夜のクールダウン",
        "title": "5. カモミールとはちみつのホットりんごコンポート",
        "time": "調理時間：12分",
        "summary": "温かい果実とハーブの香りで、一日の終わりに心を落ち着けるデザート。",
        "ingredients": "りんご 1/2個、カモミールティー 150ml、はちみつ 小さじ2、シナモン 少々",
        "point_tip": "甘いものを楽しみながらゆったり気分を切り替えたい夜に。",
    },
]

# レジャー・イベント情報
EVENTS = [
    {
        "id": "event-1",
        "category": "自然・リフレッシュ",
        "title": "朝の公園ウォーキング＆青空ストレッチ会",
        "place": "都市緑地公園・芝生広場",
        "schedule": "毎週土曜 08:30〜09:30",
        "description": "朝の光を浴びながら30分のウォーキングと呼吸法を行い、週末のスタートを軽やかに整えます。",
    },
    {
        "id": "event-2",
        "category": "体験・ワークショップ",
        "title": "季節のハーブティーブレンド体験",
        "place": "ボタニカルラウンジ アトリエ",
        "schedule": "今週末 14:00〜15:30",
        "description": "気分や体調に合わせて数種類のハーブを調合し、自分だけのオリジナルブレンドを持ち帰れます。",
    },
]

# マインドセット記事
MINDSETS = [
    {
        "id": "mind-1",
        "theme": "思考の余白をつくる",
        "title": "「〜しなければならない」を「〜してみたい」に言い換える",
        "summary": "義務感でいっぱいになったときは、語尾を少し変えるだけで脳のプレッシャーが和らぎます。",
        "action": "今日やることを1つだけ選び、「今日はこれを試してみよう」と言葉にしてみる。",
    },
    {
        "id": "mind-2",
        "theme": "比較を手放す",
        "title": "比べる相手を「昨日の自分」に戻す習慣",
        "summary": "SNSや周囲のスピードに焦りを感じたら、自分が積み重ねてきた小さな変化に意識を向け直します。",
        "action": "今週できたこと・続けられたことを3つメモに書き出す。",
    },
    {
        "id": "mind-3",
        "theme": "感情のラベリング",
        "title": "モヤモヤを「事実」と「解釈」に分けてみる",
        "summary": "不安が大きく見えるときは、実際に起きたことと頭の中の想像が混ざっていることが多くあります。",
        "action": "Re_Positive に今の気持ちを書き出し、別の角度からの解釈を受け取ってみる。",
    },
]

# 初期の記録・投稿
INITIAL_POSTS = [
    {
        "id": "post-1",
        "category": "レシピ実践",
        "user": "REM Member",
        "title": "生姜と白ねぎの豆乳みそスープを作りました",
        "comment": "体がぽかぽかして、夜のスマホ時間が自然と減りました。",
        "earnedPoints": 30,
        "createdAt": "2026-12-06 20:15",
    },
    {
        "id": "post-2",
        "category": "リラックス・行動記録",
        "user": "REM Member",
        "title": "昼休みに10分だけ外を歩いて深呼吸",
        "comment": "デスクから離れるだけで午後の集中力がぐっと戻りました。",
        "earnedPoints": 20,
        "createdAt": "2026-12-07 12:30",
    },
]

# ポイント交換アイテム
REWARDS = [
    {
        "id": "reward-1",
        "title": "オーガニックハーブティー＆アロマミスト",
        "cost": 80,
        "note": "おうちのリラックスタイムに使えるお買い物チケット",
    },
    {
        "id": "reward-2",
        "title": "オーガニック食材・デリ 500円分クーポン",
        "cost": 50,
        "note": "整うレシピの食材購入に利用可能",
    },
    {
        "id": "reward-3",
        "title": "カフェ＆ブックストア 1,500円分ギフト",
        "cost": 150,
        "note": "週末の気分転換や読書タイムのご褒美に",
    },
]

STATE = {
    "points": 120,
    "posts": INITIAL_POSTS,
    "exchanges": [],
    "re_positive_logs": [
        {"pattern": "比較・焦り傾向", "input": "周りと比べて焦ってしまう"},
        {"pattern": "疲労・休息サイン", "input": "なんだか疲れが抜けない"},
    ],
}


def analyze_and_reframe(text: str) -> dict:
    raw = (text or "").strip()
    if not raw:
        raw = "周りと比べて焦ってしまう"

    rules = [
        (
            ["焦る", "遅れ", "間に合わない", "比べて", "劣って"],
            "比較・焦り傾向",
            "「周りと比べて焦ってしまう」という気持ちは、それだけ自分が大切にしたい基準や向上心を持っているサインです。",
            "自分のペースで着実に積み上げれば大丈夫。今日できた1ミリの前進に目を向けてみよう。",
            "事実（いま取り組んでいる最中）と解釈（遅れているという思い込み）を分けてみましょう。",
        ),
        (
            ["疲れ", "だるい", "眠い", "しんどい", "限界", "忙しい"],
            "疲労・休息サイン",
            "「疲れや重だるさを感じる」のは、これまで一生懸命に動いて心と体が休息を求めている大切なサインです。",
            "今はエネルギーを充電する時間。しっかり休んで整えたあとに、また心地よく進もう。",
            "優先順位を1つ減らし、今日は「休むこと」自体を予定に入れてみましょう。",
        ),
        (
            ["不安", "怖い", "自信ない", "失敗", "ダメ", "無理"],
            "完璧主義・慎重傾向",
            "「不安や自信のなさがある」のは、新しいことに真剣に向き合い、より良くしたいと願っている証拠です。",
            "完璧じゃなくていい。まずは60点で小さく試しながら、自分らしい答えを見つけていこう。",
            "「もし失敗しても学びになる」と仮定すると、どんな小さな一歩が踏み出せそうでしょうか？",
        ),
    ]

    for keywords, pattern, empathy, reframe, hint in rules:
        if any(k in raw for k in keywords):
            return {
                "input": raw,
                "pattern": pattern,
                "empathy": empathy,
                "reframe": reframe,
                "hint": hint,
            }

    return {
        "input": raw,
        "pattern": "内省・気づき傾向",
        "empathy": f"「{raw}」と感じているのは、今の自分の本音や大切にしたい価値観に気づけた大切な瞬間です。",
        "reframe": f"もしこの出来事が新しいヒントをくれているとしたら？「{raw}」という経験から、どんな心地よさを選びたいかな？",
        "hint": "感情を否定せず紙や画面に書き出した時点で、すでに客観視の第一歩ができています。",
    }


def build_thinking_summary() -> dict:
    logs = STATE["re_positive_logs"]
    total = len(logs)
    counts = {}
    for item in logs:
        p = item["pattern"]
        counts[p] = counts.get(p, 0) + 1

    breakdown = [
        {
            "pattern": k,
            "count": v,
            "percent": round((v / total) * 100) if total else 0,
        }
        for k, v in sorted(counts.items(), key=lambda x: x[1], reverse=True)
    ]
    top_pattern = breakdown[0]["pattern"] if breakdown else "データ蓄積中"
    return {
        "totalCount": total,
        "topPattern": top_pattern,
        "breakdown": breakdown,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state", methods=["GET"])
def get_state():
    quote = random.choice(QUOTES)
    return jsonify(
        {
            "points": STATE["points"],
            "quote": quote,
            "recipes": RECIPES,
            "events": EVENTS,
            "mindsets": MINDSETS,
            "posts": STATE["posts"],
            "rewards": REWARDS,
            "exchanges": STATE["exchanges"],
            "analytics": build_thinking_summary(),
        }
    )


@app.route("/api/re-positive", methods=["POST"])
def api_re_positive():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    result = analyze_and_reframe(text)
    STATE["re_positive_logs"].insert(
        0, {"pattern": result["pattern"], "input": result["input"]}
    )
    result["analytics"] = build_thinking_summary()
    return jsonify(result)


@app.route("/api/posts", methods=["POST"])
def api_create_post():
    data = request.get_json(silent=True) or {}
    category = (data.get("category") or "リラックス・行動記録").strip()
    title = (data.get("title") or "").strip() or "今日の整う記録"
    comment = (data.get("comment") or "").strip() or "自分のペースで一歩進められました。"

    point_map = {
        "レシピ実践": 30,
        "リラックス・行動記録": 20,
        "マインドセット・気づき": 40,
    }
    earned = point_map.get(category, 25)

    post = {
        "id": f"post-{len(STATE['posts']) + 1}",
        "category": category,
        "user": "REM Member",
        "title": title,
        "comment": comment,
        "earnedPoints": earned,
        "createdAt": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    STATE["posts"].insert(0, post)
    STATE["points"] += earned

    return jsonify({"post": post, "points": STATE["points"]}), 201


@app.route("/api/exchange", methods=["POST"])
def api_exchange():
    data = request.get_json(silent=True) or {}
    reward_id = data.get("reward_id")
    target = next((r for r in REWARDS if r["id"] == reward_id), None)

    if not target:
        return jsonify({"error": "交換アイテムが見つかりません"}), 404

    if STATE["points"] < target["cost"]:
        return jsonify({"error": "ポイントが足りません"}), 400

    STATE["points"] -= target["cost"]
    record = {
        "id": f"ex-{len(STATE['exchanges']) + 1}",
        "title": target["title"],
        "cost": target["cost"],
        "exchangedAt": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    STATE["exchanges"].insert(0, record)

    return jsonify(
        {
            "exchange": record,
            "points": STATE["points"],
            "exchanges": STATE["exchanges"],
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

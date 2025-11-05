import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# .envファイルから環境変数を読み込み
load_dotenv()

# APIキーを設定
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def generate_word_info(word: str) -> dict:
    """
    英単語の情報をChatGPT APIで取得
    """

    prompt = f"""
英単語「{word}」について、以下のJSON形式で情報を返してください：

{{
  "word": "{word}",
  "frequency_stars": 4,
  "cefr_level": "B2",
  "pronunciation": {{
    "us": "/rɪˈfɝː/",
    "uk": "/rɪˈfɜː/"
  }},
  "meanings": [
    {{"pos": "動詞（他動詞）", "definition": "～を参照する、～を言及する"}},
    {{"pos": "動詞（自動詞）", "definition": "言及する、参照する"}}
  ],
  "idioms": [
    {{"phrase": "refer to", "meaning": "～を参照する、～に言及する"}},
    {{"phrase": "refer A to B", "meaning": "AをBに紹介する"}}
  ],
  "examples": [
    {{"en": "He referred to the latest report during his presentation.", "ja": "彼はプレゼン中に最新のレポートに言及しました。"}},
    {{"en": "Please refer to page 10 for more details.", "ja": "詳細は10ページを参照してください。"}}
  ],
  "etymology": "ラテン語のreferre（re-「戻る」+ ferre「運ぶ」）から",
  "conjugations": {{
    "present": "refer",
    "past": "referred",
    "past_participle": "referred",
    "present_participle": "referring"
  }},
  "related_words": {{
    "synonyms": ["mention", "cite", "allude"],
    "antonyms": ["ignore"],
    "derivatives": ["reference", "referral", "referee"]
  }}
}}

必ずこの形式のJSONのみを返してください。
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "あなたは英語学習アプリのための単語情報生成AIです。指定されたJSON形式で正確に情報を返してください。"},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0.7
    )

    result = json.loads(response.choices[0].message.content)
    return result


# 実行例
if __name__ == "__main__":
    # ユーザーから単語を入力
    word = input("調べたい英単語を入力してください: ").strip()

    if not word:
        print("単語が入力されていません。")
        exit()

    print(f"\n'{word}' の情報を取得中...\n")

    try:
        word_info = generate_word_info(word)

        # 結果を見やすく表示
        print("=" * 50)
        print(json.dumps(word_info, ensure_ascii=False, indent=2))
        print("=" * 50)

        # 各項目へのアクセス例
        print(f"\n【単語】 {word_info['word']}")
        print(f"【頻出度】 {'★' * word_info['frequency_stars']}")
        print(f"【レベル】 {word_info['cefr_level']}")
        print(f"【発音(米)】 {word_info['pronunciation']['us']}")
        print(f"【発音(英)】 {word_info['pronunciation']['uk']}")

        print(f"\n【意味】")
        for i, meaning in enumerate(word_info['meanings'], 1):
            print(f"  {i}. [{meaning['pos']}] {meaning['definition']}")

        print(f"\n【イディオム・フレーズ】")
        for i, idiom in enumerate(word_info['idioms'], 1):
            print(f"  {i}. {idiom['phrase']} - {idiom['meaning']}")

        print(f"\n【例文】")
        for i, example in enumerate(word_info['examples'], 1):
            print(f"  {i}. {example['en']}")
            print(f"     {example['ja']}")

        print(f"\n【語源】")
        if 'etymology' in word_info:
            print(f"  {word_info['etymology']}")
        else:
            print(f"  情報なし")

        if 'conjugations' in word_info:
            print(f"\n【活用形】")
            conj = word_info['conjugations']
            print(f"  現在形: {conj['present']}")
            print(f"  過去形: {conj['past']}")
            print(f"  過去分詞: {conj['past_participle']}")
            print(f"  現在分詞: {conj['present_participle']}")

        if 'related_words' in word_info:
            print(f"\n【関連語】")
            rel = word_info['related_words']
            print(f"  類義語: {', '.join(rel['synonyms'])}")
            print(f"  対義語: {', '.join(rel['antonyms'])}")
            print(f"  派生語: {', '.join(rel['derivatives'])}")

    except Exception as e:
        print(f"エラーが発生しました: {e}")

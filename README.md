<h1 align="center">あいうえお工房　/　Aiueo Studio</h1>

<p align="center"><b>Tripoでつくった顔に、まばたきと「あいうえお」を。</b><br>
日本語の口の形を、正面から真横まで4方向で見比べられるBlender表情制作キットです。</p>
<p align="center"><a href="https://github.com/ShibaPapaMikami/AiueoStudio/archive/refs/tags/v0.3.0-beta.1.zip"><b>Windows版 ZIP をダウンロード</b></a>　·　<a href="docs/manual.ja.md">操作ガイド</a>　·　<a href="https://tripo.pxf.io/yZXrkV?p.invite_code=HQ2VPA">Tripoを開く（PR）</a></p>

![桃色の髪の騎士がまばたきし、5母音を発音する4方向のBlenderレンダー](docs/expressions.gif)

<p align="center"><sub>左から正面・45°・75°・90°　｜　騎士 1A　｜　Windows・Blender 4.4・Python 3.10　｜　ベータ版</sub></p>

**まずは同梱の騎士で試せます。** サンプルの実行にはTripoの登録もクレジットも不要です。現在は騎士の頭部3種類で検証した実験版です。髪、瞳、鎧、口内は騎士の素材を使います。

## まず動かす

1. Windowsで [Blender 4.4](https://download.blender.org/release/Blender4.4/) と [Python 3.10](https://www.python.org/downloads/windows/) を用意します。動画まで作る場合は [FFmpeg](https://ffmpeg.org/download.html) の ffmpeg と ffprobe を PATH に追加します。
2. ZIPを展開し、初回は **Setup.cmd** を実行します。専用の仮想環境にPythonパッケージをインストールします。
3. **Start.cmd** を開き、1Aのまま「表情を作成」を押します。「結果フォルダを開く」から **Check.jpg** を確認してください。

| 見たいもの | 開くファイル |
| --- | --- |
| 10ポーズを一度に比較 | [Check.jpg の見本](sample.jpg) |
| Blenderで再生 | Animation.blend |
| 閉じ口・5母音・まばたきを個別に調整 | Manual.blend |
| 顔全体と口元を同時に再生 | Preview.mp4（動画出力を選択した場合） |

## 自分の顔をTripoで作る

**[Tripoで頭部を作る（PR・紹介リンク）](https://tripo.pxf.io/yZXrkV?p.invite_code=HQ2VPA)**

このリンクを通じて登録・購入すると、作者が報酬を受け取る場合があります。紹介リンクの利用は任意です。Tripoでの生成には別途クレジットが必要な場合があります。

| 工程 | 騎士で試した方法 |
| --- | --- |
| 01　原画 | 髪を外した正面の頭部を用意し、「え」の口で上下の唇を少し離します。 |
| 02　Tripo | Smart Mesh P2.0、四角形、目標5,000面で複数案を生成。目尻・鼻先・顎が近いものを選び、単一メッシュの頭部FBXを書き出します。 |
| 03　工房 | 「FBXを選ぶ」で読み込みます。入力の頭部をベースに唇を接合し、眼球と口内を組み込みます。 |
| 04　仕上げ | 「う」の横顔や「い→う→え」の途中を確認し、口の高さ・奥行き・幅、歯・舌・まつ毛・白目の色を調整します。 |

別のキャラクターへの適用は試験段階です。全身や髪の一体化したモデル、両目が独立していないモデルは想定外です。全身リグ、VRM出力、音声からのリップシンクは含みません。

## なぜ口元を作り直すのか

前歯の間に黒い線が残ると、小さな口でも目立ちます。騎士では上の歯を滑らかな弧に作り替え、横から見て頬を突き抜けないように曲がり具合を調整しました。

![上段は修正前、下段は修正後。あ・い・え・おの上の歯を比較](docs/teeth.png)

## データと利用について

処理はPC内で行い、入力FBXを残して実行ごとに新しいフォルダへ保存します。Tripoへの自動送信・自動生成は行いません。紹介ボタンを押したときだけブラウザで外部サイトを開きます。

[詳しい使い方と対応条件](docs/manual.ja.md) · [English](docs/english.md) · [不具合を報告](https://github.com/ShibaPapaMikami/AiueoStudio/issues)

不具合の報告には使用したバージョンと症状を添えてください。ログにはPC内のパスやファイル名が入るため、公開前に取り除いてください。コードと同梱素材の再配布・商用利用に関するライセンスは未設定です。

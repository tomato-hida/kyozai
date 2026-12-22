# AI に読ませる教材置き場

ここにあるのは、AI に読ませるための教材です。人は、読む必要はありません。自分の AI に渡してください。AI が、あなたに合わせて説明し、作業を案内します。

人が見る図（データの流れ、置き場所、進め方、順番）：https://tomato-hida.github.io/kyozai/

## 使い方

書く AI（Claude Code など）に、次の文を貼ります。`○○市` は自分の自治体に書き換えてください。

```
○○市の議会の記録を読みやすく並べたサイト（みらい議会など）を作りたいです。
次の教材を、要約せずに全部読んでください。
https://github.com/tomato-hida/kyozai
README にある「AI が字のまま読むための URL」も、全部開いて読んでください。
開けない URL があったら、読んだことにせず、開けないと言って、そこで止まってください。流れや進め方を、自分で作って出さないでください。
そのときは、下の URL（教材を1つにまとめたもの）を私がブラウザで開いて、中身を全部コピーして、ここに貼るやり方を、私のパソコンやスマホに合わせて教えてください。私が開くのは、この URL の1つだけです。手順の中には、この URL だけを書いてください。URL を書くときは、リンクの形（[ ]( ) など）にせず、そのままの字で、1行に1つだけ書いてください。
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/all-in-one.md
読んだら、まず全体の流れを、専門用語を使わずに説明してください。
そのあと、私の使っている AI と環境でできる進め方と、できるものの違いを見せて、私に選ばせてください。
決まったら、一つずつ案内してください。
```

AI が「URL を開けません」と言ったら、all-in-one.md を開いて、中身を全部コピーして貼るか、ファイルを添付してください。下の9つを1つにまとめたものです。Gemini（ログインなし）では、1回で貼れました（2026年12月）。

- 字だけの画面（全部コピーするとき）：https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/all-in-one.md
- GitHub の画面（ファイルを保存するとき）：https://github.com/tomato-hida/kyozai/blob/main/mirai-gikai/all-in-one.md

## 入っている教材

| フォルダ | 何を作るか |
|---|---|
| [mirai-gikai/](mirai-gikai/README.md) | 自分の自治体の「みらい議会」（議会の記録を、読みやすく並べたサイト）。箱の中で作る AI（Muse など）では、みらい議会とは別のサイトを一から作る進め方もある |

この教材だけで、まっさらなパソコンが最後まで通るかは、まだ試していません（2026年12月）。つまずいた所があれば、このリポジトリの Issues で教えてください。

## AI が字のまま読むための URL

`mirai-gikai/` の9つです。上から順に、全部読んでください。

```text
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/README.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/01-data-flow.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/02-placement.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/03-setup-steps.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/04-checks.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/05-roles.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/06-first-session.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/07-box-ai.md
https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/08-after-publish.md
```

## 利用の条件

この教材は [CC BY 4.0](LICENSE) です。自由に使って、直してかまいません。作った人（とまと）の名前と、この教材の URL（https://github.com/tomato-hida/kyozai ）を書いてください。教材に出てくる高山版のプログラムは別の条件（AGPL-3.0）です。

## 作った人

とまと（個人）。実際に動かしているサイト：[みらい議会＠高山市](https://mirai-gikai-takayama.vercel.app)

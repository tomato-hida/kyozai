# AI に読ませる教材置き場

ここにあるのは、AI に読ませるための教材です。人は、読む必要はありません。自分の AI に渡してください。AI が、あなたに合わせて説明し、作業を案内します。

人が見る図（データの流れ、置き場所、進め方、順番）：https://tomato-hida.github.io/kyozai/

## 使い方

書く AI（Claude Code など）に、次の文を貼ります。`○○市` は自分の自治体に書き換えてください。

```
○○市のみらい議会を作りたいです。
この教材を全部読んで、進め方を教えてください。
https://github.com/tomato-hida/kyozai
読めなかったら、読んだことにせず、読めないと言ってください。
```

AI が「読めません」と言ったら、下の URL をブラウザで開き、中身を全部コピーして（パソコンなら Ctrl+A、Ctrl+C）、同じチャットに貼ってください。教材を1つにまとめたものです。Gemini（ログインなし）では、1回で貼れました（2026年12月）。

https://raw.githubusercontent.com/tomato-hida/kyozai/main/mirai-gikai/all-in-one.md

## AI へ

1. 下の「AI が字のまま読むための URL」を、全部開いて読む。開けないものがあれば、読んだことにせず、どれが開けなかったかを人に伝える。読んでいないのに、流れや進め方を自分で作って出さない。
2. 読んだら、全体の流れを、専門用語を使わずに説明する。
3. 人の環境（パソコンの種類、使っている AI、持っているアカウント）を、聞くか調べる。
4. 進め方（A1・A2・B）と、できるものの違いを見せて、人に選んでもらう。自分で選ばない。
5. 作り始めるのは、人が「着手する」と言ってから。
6. URL を人に伝えるときは、リンクの形（`[ ]( )` など）にせず、そのままの字で、1行に1つ書く。

くわしくは [mirai-gikai/README.md](mirai-gikai/README.md) の「案内する AI へ」。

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

# BtoB社長ラジオ（旧称：ひとり社長ラジオ） — Podcast RSS フィード

GitHub Pages でホスティングしている「BtoB社長ラジオ」の配信用リポジトリ。
2026-12-12、番組名を「ひとり社長ラジオ」から「BtoB社長ラジオ」に変え、画像をYouTubeのアイコン（cover_btob.jpg）にし、YouTubeの第3〜9回（2026/10〜12のゲスト回）を足した。
リポジトリ名とフィードのURLは、Spotify・Apple・Amazonに登録済みなので変えない（変えると3つとも届かなくなる）。

- **RSSフィード**: https://yazuyayazuya3836-maker.github.io/hitori-radio-feed/feed.xml
- **Spotify（登録済み 2026-08-30）**: https://open.spotify.com/show/0p6jqbhvIrGoloGmMtKN4k
- **Apple Podcasts（登録済み 2026-08-30・公開済み）**: https://podcasts.apple.com/us/podcast/id6806688752 （番組ID 6806688752）
- **Amazon Music / Audible（登録済み 2026-08-30・ACTIVE）**: 管理は podcasters.amazon.com
- **YouTube Music（2026-09-12 方式確定）**: RSS取り込みは音声動画がチャンネルに公開され動画版と重複するため**廃止**。代わりに**実写動画版をStudioのポッドキャスト（再生リスト型）に追加**して配信（新エピソードは動画をポッドキャスト再生リストに入れるだけ）。ポッドキャストは BtoB社長ラジオのチャンネルの「BtoB社長ラジオ」（再生リスト PLL6_WifOTkO0、https://music.youtube.com/playlist?list=PLL6_WifOTkO0 ）。2026-12-13 に名前・説明・正方形の画像（cover_btob.jpg）・言語（日本語）を直した。**RSSフィードには接続しない**
- **LISTEN（登録済み 2026-12-12・Verified）**: https://listen.style/p/btob-shacho-radio （個人GmailのGoogleでログイン、@toriya_naohiro）。同じRSSを取り込み、AIで文字起こしして公開する。持ち主の確認用リンク https://listen.style/p/btob-shacho-radio?26trsCPQ を番組説明（episodes.json の channel.description）の最後に入れてあるので消さない
- **stand.fm（2026-09-12 開設・手動アップ方式）**: チャンネル https://stand.fm/channels/6aa545850ddda09476bb22db （Google連携=hitorishacho777@gmail.com）。**RSS取り込み非対応**のため毎回PCサイトからMP3を直接アップする（下記手順）。2026-12-13 に第3〜9回を上げ、名前・アイコンもBtoB社長ラジオに変えた。**一旦ストップ**（2026-12-13、鳥屋さん「消さなくていいけど、一旦ストップで」。チャンネルと10本は消さず、新しい回は上げない。再開は鳥屋さんが言ったら。パソコンで完結しないため、受託の配信先にも入れない）

## 配信の仕組み

```
MP3をepisodes/に置く → episodes.json追記 → build_feed.py → git push
        ↓
GitHub Pages が feed.xml を公開（数分）
        ↓
Spotify等が自動取得（登録済みプラットフォームは以後ぜんぶ自動）
```

**エピソード追加後にSpotify側での操作は一切不要**。フィード更新から数時間以内に自動反映される。

## Spotify初回登録フロー（完了済み・記録用）

1. creators.spotify.com → 右上アバター → 「新しい番組の追加」
2. 「既存の番組の検索」→ Where's your show hosted? → **Somewhere else**
3. フィードURLを貼る → 「正しく入力されているようです」→ 次へ
4. 所有権確認: 8桁コードが **naohiro.toriya@birdy-official.com**（フィードのitunes:owner）に届く → 入力
5. 国=Japan / 言語=Japanese / プロバイダー=その他 / カテゴリー=Business & Technology（Entrepreneurship, Business, Marketing）→ 送信

## 他プラットフォーム（初回だけ登録が必要・以後は自動）

RSSは共通なので、**各サービスに1回フィードURLを登録すれば、以後のエピソードは全部自動配信**される。

- ~~Apple Podcasts~~: 登録済み。管理は podcastsconnect.apple.com（Apple ID=yazuyayazuya3836@gmail.com）
- ~~Amazon Music / Audible~~: 登録済み。※確認メールはGmailのリンク保護が先にトークンを踏んで自動完了することがある（「already claimed」表示=成功）
- ~~YouTube Music~~: 済み（上の「YouTube Music」。RSS取り込みは使わない）
- 上記に登録すると Podcast Index 系の小さいアプリ（Overcast, Pocket Casts等）にも波及する

## 自動の配信（2026-12-12〜）

YouTube「BtoB社長ラジオ」に新しい回が出ると、このMacの launchd `com.birdy.btob-podcast`（`~/.local/share/btob-podcast/`、説明は同じフォルダの README.md）が15分以内に拾い、下の手順を自動で行って push する。終わると Chatwork「【内部】SNS投稿」に知らせが来る。手で足すのは、YouTubeに出さない回などだけ。手で作業するときは、終わったら必ず push する（上げていない変更があると自動の仕組みは止まる）。

## エピソード追加手順

YouTubeの回を足すときは、YouTubeの音声を 64kbps・モノラル・-16 LUFS のMP3にして `episodes/btob_<動画ID>.mp3` に置く（1時間で約29MB。GitHubは1ファイル100MBまで、サイト全体は1GBまでなので、軽くしておく）。
説明文はYouTubeの説明欄の頭に1〜2行の紹介を足し、「チャンネル登録はこちら」を「動画版（YouTube）はこちら＋その回のリンク」に置き換える。

1. MP3 を `episodes/` に置く（1ファイル100MB未満。`ep003.mp3` は取り下げた回が使っていたので使わない）
2. `episodes.json` の `episodes` 配列にエントリを追記
3. `python3 build_feed.py` で `feed.xml` を再生成
4. `git add -A && git commit -m "epXXX" && git push` → 数分でPages反映、各プラットフォームが自動取得

このMac（2026-12〜のAir）からの push は、キーチェーンの github-hitori-radio-feed（GitHubのきめ細かいトークン「BtoB社長ラジオ配信」、このリポジトリだけ・Contents 読み書き、期限 2027-12-12）を使う：

```
GIT_ASKPASS=~/.local/share/hitori-radio-feed/git-askpass.sh GIT_TERMINAL_PROMPT=0 git -c credential.helper= push origin main
```

期限が切れたら github.com/settings/personal-access-tokens の「BtoB社長ラジオ配信」で Regenerate し、Chromeの「Copy token」でコピーして `security add-generic-password -U -a yazuyayazuya3836-maker -s github-hitori-radio-feed -w "$(pbpaste)"` で入れ直す（アプリ内ブラウザのコピーはMacのクリップボードに届かない）。

## stand.fm へのエピソード追加手順（2026-12-13 から一旦ストップ。再開するときに使う）

2026-12-13 に、ゲスト7回（第3〜9回）をこの手順で上げた（放送ID 6b1de995…・6b1dea50…・6b1deabb…・6b1deb16…・6b1deb65…・6b1debbe…・6b1dec11…）。

1. Chrome（Claude in Chrome）で stand.fm に「Googleでログイン」→ **hitorishacho777@gmail.com**。個人Gmail（yazuyayazuya3836）で入ると放送0本の別アカウント「bass」になるので使わない。アカウント設定（/account）の「Google連携」で、どのアドレスで入っているか確かめる
2. https://stand.fm/episodes/new を開き、ファイル入力が2つ出るまで待つ
3. ページ内JSで github.io のMP3（episodes/btob_<動画ID>.mp3）と cover_btob.jpg を fetch し（GitHub Pages は CORS が *）、DataTransfer で input[type=file] の [0]=音源・[1]=放送画像に入れて change を発火
4. タイトル（**40字以内**。YouTubeのタイトルは長いので短く書き直す）・説明（episodes.json の description＋「#BtoB社長ラジオ #経営 #社長 #起業」、2500字以内）を、React向けに value のセッターで入れて input イベント
5. 公開範囲・カテゴリ・露骨な表現は react-select。placeholder「選択してください」の control に mousedown → 選択肢（div[class*=-option]）を click で「全体に公開」「ビジネス」「露骨な表現を含まない」。BGMは選ばない。AI記事化も使わない
6. 収録時間が動画の長さと合うかを見て「投稿する」。「音声と画像をアップロード中」→「放送の公開処理中」→ /episodes/<id> に移れば完了（1本30秒〜1分半）。アップロード中はタブを閉じない
- チャンネル名/アイコン/説明の編集は**スマホアプリのみ**（2026-12-13 にもPCに編集画面が無いことを確認）。名前は「BtoB社長ラジオ」、画像は cover_btob.jpg

## 注意

- このリポジトリは **public**（Podcast配信の性質上、音源・フィードは公開）
- カバーアートは `cover_btob.jpg`（3000x3000、YouTubeのアイコンの元画像1254x1254を拡大）。古い `cover.jpg`（ひとり社長）は使っていない
- `python3 build_feed.py` は feed.xml と index.html（番組ページ）の両方を作り直す
- 連絡先メール（itunes:owner）は episodes.json で管理。Spotify登録時の所有権確認コードはこのメールに届く

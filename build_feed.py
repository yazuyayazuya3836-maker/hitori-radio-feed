#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""episodes.json から Podcast RSS (feed.xml) を生成する。

使い方:
  1. episodes/ に MP3 を置く
  2. episodes.json の "episodes" にエントリを追記
  3. python3 build_feed.py
  4. git add -A && git commit && git push  → GitHub Pages が自動配信
"""
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "episodes.json")))
ch = data["channel"]
base = ch["link"].rstrip("/")


def fmt_duration(sec):
    h, rest = divmod(int(sec), 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


items = []
for ep in data["episodes"]:
    path = os.path.join(HERE, ep["file"])
    size = os.path.getsize(path)
    url = f'{base}/{ep["file"]}'
    summary = escape(ep["description"].split("\n")[0])
    items.append(f"""    <item>
      <title>{escape(ep["title"])}</title>
      <link>{escape(ch["link"])}</link>
      <guid isPermaLink="false">{escape(ep["guid"])}</guid>
      <pubDate>{ep["pub_date"]}</pubDate>
      <enclosure url="{escape(url)}" length="{size}" type="audio/mpeg"/>
      <itunes:duration>{fmt_duration(ep["duration_sec"])}</itunes:duration>
      <itunes:episode>{ep["episode_number"]}</itunes:episode>
      <itunes:episodeType>full</itunes:episodeType>
      <itunes:explicit>false</itunes:explicit>
      <itunes:summary>{summary}</itunes:summary>
      <description><![CDATA[{ep["description"].replace(chr(10), "<br/>")}]]></description>
    </item>""")

last_build = data["episodes"][-1]["pub_date"] if data["episodes"] else ""

feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
     xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"
     xmlns:atom="http://www.w3.org/2005/Atom"
     xmlns:content="http://purl.org/rss/1.0/modules/content/">
  <channel>
    <title>{escape(ch["title"])}</title>
    <link>{escape(ch["link"])}</link>
    <atom:link href="{escape(ch["feed_url"])}" rel="self" type="application/rss+xml"/>
    <description>{escape(ch["description"])}</description>
    <language>{ch["language"]}</language>
    <lastBuildDate>{last_build}</lastBuildDate>
    <itunes:summary>{escape(ch["description"])}</itunes:summary>
    <itunes:author>{escape(ch["author"])}</itunes:author>
    <itunes:owner>
      <itunes:name>{escape(ch["owner_name"])}</itunes:name>
      <itunes:email>{escape(ch["owner_email"])}</itunes:email>
    </itunes:owner>
    <itunes:image href="{escape(ch["image"])}"/>
    <itunes:category text="{escape(ch["category"])}">
      <itunes:category text="{escape(ch["subcategory"])}"/>
    </itunes:category>
    <itunes:explicit>{"true" if ch["explicit"] else "false"}</itunes:explicit>
    <itunes:type>episodic</itunes:type>
{os.linesep.join(items)}
  </channel>
</rss>
"""

out = os.path.join(HERE, "feed.xml")
with open(out, "w", encoding="utf-8") as f:
    f.write(feed)
print(f"wrote {out} ({len(data['episodes'])} episodes)")

# 番組ページ（index.html）も同じ情報から作り直す。新しい回が上
links = data.get("links", {})
link_html = "\n".join(
    f'  <a href="{escape(url)}">{escape(label)}</a>' for label, url in links.items()
) + '\n  <a href="feed.xml">RSSフィード</a>'
ep_html = "\n".join(
    f"""<div class="ep">
  <div class="date">第{ep["episode_number"]}回</div>
  <strong>{escape(ep["title"])}</strong><br>
  <audio controls preload="none" src="{escape(ep["file"])}" style="width:100%;margin-top:8px;"></audio>
</div>"""
    for ep in reversed(data["episodes"])
)
image_file = ch["image"].rsplit("/", 1)[-1]
page = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(ch["title"])}</title>
<link rel="alternate" type="application/rss+xml" title="{escape(ch["title"])}" href="{escape(ch["feed_url"])}">
<style>
  body {{ font-family: "Hiragino Sans", sans-serif; max-width: 720px; margin: 0 auto; padding: 40px 20px; color: #1a1a1a; background: #fff; }}
  img.cover {{ width: 240px; height: 240px; border-radius: 16px; display: block; margin-bottom: 24px; }}
  h1 {{ font-size: 28px; margin: 0 0 8px; }}
  .author {{ color: #666; margin-bottom: 24px; }}
  .links a {{ display: inline-block; margin: 0 16px 8px 0; color: #1a73e8; }}
  .ep {{ border-top: 1px solid #eee; padding: 16px 0; }}
  .date {{ color: #888; font-size: 13px; margin-bottom: 4px; }}
</style>
</head>
<body>
<img class="cover" src="{escape(image_file)}" alt="{escape(ch["title"])}">
<h1>{escape(ch["title"])}</h1>
<div class="author">{escape(ch["author"])}</div>
<p>{escape(ch["description"])}</p>
<div class="links">
{link_html}
</div>
{ep_html}
</body>
</html>
"""
with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
    f.write(page)
print("wrote index.html")

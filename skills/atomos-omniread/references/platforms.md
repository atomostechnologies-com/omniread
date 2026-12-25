# Platforms: what each is good for, and how it misleads

Checked 25 December 2026. `python scripts/omniread.py doctor` shows what works now.

## Contents

1. Searched and read with no key
2. Read by link with no key
3. With the person's own key
4. Through the Omniread button

## 1. Searched and read with no key

| Name for `--on` | Good for | The score is | Watch out for |
| --- | --- | --- | --- |
| `hn` Hacker News | Developer and founder opinion, launches, long comment threads | Upvotes on the post | Skews to US software people; loud on pricing and privacy |
| `github` GitHub | Whether a project is real and maintained | Stars | Stars measure attention, not quality. Check the last push and open issues |
| `stack` Stack Overflow | Exact technical problems | Votes | Old accepted answers can be wrong today; check the date |
| `wikipedia` Wikipedia | Background and definitions | None | Not a source for opinion or this week's news |
| `arxiv` arXiv | New papers in computing, physics, maths | None | Not peer reviewed. You get the abstract, not the paper |
| `crossref` Crossref | Finding a published paper and its DOI | Citations | Often no abstract; citations favour older work |
| `bluesky` Bluesky | Live reaction, media, science, politics | Likes | Search by a logged-out program can be refused at busy times |
| `mastodon` Mastodon | Open-source and academic communities | Favourites | Searches hashtags on one server, not full text: your words joined into one tag, then the longest word |
| `lemmy` Lemmy | Reddit-style threads on open servers | Upvotes minus downvotes | Small. Searches lemmy.world |
| `devto` DEV | Tutorials and how-to posts | Reactions | Searches tags, not full text. Much is promotional |
| `npm` npm | JavaScript packages | None | Publisher-written descriptions |
| `podcasts` Podcasts | Finding a show and its feed | None | Reading the feed lists episodes, and transcripts when the show publishes them |
| `news` News | Headlines from the last month, worldwide | None | English headlines for an English question. Read the article before quoting. Often asks for a pause between searches |

Bluesky, Mastodon, Lemmy, DEV, Crossref and news often return things only loosely alike. Results that do not use the words searched for are set aside, and the output says how many. If that leaves too little, search again with other words.

## 2. Read by link with no key

Threads and items from all of the above, plus PyPI packages, Discourse forums (many company and open-source communities), RSS and Atom feeds, and any public page whose site allows programs in its robots.txt.

Through the platform's own embed data: the text of a single **X** post, a **TikTok** caption, a **YouTube** title and channel. None of these include replies.

## 3. With the person's own key

| Platform | Variables | Adds |
| --- | --- | --- |
| GitHub | `GITHUB_TOKEN` | Many more requests an hour |
| YouTube | `YOUTUBE_API_KEY` | Search, description, views, top comments. Not transcripts |
| Reddit | `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET` | Search and full threads, for apps Reddit has approved |

## 4. Through the Omniread button

Reddit, X threads, LinkedIn, Instagram, Facebook, Threads, TikTok comments, YouTube transcripts, Quora, Discord on the web, paywalled pages the person subscribes to, and anything else they can open. See [clip.md](clip.md).

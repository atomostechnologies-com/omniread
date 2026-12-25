<p align="center"><a href="https://atomostechnologies-com.github.io/omniread/"><img src="docs/assets/social-card.png" alt="Atomos Omniread: let your AI read every platform, with receipts. By Atomos Technologies." width="760"></a></p>

# Atomos Omniread

**Let your AI read every platform, and prove what it read.** Free and open source, by [Atomos Technologies](https://atomostechnologies.com). Works with Claude, ChatGPT, Gemini, DeepSeek, and any agent that reads `SKILL.md` or speaks MCP.

**[Try it in your browser](https://atomostechnologies-com.github.io/omniread/)**, no install and no account.

## What it does

- **Searches 13 open platforms at once:** Hacker News, GitHub, Stack Overflow, Wikipedia, arXiv, Crossref, Bluesky, Mastodon, Lemmy, DEV, npm, podcasts and news. No keys. It drops results that are off topic, and tells you who answered and who did not.
- **Reads any link with its replies:** threads, issues, papers, forum topics, packages, feeds and ordinary pages.
- **Brings in the closed platforms with one click:** Reddit, X threads, LinkedIn, Instagram, Facebook, Threads, TikTok, YouTube transcripts and Quora, through a [bookmark button](https://atomostechnologies-com.github.io/omniread/#clip) you press on a page you have open.
- **Keeps a receipt for everything:** the link, the time, the route used, and a fingerprint of the exact text.
- **Checks every quote.** `verify` compares each quotation in a draft with the text that was read, and with the live page if you ask.
- **Screens for text aimed at AI tools:** orders in the page, hidden HTML, and messages spelled in invisible characters, which it decodes and removes.

## Install

| You use | Do this |
| --- | --- |
| Claude Code | `claude plugin marketplace add atomostechnologies-com/omniread` then `claude plugin install omniread@atomos-omniread` |
| Claude app | Upload [atomos-omniread.zip](docs/downloads/atomos-omniread.zip) under Plugins or Skills |
| ChatGPT | Attach [atomos-omniread.md](docs/downloads/atomos-omniread.md) to a chat, or upload the ZIP where your workspace has Skills |
| Gemini | Upload [atomos-omniread-gemini.zip](docs/downloads/atomos-omniread-gemini.zip) on the Skills page |
| DeepSeek app or website | Attach [atomos-omniread.md](docs/downloads/atomos-omniread.md) to a chat, with your clip or question in the same message. We found no skills upload in the chat |
| DeepSeek Harness | `npx skills add atomostechnologies-com/omniread` in your project folder, then `npx @deepseek-ai/dsh web`. Needs Node.js 24.22 or later. Loaded and opened by release 0.3.0-rc.4 in our test |
| Codex, Cursor, Copilot and others | `npx skills add atomostechnologies-com/omniread` |
| Any MCP app | Command `uvx`, arguments `--from git+https://github.com/atomostechnologies-com/omniread omniread mcp` |
| A terminal | [omniread.py](docs/downloads/omniread.py) is one file. Python 3.9 or later, no packages |

Chat apps give code little or no internet access, so live search runs in coding agents, MCP apps, a terminal or [the page](https://atomostechnologies-com.github.io/omniread/). Clips and quote checking work everywhere.

## Use

```
omniread search "standing desk regret"
omniread search "vector database" --on hn,github,stack --limit 8
omniread read https://news.ycombinator.com/item?id=8863
omniread clip                     # after pressing the button on a page
omniread verify draft.md --fresh  # every quote, against the source as it is now
omniread cite draft.md            # receipt tags become numbered links
omniread doctor                   # test every source, live
```

A draft quotes like this, and `verify` does the rest:

```
The paper proposes "a new simple network architecture, the Transformer" [or_608050143c23].
```

## Why it never logs in as you

Other tools reach closed platforms by copying your login cookies into a hidden browser. Platforms forbid it: X's [developer guidelines](https://docs.x.com/developer-guidelines) say browser automation ends in permanent suspension, and Reddit requires approval before any program reads it. The account at risk is yours.

So Omniread uses open and official routes for programs, and a button for people. You open the page and press it; it copies the text on your screen to your clipboard and does nothing else. [Read its code](docs/assets/clip.js). The price is one click per page, and no bulk search on closed sites.

With your own approved keys, Reddit and YouTube also work through their official APIs. See [platforms.md](skills/atomos-omniread/references/platforms.md).

## Limits

- The quote check proves that words are in the source. It cannot tell whether the source is right, or whether a quote is fair in context.
- The shield knows common tricks. A clean result does not prove that a page is safe.
- Bluesky, news and Stack Overflow limit how often a program may ask. When one does not answer, the output says so.
- Mastodon and DEV are searched by tag, not full text, so they often find little.

## Safety in the code

Links to private or local addresses are refused, including after a redirect. Keys come from the environment, are never printed, and are dropped if a request moves to another site. Ordinary pages are read only where robots.txt allows it. Replies are capped in size.

## Develop

```
python scripts/build.py                  # check the skill, build every download
python -m unittest discover -s tests     # no network needed
```

The [live check](.github/workflows/live.yml) asks every platform for real once a week.

## Made by Atomos Technologies

[Atomos Technologies](https://atomostechnologies.com) is a software and AI engineering company in Kolkata, India. If your team needs an AI tool that has to be right, write to care@atomostechnologies.com. Also from us: [Atomos LinkedIn Skills](https://github.com/atomostechnologies-com/linkedin-skills).

MIT licence. An independent project, not affiliated with or endorsed by any platform or assistant named here. Their names are trademarks of their owners.

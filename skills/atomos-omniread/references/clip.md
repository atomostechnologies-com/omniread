# The Omniread button

A bookmark the person presses on a page they have open. It copies the text on that page to their clipboard, with its link, title and time. They paste it to their assistant.

It sends nothing anywhere, reads no cookies, and does not scroll, click or load anything. That is why it works where programs are kept out: a person opened the page, and a person copied it.

## Adding it

On a computer: open https://atomostechnologies-com.github.io/omniread/#clip and drag the button to the bookmarks bar. On a phone, bookmarks like this are awkward; copying the text by hand and giving the link works as well (`clip FILE --url LINK`).

## What it takes

If the person has selected text, it takes exactly that. Otherwise:

| Platform | It takes | To get more |
| --- | --- | --- |
| Reddit | The post and the comments showing | Open "more replies" first |
| X | The posts and replies currently loaded | X removes posts that scroll out of view, so clip in parts or select |
| YouTube | The transcript, if its panel is open; else title, description and visible comments | Description > Show transcript, then press |
| LinkedIn, Facebook, Instagram, Threads, TikTok | The visible page | Open the comments, or select the part that matters |
| Articles, forums, documents | The main content | Select a section to take only that |

## Handling a clip

- It includes interface words ("Like", "Reply", "2h"). Ignore them.
- It covers what was loaded, not the whole thread. Say "of the 23 comments you clipped", not "of the comments".
- It can hold private things: messages, names, an address. Use what the question needs and leave the rest out.
- `verify` checks quotes against the clip. `--fresh` cannot reopen the page, so ask the person to look if it matters.

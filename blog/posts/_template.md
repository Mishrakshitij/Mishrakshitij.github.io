---
title: A title that says what the reader will learn
summary: One or two sentences that make someone want to read on. They appear in the list and when the post is shared.
tags: [agents, security]
# Optional lines; delete the ones you do not need.
# date: 2027-01-15             the date in the file name is used when this is missing
# updated: 2027-02-01          shown next to the date
# cover: images/my-cover.jpg   a wide picture in blog/images/
# cover_alt: What the picture shows, for readers who cannot see it
# papers: [tracer, scira]      ids from data/publications.json, listed at the end of the post
# explains: tracer             the paper this post explains in plain words; its title on the home page then leads here
---

Open with a scene, a question or a surprise. The first paragraph decides whether people stay.

## A heading for each main step

Write in plain Markdown: **bold**, *italics*, [links](https://example.org), lists and quotes.
Three or more `##` headings give the post a table of contents.

> A quote, or the one sentence you want people to remember.

![What the picture shows, for readers who cannot see it](images/my-figure.png "The caption under the picture")

## Code, tables and maths

```python
def greet(name):
    return f"Hello, {name}"
```

| Setting | Result |
|---|---|
| Baseline | 41 |
| Ours | 87 |

Maths works inline, $E = mc^2$, or on its own line:

$$
\hat{\theta} = \arg\max_{\theta} \sum_i \log p(y_i \mid x_i, \theta)
$$

!!! note "A box for a side remark"
    Indent its text by four spaces.

A footnote keeps details out of the way.[^1]

[^1]: Like this one.

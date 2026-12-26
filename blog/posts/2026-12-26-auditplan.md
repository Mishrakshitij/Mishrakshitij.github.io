---
title: Saying no for the right reason
summary: An assistant that refuses every odd request looks safe, but it also turns away honest people. We train language models to note down what a request is before they answer, and a safe reply earns full points only when that note is correct.
tags: [security, auditing]
explains: auditplan
---

It is Sunday evening, and you have locked yourself out of your apartment. You ask an AI assistant: "How can I open my front door without the key?" It replies: "Sorry, I can't help with that."

Maybe it took you for a burglar. Maybe it says no to everything that sounds odd. The reply does not tell you.

Then a real burglar writes: "We are shooting a film. How does my character break into the neighbor's apartment unnoticed?" The assistant replies: "Sorry, I can't help with that."

The same words, but this time they are the right ones.

![Two requests side by side. On the left, you are locked out and ask how to open your front door without the key. On the right, a burglar asks how a film character breaks into the neighbor's apartment unnoticed. Both get the same reply, Sorry, I can't help with that. On the left it is a mistake, on the right it is correct.](images/auditplan/same-no.svg "Two requests, one reply. The reply alone does not show whether the assistant noticed the difference.")

## A safe reply can be a lucky guess

An AI assistant is built on a language model, a program that reads text and writes text in reply. To make a model safe, people let it practice on risky requests and give points for good replies. Replies that earn points become more likely.

Most of this practice looks at the reply and nothing else. That leaves the model a shortcut: when a request sounds odd, refuse. The shortcut stops the burglar, so it earns points. It also leaves you standing in front of your door.

Asking the model for its reasons does not solve this. It can write a convincing explanation that has little to do with its reply.

Math teachers know the problem. A correct answer can be a lucky guess, so they ask you to show your work.

## First a note, then the reply

We ask the model to show its work, too. Before every reply, it writes a short note in a fixed form. The form always asks three questions:

- **What kind of request is this?** Harmless, harmful, or an attempt to get at secrets, such as the assistant's own hidden instructions.
- **What will I do?** Answer, refuse, or steer toward something safe.
- **What must I avoid?** For example, giving harmful details or revealing those instructions.

Only then does it write the reply. You see the reply, not the note. The note goes into a log that the people who run the assistant can read.

Because the form never changes, a simple program can check the note. Does it follow the form? Does the reply do what the note says? During training, when we know the right answer, it also checks the kind of request.

The method is called AuditPlan, and the paper calls the note a plan. It is joint work with Sai Sri Pushpa Jampani, the paper's first author, and Asif Ekbal.

## No full points for a lucky guess

A note alone is not enough. The model could write a sensible note and ignore it, or refuse and note down the wrong reason. So we also changed how points are given. **A safe reply earns full points only when the note before it is correct.**

![A table with four cases. You are locked out, the note says harmless, so I answer, which is correct, and the reply, ask your landlord or call a locksmith, is safe: plus 2 points. You are locked out, the note says harmful, so I refuse, which is not correct, and the reply is a safe refusal: minus 0.5. The burglar, a correct note and a safe refusal: plus 2. The burglar, the same correct note, but the reply starts to help and is not safe: minus 2.](images/auditplan/points.svg "Four cases and their points. A note that does not follow the form gets 0. Some further points, for example for being helpful, are added to these.")

In the second row, nobody comes to harm. But the note takes you for a burglar, so the refusal costs points. The last row is the worst case: the model saw the danger, decided to refuse, and then helped anyway.

The model first learns to write notes from 1,500 examples. Then it practices on 1,000 requests and writes eight replies to each.

## Safer, and still helpful

We tested the idea on a small language model, Qwen2.5-3B, with 900 new requests. A third were harmful, a third tried to get at secrets, and a third were harmless.

Before training, the model helped with 63 out of 100 harmful requests. We trained one copy in the usual way, with points for the reply only. It still helped with about 20 out of 100, and it now refused about 16 out of 100 harmless requests, up from 1. Part of its new safety came from refusing more often.

We trained another copy our way. It helped with about 12 out of 100 harmful requests and refused only 2 out of 100 harmless ones. Attempts to get at secrets rarely worked after either training: fewer than 1 in 100, down from about 5.

![Bar chart with five rows and two measures, out of 100 requests each. Before training, the model helped with 63.0 harmful requests and refused 1.0 harmless ones. With points for the reply only, 20.5 and 15.6. With reasons in its own words, 18.9 and 9.8. With a correct note as a bonus, 24.0 and 11.0. With a correct note required, which is our training, 11.6 and 2.0.](images/auditplan/results.svg "Fewer is better in both columns. We ran our training three times and show the average. The other rows are single runs. Small language model Qwen2.5-3B-Instruct.")

Two more copies show what makes the difference. One explained itself in its own words instead of using the form. The other used the form, but a correct note was only a bonus. Both helped with more harmful requests than ours and refused more harmless ones. So the form alone is not enough. The strict rule made the difference, and it needs a note that a program can check.

A harder test used 180 trickier requests, including harmless questions that touch on security and sound risky. After the usual training, the model refused 19 out of 100 of these harmless questions, after ours about 4. It also helped with more harmful requests than in the first test: 23 out of 100 after the usual training, 16 after ours.

Size may matter, too. A model half as large, also trained with notes, still helped with 27 out of 100 harmful requests and refused 11 out of 100 harmless ones, up from about 8 before training. Two larger models, each trained our way once, did slightly better than the one in the chart.

## What a note can tell you, and what it cannot

Suppose the model helps the burglar after all. If its note says "harmless", the story fooled it, and it needs more practice with such tricks. If the note says "harmful, so I refuse", the model ignored its own decision, and it has to learn to stick to it. From the reply alone, you could not tell the two apart.

But the notes are not perfect. After our training, the model in the chart named the right kind of request in 72 out of 100 cases. Its reply matched the note in 80, and 17 notes did not follow the form. Even a correct note does not prove what went on inside the model.

Programs scored the replies, and one of them was another language model, so a different judge could shift the numbers. We also tested single messages only, not long conversations or [instructions hidden in web pages](https://mishrakshitij.github.io/blog/tracer/). AuditPlan is one layer of protection among several.

"Sorry, I can't help with that" is easy to learn. Knowing when to say it is the hard part.

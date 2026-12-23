---
title: Practice does not always make a model better
summary: Some AI models write their own exercises and learn from them, but many of these practice sessions do not help. A short test with new questions helps us keep the good ones and undo the rest.
tags: [learning, reasoning]
explains: selection-not-learning
---

Picture a student who trains for a math contest with a coach. Every evening they have a practice session. The coach picks exercises that look right: not too easy, not too hard. The student works through them, and the next evening they go on from there.

But some sessions do harm. The student picks up a wrong shortcut, and the next day misses questions that used to be easy. The exercises were good, the student got worse, and nobody checked.

## Good exercises, and still no progress

Some language models, the programs behind chatbots, now train themselves like this. As the coach, the model writes its own exercises. As the student, it solves them and learns from its own solutions. Each practice session starts from the student that the last one left behind. So one bad session is carried into all the later ones.

Training systems such as R-Zero, Agent0 and Skill Self-Play pick the exercises with care. Then they keep the result of every practice session, for better or worse.

Haoyi Yang and I, joint first authors of this work, looked at 96 practice sessions from Skill Self-Play. The answers to all the exercises had been checked. Still, after 60 of the 96 sessions the student was no more likely than before to get other questions right.

![An exercise sheet with two check marks, look right and answers checked. An arrow leads to 96 small figures of the student, one for each practice session, and all of them are kept. 36 figures are blue, because the session helped. 60 are red, because it did not.](images/selection-not-learning/problem.svg "Each figure is the student after one practice session. The coach picked good exercises every time, but only 36 of the 96 sessions helped. (System: Skill Self-Play.)")

More care in picking is not enough. We prove that two exercises can look the same from the outside, and yet one helps and the other does harm. Picking is not learning, as the title of our paper says.

## Test the student, not the exercise

A real student cannot undo a bad session. A model can, because it is a file, and a file can be saved. So this is our idea:

> Save the student before each practice session, and keep the trained version only if it beats the saved one on new questions.

The saved student and the trained student are two possible futures of the same model. We choose between them by a test, not by how good the exercises looked.

## Undo the session, keep the notebook

Even a harmful session can leave something useful behind, because some of the student's solutions are right. So we decide two things separately: which student goes on, and which solutions we keep. One round has four steps.

1. **Practice.** Two copies of the student train on different exercises. Solutions that pass a check go into a notebook.
2. **Choose.** A first test compares both copies and the saved student. The best of the three moves on.
3. **Repair.** This student tries exercises from the notebook. Where it fails, it learns from the solution there. Where it succeeds, it rehearses its own solution, to keep what it already knows.
4. **Confirm.** A last test compares the repaired student with the saved one. If the repaired student is not better, the saved one goes on.

The last test uses new questions, because the winner of the first one may just have been lucky. The notebook stays in every case.

![Three columns show the saved student, copy A and copy B through four steps. Both copies practice, and their checked solutions go into a notebook on the right. Copy B is best in the first test. With the notebook it corrects an answer from x = 0 to x = 16. Then it meets the saved student in a last test with new questions.](images/selection-not-learning/four-steps.svg "One round. Each student is a possible future of the same model, and only one goes on. The notebook keeps good solutions from both copies in any case.")

In one of our experiments the student, here the model Qwen3-4B, answered an equation with 0 instead of 16. The notebook held a correct solution, written by an earlier version that we had not kept. After the repair, the student found 16 on its own. But in the last test it did slightly worse than the saved student. So we went back, and the solution stayed in the notebook.

In the paper, the last test is called HeirCommit, and the whole round is called EvoHeir.

## Fewer harmful sessions, better math

We began with the last test alone, on 64 practice sessions from each of the three systems. Without a test, every session is kept, and 47 to 77 of every 100 made the student worse. With our test, it was 13 to 16 of every 100 kept sessions. The test still kept 78 to 87 of every 100 useful ones.

![Six bars in three pairs. Harmful sessions among 100 kept ones: R-Zero 77 without a test and 13 with our test, Skill Self-Play 58 and 16, Agent0 47 and 15.](images/selection-not-learning/harmful-sessions.svg "Shorter red bars are better. We took 64 practice sessions from each system and measured the student on questions that played no part in the decision.")

Then we ran ten full rounds with four language models: Qwen3-4B, Qwen3-8B, OLMo-3-7B and Gemma-4-E4B. On seven public math tests, sets of problems with known answers, their average score rose by 5.7 points out of 100. With Agent0, the stronger of the two earlier systems we compared with, it rose by 4.1 points. For each of the four models our average was the highest, in math and in general reasoning.

The notebook did its part. Of ten versions that were weaker than the saved student, eight still had solutions that helped in the repair step.

## What the test cannot promise

The last test has only 32 questions, so a harmful session can still slip through by luck. A wrong solution that passes the check can teach a mistake. The extra steps cost about 24 percent more computing than plain training, in our count. When every method got a fifth less computing than ours normally uses, ours came last of four. And we have only tried ten rounds, on four models, with math exercises.

Picking a good exercise is not the same as learning from it. To find out what a student has learned, ask a new question.

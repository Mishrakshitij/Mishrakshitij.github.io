---
title: How to pick practice problems that teach
summary: An AI model can learn a lot from a handful of practice problems, if they are the right ones. A small change in wording can make a useful problem useless, so we ask every problem in four wordings before we choose.
tags: [learning, data]
explains: orbitselect
---

Imagine you teach math. Your student Sam has an exam soon, and there is time to practice only 14 problems. You have 350 to choose from.

We faced the same choice, but our student was an AI model, the kind of program behind chatbots. Its practice costs computing time, so every problem has to count. In this work, led by Haoyi Yang, we found that a small change in wording can turn a useful problem into a useless one.

## Always right or always wrong teaches nothing

Sam practices with a checker that says only "right" or "wrong". It never shows a solution. So Sam tries each problem several times and compares the tries. Sam does more of what worked and less of what did not.

Now take a problem that Sam always solves. Every try is right, so there is nothing to compare. A problem that Sam never solves has the same flaw, because every try is wrong. Both cost practice time and teach nothing.

The useful problems lie in between. Some of Sam's tries are right and some are wrong. We call such tries *mixed*.

AI models can practice in the same way. This is called reinforcement learning, which means learning by trial and error.

## One wording can mislead you

So you look for problems with mixed tries. You give Sam "3x + 5 = 20" and see two right tries and two wrong ones. It looks like a good problem to practice.

Then you change the instruction that comes with it. Now all four tries are right. You change it once more, and all four are wrong. The math is still the same, but only the first wording gives Sam something to learn from.

![Three cards show the problem 3x + 5 = 20 with different instructions. Under the first card, two tries are right and two are wrong. Under the second card, all four tries are right. Under the third card, all four are wrong.](images/orbitselect/one-problem-three-wordings.svg "Only mixed tries give Sam something to compare. The example is made up.")

A person would hardly notice the new instruction. An AI model often reacts to it. We asked a model 350 math problems in four wordings, with four tries per wording. For 234 of the 350 problems, the tries were mixed in some wordings and all right or all wrong in others. Part of that is luck, because four tries are few. But the number of right tries changed more often when we switched the wording than when we repeated it.

Earlier methods for choosing problems test only one wording. Then you cannot tell whether you are judging the problem or the instruction.

## Pick problems that stay mixed

Our idea is to ask every problem in four wordings and pick the problems whose tries stay mixed. We call the method OrbitSelect. In math, an orbit is the set of all forms that one thing can take, here all the wordings of one problem. The choice takes three steps.

1. **Ask in four wordings.** Sam gets four tries at each problem in each wording.
2. **Take the two least mixed wordings.** For each wording, we estimate how likely Sam's next tries are to be mixed. We judge the problem by the average of its two lowest estimates. That way, a good wording cannot hide a bad one.
3. **Pick 14.** The list grows one problem at a time. Each new one needs a high average. It should also differ from the others in topic and in how Sam reasons about it. Once "15% of 80" is on the list, "15% of 60" adds little.

![A table with three problems and four wordings each. The problem 3x + 5 = 20 is skipped, because its tries are all right in one wording and all wrong in another. The problem 15% of 80 is picked, because its tries are mixed in every wording. The problem 15% of 60 is also mixed, but it is skipped as a near copy.](images/orbitselect/how-we-choose.svg "Three made-up examples. In wording 1, the first two problems look equally good. The other wordings tell them apart. The third is skipped because it is almost the same as the second.")

Then the practice begins. Each time a problem comes up, we choose one of its four wordings at random. So Sam learns the math, and not just one way of asking for it.

## Fourteen problems came close to 350

We tried this on Qwen2.5-Math-1.5B, a small AI model made for math. Its exam had 500 new problems, each asked in four new wordings. Before practice, the model got 30.7 percent right. After practicing our 14 problems over and over, it got 63.5 percent. Practicing all 350 problems gave 65.8 percent, but it took 25 times as much practice.

![Bar chart of exam scores in percent. Before practice 30.7. After 14 problems picked at random 49.4. After 14 problems picked by SHIFT, an earlier method, 57.6. After 14 problems picked by our method 63.5. After all 350 problems 65.8.](images/orbitselect/exam-scores.svg "Our 14 problems come close to all 350. Scores are for the small math model Qwen2.5-Math-1.5B, averaged over four new wordings and three runs. The random picks and SHIFT’s picks were practiced in one wording, the others in four.")

Both the choice of problems and the practice in four wordings helped. Compared with random picks, most of our lead came from the choice. Compared with SHIFT, the best earlier method in this exam, most of it came from the practice.

The pattern held for four models and five sets of exam problems. With 14 problems, our method never ended more than 2.6 percentage points behind practicing all 350. With lists of 7 or 14 problems, it beat the other ways of picking in 38 of 40 comparisons. Nine of those leads were smaller than one point.

## What we have not shown

All our tests are math problems with an answer that a program can check. We have not tried a checker that makes mistakes, or tasks with partial credit. Our wordings change only the instructions around a problem. Rewriting the problem itself, or asking it in another language, is still open.

We also choose the list once, before practice begins. As Sam improves, other problems may become the useful ones.

Choosing has a cost, too. The tries for all 350 problems took 10.5 hours on a graphics card, and the practice took about one more. Even so, both together needed less than half the computing time of practicing all 350.

Teachers already look for problems that are neither too easy nor too hard. We would add one check. A good practice problem still teaches when you ask it differently.

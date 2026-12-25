# Activation and product usage

In June 1,000 people sign up for Nodara. Four weeks later only about 120 of them still use it. Marketing suggests a larger advertising budget to bring in more people. Before you agree, find out where the other 880 stopped.

This lesson is about the first days of a user and the habits that follow: what activation means, how long it takes until a user sees the value, how often people come back, and how well a feature is received.

## What is activation?

**Activation** is the moment when a new user gets real value from the product for the first time. Every product has its own action for this. In a chat app it may be the first few messages. In Nodara, a project-management app, a user who has signed up but has no project has gained nothing yet.

To choose the right action, compare people who did it in their first week with people who did not:

| Action in the first 7 days | Share of users who did it | Still active after 4 weeks, if they did | Still active after 4 weeks, if they did not |
|---|---|---|---|
| Opened the settings | 40% | 12% | 12% |
| Created a project | 62% | 17% | 4% |
| Invited a teammate | 28% | 34% | 3% |

Opening the settings tells you nothing, because both groups are the same. Inviting a teammate makes the largest difference. So Nodara defines it like this: a user is activated when they have created a project and invited at least one teammate within 7 days.

> [!WARNING] The difference does not prove a cause
>
> People who invite teammates may have been serious about the product from the start. To learn whether the invitation really keeps users, you need an A/B test, for example by showing half of the new users an invitation screen right after they create a project.

## Calculate the activation rate correctly

```formula
Activation rate = users activated within 7 days ÷ sign-ups that are at least 7 days old
```

The words "at least 7 days old" are forgotten most often. Someone who signed up yesterday has six more days to finish. If you put them in the denominator, the latest week always looks like a collapse, and a week later the number repairs itself.

The limit of 7 days matters just as much. If an action after three months also counts, people who signed up long ago have more time than new ones and always win.

![Where new users stop](/lessons/sas-activation-usage/onboarding.svg)

When you look at single steps, compare each one with the step before it. In the picture 62% of the sign-ups create a project, but only 45% of those invite a teammate. That is the step to start with.

Next to the rate, report the **time to value**: the time from sign-up to the first real benefit. Use the median, because a few people who return after three weeks pull the average far up. Also state how many users never get there. A median of 3 hours sounds fast, but if only a quarter of the users reach the step, the important part of the story is the other three quarters.

## DAU, MAU and stickiness

**DAU** and **MAU** are the numbers of different users who are active in a day and in a month.

```formula
Stickiness = average DAU ÷ MAU
```

In June Nodara has 1,200 MAU and an average of 300 DAU. The stickiness is 25%. In plain words, a typical user opens the app on 0.25 × 30, or about seven to eight days of the month.

![A reasonable stickiness depends on the job of the user](/lessons/sas-activation-usage/frequency.svg)

What counts as good depends on the product. Someone who uses an app on workdays only reaches at most 22 / 30 = 73%. For payroll software that is opened once a month, 3% is normal. Compare the product with itself over time, or compare groups of customers, rather than using a number you read online.

There are three common mistakes in the calculation:

| Mistake | Result |
|---|---|
| Counting rows instead of different users | One busy user looks like ten |
| Adding up the DAU of 30 days and calling it MAU | A daily user is counted 30 times |
| Averaging only the days that have data | Quiet weekends disappear and DAU looks higher |

You also have to define what "active" means. If it is enough that a browser reopens the app by itself, the number is beautiful and meaningless. For Nodara an active day is a day on which the user creates, edits or comments on a task.

## Does anybody use this feature?

```formula
Adoption rate = accounts that used the feature ÷ accounts that are allowed to use it
```

Automation is used by 42 of 600 accounts, or 7%, and somebody wants to remove it. But Automation only comes with the Business plan, and only 60 accounts have that plan. The correct rate is 42 / 60 = 70%, one of the highest in the product.

Trying something once is also different from using it regularly. Count the accounts that used the feature on at least three days of the month as well. Many new features are tried a lot because of a message in the app, and then nobody returns to them.

> [!TRY]
>
> 500 people signed up this month, and 100 of them did so less than 7 days ago. In total 150 people are activated, 10 of them from this recent group. What is the activation rate?

> [!ANSWER]
>
> Only the 400 people with a full 7 days count. Of these, 150 − 10 = 140 are activated, so the rate is 140 / 400 = 35%.
>
> With 150 / 500 you get 30% and might raise a false alarm. The ten early ones will be counted next week, together with the rest of their group.

## In short

Activation is tied to an action that shows real value, within a fixed time, and it is measured only on users who had that time. For DAU and MAU, count different users and divide by all days of the month. For a feature, the denominator is the accounts that are allowed to use it.

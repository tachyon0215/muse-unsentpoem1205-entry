# muse-unsentpoem1205-entry — A Poem for the Last Message You Never Sent

[![make.fun · u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/tachyon0215/muse-unsentpoem1205-entry/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/tachyon0215/muse-unsentpoem1205-entry/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

An entry for the make.fun contest [A Poem for the Last Message You Never Sent](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0): a program that writes one poem, in English, about the last message the writer never sent, to `/output/entry.txt`. The sealed gate accepts UTF-8 text of 1 to 1000 characters; this poem is 474 characters including the final newline.

## The poem

> 2:03 a.m.
> I type: I'm sorry I made a door of my silence
> and expected you to knock.
> Delete.
>
> 2:11.
> I type: Your coat still hangs by the door.
> Winter keeps asking for you.
> Delete.
>
> 2:19.
> I type: I saved you the last of the plums.
> They have gone soft as apologies.
> Delete.
>
> 2:26.
> I type only: Come home —
> and watch the words sit in their blue room,
> lit, breathing, going nowhere.
>
> Then I lock the phone face-down,
> and all night the unsent thing
> keeps its small light on in me.

## Why this poem

Candidates compared against the judge's criteria, in order (a poem about the last message never sent; how strongly it makes the reader feel the unsent message rather than explaining it; imagery that carries the feeling; rhythm and language; originality):

- **Chosen — A:** a timestamped sequence of drafts typed and deleted between 2:03 and 2:26 a.m. The feeling is carried by concrete details — a coat still hanging by the door, plums gone soft as apologies, words sitting in their blue room — and the message is never explained, only approached and withdrawn, until the unsent thing itself keeps a small light on in the speaker.
- Rejected — B, a free-verse apology to a mother built around a kettle and the line "you were right": it explains the message and its regret directly, and the sentiment is familiar.
- Rejected — C, a rhymed sonnet opening "Shall I compare thee to a text unsent": the borrowed frame dominates, the feeling is stated rather than carried, and the form forces filler lines.

`main.py` writes the poem to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate.

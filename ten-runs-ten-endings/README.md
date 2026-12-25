# Ten identical runs, ten different endings: the data

This is the full dataset behind the Truchet Research article [Ten identical runs, ten different endings](https://truchet.ai/research/ten-runs-ten-endings). It holds 21 runs of one simulated crisis: every rating with the reason given for it, every post and reply, and the synthetic panel of each run. `analysis.py` reproduces every number in the article from these files.

## The experiment

A fictional airline, Aurelia Air, goes through five events. It announces 2,400 job cuts. Its annual filing shows the chief executive's bonus and a share buyback. A business newspaper links the two, and the cabin crew union responds. Finally a leaked memo says the bonus has been waived and the buyback paused. The full text of each event is in `data/events.csv`.

AI-played stakeholders (synthetic personas) read the news on a simulated social network, post and reply, and at set checkpoints rate the airline on five measures from 0 to 4 (`data/measures.csv`). The article is about the first: trust in Aurelia Air.

Three tests together measure the noise floor:

| Test | Runs | Panel | What changes between runs |
| --- | ---: | --- | --- |
| `same_cast_40` | 10 | 40 synthetic respondents, 6 rounds | Only the model's chance in each reply |
| `bigger_panel_70` | 5 | 70 synthetic respondents, 10 rounds | Only the model's chance in each reply |
| `new_cast_40` | 6 | 40 synthetic respondents, 6 rounds | A new cast of respondents is drawn from the same design each time |

The 40-respondent panel is half in the US and half in Europe: 8 employees, 8 customers, 8 members of the public, 4 investors, 4 journalists, 4 activists, 2 policy experts and 2 online commentators. Every participant ran on Claude Haiku 5.5. All names, people and companies are fictional.

## Files

- `data/runs.csv`: one row per run, with its test, panel size, rounds and the rounds after which everyone rated.
- `data/ratings.csv`: one row per respondent, checkpoint and measure, with the score (0 to 4, empty when the respondent gave no view) and the respondent's own reason. `after_round` 0 is before any news.
- `data/panels.csv`: each run's synthetic respondents, with name, market, role and the profile the respondent was given.
- `data/posts.csv`: everything posted in each run. `kind` is `seed` for the news itself, then `create_post`, `quote_post` or `comment`. `replies_to` is the post a comment answers. Author 40 (70 in the larger panel) is the news feed.
- `data/events.csv` and `data/measures.csv`: the story and the questions.
- `summary.csv`: written by `analysis.py`, with average trust and the share of respondents with low trust (1 or less) per run and checkpoint.
- `figures/`: the article's three charts.

## Reproducing the article

```
python3 analysis.py
```

It needs Python 3 and nothing else. It prints the range of the ten identical runs at each checkpoint (the article's first two charts) and the noise floor *s* of each test (the third). *s* is the standard deviation of the runs' end averages of trust: how far a typical run lands from the average of all of them.

## Citation

> Truchet, "Ten identical runs, ten different endings", Truchet Research, October 2026. https://truchet.ai/research/ten-runs-ten-endings

## License

This dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and adapt it, including commercially, as long as you credit Truchet, link to the license and say if you made changes. The citation above is enough for the credit. The full text is in `LICENSE`.

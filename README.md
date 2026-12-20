# Undercut break-even

How many laps on fresh tyres would let the chasing car jump the leader?

Enter consecutive laps while the leader stays out and the chaser runs fresh tyres. The two constants repeat on each row. Extra pit loss is the chaser’s stop cost minus the leader’s. A positive closing margin means the chaser would emerge ahead if the leader covered at that lap. Traffic and tyre warm-up must be in your pace estimates.

## Try it

Use Python 3.10 or later. All calculations run locally with the standard library.

```sh
python undercut_duel.py
python undercut_duel.py example.csv
python -m unittest -v
```

Copy [example.csv](example.csv) to try another scenario. Pass its path as the first argument.
The parser accepts UTF-8 CSV, ignores extra named columns and rejects duplicate headers,
missing measurements and non-finite numbers. Input errors go to stderr with exit code 2.

## Input

| Column | Accepted values |
| --- | --- |
| `lap` | integer starting at 1 |
| `leader_s` | positive number |
| `chaser_s` | positive number |
| `initial_gap_s` | zero or more |
| `extra_pit_loss_s` | signed number |

## Example result

```json
{
  "first_ahead_lap": 23,
  "scenarios": [
    {
      "lap": 21,
      "margin_s": -0.9
    },
    {
      "lap": 22,
      "margin_s": -0.1
    },
    {
      "lap": 23,
      "margin_s": 0.7
    }
  ]
}
```

The example uses synthetic data. This independent F1 engineering exercise makes no claim about an actual team or race.

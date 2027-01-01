# Dice lab

Simulates the average of 1, 2, 10 and 50 dice, 10,000 times each, and charts the results.

## Run it

```
pip install -r requirements.txt
python dice_lab.py
```

## My guesses before running it

1. As you add more dice, the average will: even out
2. As you add more dice, the spread will: increase

## What happened

| Dice | Average | Spread |
| --- | --- | --- |
| 1 |3.50|1.71|
| 2 |3.51|1.22|
| 10 |3.50|0.54|
| 50 |3.50|0.24|

## Why it turns into a bell curve

Because abnormally low or high numbers cancel eachother out and land in the middle.
This is called the Central limit theorem. 
You can prove this by rolling 50 dice, to average 6, every single die has to land on 6, whereas to average 3-4 the dices can be randomly rolled and it will almost always land on 3-4. 
Therefore proving the Central Limit Theorem right
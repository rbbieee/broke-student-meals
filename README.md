# broke-student-meals

recipe finder for when you're broke, tired, and need food fast

## what's this

basically finds recipes based on actual student concerns:
- how much time you got (nobody has 2 hours to cook)
- how simple it is (fewer ingredients = cheaper + easier)
- diet stuff if you care

dataset from [kaggle](https://www.kaggle.com/datasets/prajwaldongre/collection-of-recipes-around-the-world) about 160 recipes from different countries

## setup
```bash
git clone https://github.com/rbbieee/broke-student-meals.git
cd broke-student-meals

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

you'll need to download the dataset from kaggle and put it in `data/recipes.csv`

## how to use
```bash
python3 recommend.py
```

it'll show you quick recipes sorted by simplicity. edit the script if you want different filters (time limit, dietary restrictions, etc)

## example output
```
Found 22 recipes. Showing top 5:

--- Australian Tim Tam Slam (Australian) ---
  Time: 5 mins
  Ingredients (2): Tim Tam biscuits, Hot chocolate or coffee
  Calories: 200/serving
```

## tech

- python 3.13
- pandas for data stuff
- that's it

## notes

- made this because scrolling through recipe blogs is annoying
- code might be messy, it's a learning project
- feel free to fork/improve

## todo maybe

- [ ] search by specific ingredients you have
- [ ] cost estimator
- [ ] save favorites
- [ ] proper CLI with arguments
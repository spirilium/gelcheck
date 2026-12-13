# GelCheck

A Python plotter for comparing DNA fragment sizes across gel lanes.

![Nine lanes plotted on a log scale. Lanes 1–4 total 2,686 bp each. Lanes 5–9 total 4,361 bp each.](docs/preview.png)

I ran agarose gels during my internship at Northern Star Seed and checked primers with Purdue iGEM. For my CS 17700 final project at Purdue, I wanted to see how a table of fragment sizes would look on a gel. This version focuses on the plotting part of that project.

Look at **L1 and L3**. Their upper bands are close enough that I can barely tell them apart. The difference is the 51 bp band near the bottom of L3. Both lanes add up to 2,686 bp. That small band is why the plot sets its lower limit from the data.

## Run the example

**1. Download the project.** Choose **Code → Download ZIP** on GitHub and extract it. Open a terminal in the folder containing `gelcheck.py` and `requirements.txt`. On Windows, open that folder in File Explorer, type `powershell` in the address bar and press Enter.

**2. Set up Python.** Use Python 3.10 or newer. These commands create a local environment and install Matplotlib.

**3. Make the plot.** The last command in each block runs all nine lanes. Pick the block for your computer.

#### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe gelcheck.py
```

#### macOS or Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python gelcheck.py
```

**4. Check the output.** Open `gel.png` in the same folder. You should see nine lanes with totals along the bottom. L1–L4 each total 2,686 bp and L5–L9 each total 4,361 bp. Running the example again replaces `gel.png`.

## Plot your own data

Copy [examples/lanes.csv](examples/lanes.csv) to the project directory as `my_lanes.csv`. Keep the header and replace the sample rows. Each row becomes one lane, from left to right. Use a short, unique name and separate whole-number sizes with semicolons.

```csv
lane,sizes_bp
L1,2686
L2,2364;322
L3,2635;51
```

In the last command for your computer, replace `gelcheck.py` with `gelcheck.py my_lanes.csv -o comparison.png`. Open `comparison.png` to see the new plot. Run the same command with `--help` to see all options.

## What the image shows

Vertical position represents fragment size on a log scale. If two fragments have the same size, they share one line and both count toward the lane total. The input is a table of previously calculated sizes. Band brightness is fixed, and the spacing is a visual guide. Actual gels may show fewer distinct bands.

## Files and checks

| File | Purpose |
| --- | --- |
| [gelcheck.py](gelcheck.py) | Reads the table, checks the entries and draws the figure |
| [examples/lanes.csv](examples/lanes.csv) | Nine sets of sizes from my course answer key |
| [test_gelcheck.py](test_gelcheck.py) | Checks the sample totals, invalid rows, repeated sizes and PNG export |
| [tests.yml](.github/workflows/tests.yml) | Runs the tests on pushes and pull requests |

To run the tests locally, use `.\.venv\Scripts\python.exe -m unittest -v` on Windows or `.venv/bin/python -m unittest -v` on macOS and Linux.

[Maarthvick Veligandla](https://www.linkedin.com/in/maarthvick-veligandla-8a505633b) · Purdue University · CS 17700

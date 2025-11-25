# Team Generator

A Python tool for intelligently distributing party or event attendees across teams while minimizing the number of family members on the same team.

## Features

- Reads family groupings from a CSV file
- Distributes attendees across configurable number of teams (default: 5)
- Intelligently assigns people to minimize family clustering on the same team
- Balances team sizes while respecting family distribution constraints
- Outputs team assignments to CSV
- Provides summary statistics including family distribution analysis

## Prerequisites

- Python 3.x
- No external dependencies required (uses standard library only)

## Usage

1. Prepare your input CSV file (`party-family-list.csv`) with families listed in rows
2. Run the script:

```bash
python3 team_assignment.py
```

3. Check the generated output file: `team-assignments.csv`

## Input Format

The input CSV should have a header row followed by family data:
- **Column 1**: Head of family
- **Columns 2-6**: Additional family members (can be left empty)

Example:
```csv
Head of Family,Member 1,Member 2,Member 3,Member 4,Member 5
John Doe,Jane Doe,Jimmy Doe,,,
Alice Smith,Bob Smith,,,,
Charlie Brown,,,,,
```

## Output Format

The output CSV contains two columns:
- **Name**: Attendee name
- **Team**: Assigned team (e.g., "Team 1", "Team 2", etc.)

## How It Works

The algorithm uses a greedy approach with two optimization criteria:

1. **Primary Goal**: Minimize family members on the same team
   - For each person, finds teams with the fewest members from their family

2. **Secondary Goal**: Balance team sizes
   - Among teams with equal family counts, selects the smallest team

The algorithm processes larger families first to better distribute them across teams, using randomization for tie-breaking to ensure variety across multiple runs.

## Customization

To change the number of teams, modify the `num_teams` parameter in `team_assignment.py:20`:

```python
def assign_teams(families, num_teams=5):  # Change 5 to desired number
```

## Output Summary

The script prints a summary showing:
- Total families and attendees processed
- Members per team with names
- Family distribution analysis (which teams have multiple members from the same family)

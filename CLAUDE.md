# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Python-based team assignment tool that distributes party/event attendees across teams while minimizing the number of family members assigned to the same team.

## Running the Script

```bash
python3 team_assignment.py
```

The script expects `party-family-list.csv` as input and generates `team-assignments.csv` as output.

## Architecture

### Core Algorithm (team_assignment.py)

The team assignment algorithm follows this approach:

1. **Family Parsing**: Reads CSV where each row represents a family (first column is head of family, subsequent columns are family members)

2. **Attendee Representation**: Each person is tracked with:
   - `name`: Person's name
   - `family_id`: Index of their family
   - `family_size`: Total number of people in their family

3. **Assignment Strategy**:
   - Sorts attendees by family size (larger families processed first) with random tie-breaking
   - For each attendee, assigns them to the team that:
     - Has the fewest members from their family (primary criterion)
     - Among teams with equal family counts, selects the smallest team overall
   - Uses `team_family_counts` dictionary per team to track family member distribution

4. **Default Configuration**: Creates 5 teams (hardcoded in `assign_teams()`)

### Input Format (party-family-list.csv)

CSV with header row. Each row represents one family:
- Column 1: Head of family
- Columns 2-6: Additional family members
- Empty cells are filtered out

### Output Format (team-assignments.csv)

Two columns: `Name`, `Team` (e.g., "Team 1", "Team 2", etc.)

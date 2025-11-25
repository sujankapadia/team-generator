#!/usr/bin/env python3
import csv
import random
from collections import defaultdict

def read_family_list(filename):
    families = []
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        
        for row in reader:
            # Filter out empty strings and clean up names
            family_members = [member.strip() for member in row if member.strip()]
            if family_members:
                families.append(family_members)
    
    return families

def assign_teams(families, num_teams=5):
    # Create all individual attendees with their family info
    attendees = []
    for family_idx, family in enumerate(families):
        for member in family:
            attendees.append({
                'name': member,
                'family_id': family_idx,
                'family_size': len(family)
            })
    
    # Initialize teams
    teams = [[] for _ in range(num_teams)]
    team_family_counts = [defaultdict(int) for _ in range(num_teams)]
    
    # Sort attendees by family size (larger families first) to better distribute
    attendees.sort(key=lambda x: (-x['family_size'], random.random()))
    
    # Assign each attendee to the team with least members from their family
    for attendee in attendees:
        # Find the team with the fewest members from this family
        family_id = attendee['family_id']
        min_family_count = min(team_family_counts[i][family_id] for i in range(num_teams))
        
        # Among teams with minimum family count, choose the one with fewest total members
        candidate_teams = [i for i in range(num_teams) 
                          if team_family_counts[i][family_id] == min_family_count]
        
        best_team = min(candidate_teams, key=lambda i: len(teams[i]))
        
        # Assign to the best team
        teams[best_team].append(attendee)
        team_family_counts[best_team][family_id] += 1
    
    return teams

def write_team_assignments(teams, output_filename):
    with open(output_filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Team'])
        
        for team_idx, team in enumerate(teams, 1):
            for attendee in team:
                writer.writerow([attendee['name'], f'Team {team_idx}'])

def print_team_summary(teams):
    print("\nTeam Assignment Summary:")
    print("=" * 40)
    
    family_distribution = [defaultdict(int) for _ in range(len(teams))]
    
    for team_idx, team in enumerate(teams, 1):
        print(f"\nTeam {team_idx} ({len(team)} members):")
        for attendee in team:
            family_distribution[team_idx-1][attendee['family_id']] += 1
            print(f"  - {attendee['name']}")
    
    print("\nFamily Distribution Check:")
    print("=" * 40)
    for team_idx in range(len(teams)):
        families_with_multiple = [f_id for f_id, count in family_distribution[team_idx].items() if count > 1]
        if families_with_multiple:
            print(f"Team {team_idx + 1}: {len(families_with_multiple)} families have multiple members")
        else:
            print(f"Team {team_idx + 1}: No families have multiple members")

def main():
    input_file = 'party-family-list.csv'
    output_file = 'team-assignments.csv'
    
    print("Reading family list...")
    families = read_family_list(input_file)
    print(f"Found {len(families)} families with {sum(len(f) for f in families)} total attendees")
    
    print("Assigning teams...")
    teams = assign_teams(families)
    
    print("Writing team assignments...")
    write_team_assignments(teams, output_file)
    
    print_team_summary(teams)
    print(f"\nTeam assignments saved to: {output_file}")

if __name__ == "__main__":
    main()